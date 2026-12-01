"""Kitchen Mate FastAPI router for mounting in Earnalism's existing Railway API.

The factory receives the existing Motor client; no new Railway service or connection
pool is created. KITCHEN_MATE_ENABLED must be set in the hosting service.
"""
from __future__ import annotations

import hashlib
import hmac
import os
import re
import secrets
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from typing import Any
from uuid import uuid4

import httpx
import jwt
from fastapi import APIRouter, Depends, Header, HTTPException, Request
from google.auth.transport import requests as google_requests
from google.oauth2 import id_token
from pydantic import BaseModel, Field
from pymongo import ReturnDocument

from .domain import Observation, RecommendationStatus, StockStatus, predict, resolve_action, respond

CATEGORIES = ("Dairy", "Snacks", "Grains", "Vegetables", "Fruits", "Other")
UNITS = ("kg", "g", "L", "ml", "pieces", "pack", "other")
CATALOGUE = (
    ("Milk", "Dairy", "L"), ("Curd", "Dairy", "g"), ("Paneer", "Dairy", "g"),
    ("Rice", "Grains", "kg"), ("Wheat Flour", "Grains", "kg"), ("Sugar", "Grains", "kg"),
    ("Tomato", "Vegetables", "kg"), ("Cherry Tomato", "Vegetables", "g"),
    ("Tomato Sauce", "Other", "pack"), ("Apple", "Fruits", "pieces"),
    ("Banana", "Fruits", "pieces"), ("Biscuits", "Snacks", "pack"),
)

class Phone(BaseModel):
    mobile: str = Field(pattern=r"^\+91[6-9][0-9]{9}$")

class Verify(Phone):
    otp: str = Field(pattern=r"^[0-9]{6}$")

class GoogleCredential(BaseModel):
    credential: str = Field(min_length=10, max_length=8192)

class Profile(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    age: int = Field(ge=1, le=120)

class Member(Profile):
    age: int = Field(ge=0, le=120)

class InventoryChange(BaseModel):
    catalogue_id: str
    quantity: Decimal = Field(ge=0, le=100000)
    action: str

class Decision(BaseModel):
    action: str


def _public(doc: dict | None) -> dict | None:
    if doc is None: return None
    return {k: (v.isoformat() if isinstance(v, datetime) else v) for k, v in doc.items() if k != "_id"}


def build_router(mongo_client) -> APIRouter:
    db = mongo_client["kitchen_mate"]
    router = APIRouter(prefix="/api/kitchen-mate/v1", tags=["Kitchen Mate"])
    secret = os.environ.get("KITCHEN_MATE_SESSION_SECRET", "")
    google_client_ids = [x.strip() for x in os.environ.get("KITCHEN_MATE_GOOGLE_CLIENT_IDS", "").split(",") if x.strip()]
    msg91_key = os.environ.get("MSG91_AUTH_KEY", "")
    msg91_template = os.environ.get("KITCHEN_MATE_MSG91_TEMPLATE_ID", "")
    if len(secret) < 32:
        raise RuntimeError("KITCHEN_MATE_SESSION_SECRET must be at least 32 characters")

    def utc(value: datetime) -> datetime:
        return value.replace(tzinfo=timezone.utc) if value.tzinfo is None else value.astimezone(timezone.utc)

    def digest(value: str) -> str:
        return hmac.new(secret.encode(), value.encode(), hashlib.sha256).hexdigest()

    async def user_from_bearer(authorization: str = Header(default="")) -> dict:
        if not authorization.startswith("Bearer "): raise HTTPException(401, "Sign in required")
        try:
            payload = jwt.decode(authorization[7:], secret, algorithms=["HS256"], audience="kitchen-mate", issuer="earnalism-kitchen-api")
        except jwt.PyJWTError:
            raise HTTPException(401, "Invalid or expired session")
        session = await db.sessions.find_one({"id": payload.get("sid"), "user_id": payload.get("sub"), "revoked": False})
        if not session or utc(session["expires_at"]) < datetime.now(timezone.utc):
            raise HTTPException(401, "Session expired")
        return {"id": payload["sub"]}

    async def issue_session(identity: str) -> dict:
        now = datetime.now(timezone.utc)
        user = await db.users.find_one_and_update(
            {"identity": identity}, {"$setOnInsert": {"id": str(uuid4()), "identity": identity, "created_at": now}},
            upsert=True, return_document=ReturnDocument.AFTER,
        )
        sid = secrets.token_urlsafe(32)
        expiry = now + timedelta(hours=12)
        await db.sessions.insert_one({"id": sid, "user_id": user["id"], "expires_at": expiry, "revoked": False})
        token = jwt.encode({"sub": user["id"], "sid": sid, "aud": "kitchen-mate", "iss": "earnalism-kitchen-api", "iat": now, "exp": expiry}, secret, algorithm="HS256")
        return {"token": token, "expires_at": expiry.isoformat()}

    @router.post("/auth/otp/request")
    async def request_otp(body: Phone, request: Request):
        if not msg91_key or not msg91_template: raise HTTPException(503, "OTP is not configured")
        now = datetime.now(timezone.utc)
        phone_hash = digest(body.mobile)
        # One atomic counter bounds paid sends across Railway replicas.
        rate = await db.otp_rates.find_one_and_update(
            {"phone_hash": phone_hash, "window": now.strftime("%Y%m%d%H")},
            {"$inc": {"count": 1}, "$setOnInsert": {"expires_at": now + timedelta(hours=2)}},
            upsert=True, return_document=ReturnDocument.AFTER,
        )
        if rate["count"] > 5: raise HTTPException(429, "Try again later")
        code = f"{secrets.randbelow(1000000):06d}"
        async with httpx.AsyncClient(timeout=10) as client:
            try:
                result = await client.post("https://api.msg91.com/api/v5/otp", params={"authkey": msg91_key, "mobile": body.mobile[1:], "template_id": msg91_template, "otp": code})
                result.raise_for_status()
                if result.json().get("type") != "success": raise ValueError("Provider rejected send")
            except (httpx.HTTPError, ValueError):
                raise HTTPException(503, "Could not send code")
        await db.otp_codes.update_one({"phone_hash": phone_hash}, {"$set": {"hash": digest(body.mobile+":"+code), "expires_at": now+timedelta(minutes=10), "attempts": 0}}, upsert=True)
        return {"sent": True}

    @router.post("/auth/otp/verify")
    async def verify_otp(body: Verify):
        key = digest(body.mobile)
        now = datetime.now(timezone.utc)
        doc = await db.otp_codes.find_one({"phone_hash": key})
        if not doc or utc(doc["expires_at"]) < now: raise HTTPException(400, "Code expired")
        if doc.get("attempts", 0) >= 3: raise HTTPException(429, "Too many attempts")
        if not hmac.compare_digest(doc["hash"], digest(body.mobile+":"+body.otp)):
            await db.otp_codes.update_one({"phone_hash": key}, {"$inc": {"attempts": 1}})
            raise HTTPException(400, "Incorrect code")
        await db.otp_codes.delete_one({"phone_hash": key})
        return await issue_session("phone:"+key)

    @router.post("/auth/google")
    async def google_sign_in(body: GoogleCredential):
        if not google_client_ids: raise HTTPException(503, "Google sign-in is not configured")
        info = None
        for audience in google_client_ids:
            try:
                info = id_token.verify_oauth2_token(body.credential, google_requests.Request(), audience)
                break
            except ValueError: pass
        if not info or info.get("email_verified") not in (True, "true") or not info.get("sub"):
            raise HTTPException(401, "Invalid Google credential")
        return await issue_session("google:"+str(info["sub"]))

    @router.post("/auth/logout")
    async def logout(user=Depends(user_from_bearer), authorization: str = Header(default="")):
        payload = jwt.decode(authorization[7:], secret, algorithms=["HS256"], audience="kitchen-mate", issuer="earnalism-kitchen-api")
        await db.sessions.update_one({"id": payload["sid"], "user_id": user["id"]}, {"$set": {"revoked": True}})
        return {"ok": True}

    @router.get("/profile")
    async def get_profile(user=Depends(user_from_bearer)):
        profile = await db.households.find_one({"user_id": user["id"]})
        members = await db.members.find({"user_id": user["id"]}).to_list(100)
        return {"profile": _public(profile), "members": [_public(x) for x in members]}

    @router.put("/profile")
    async def put_profile(body: Profile, user=Depends(user_from_bearer)):
        await db.households.update_one({"user_id": user["id"]}, {"$set": body.model_dump()}, upsert=True)
        return {"profile": _public(await db.households.find_one({"user_id": user["id"]}))}

    @router.post("/members")
    async def add_member(body: Member, user=Depends(user_from_bearer)):
        doc = {"id": str(uuid4()), "user_id": user["id"], **body.model_dump()}
        await db.members.insert_one(doc)
        return {"member": _public(doc)}

    @router.delete("/members/{member_id}")
    async def delete_member(member_id: str, user=Depends(user_from_bearer)):
        result = await db.members.delete_one({"id": member_id, "user_id": user["id"]})
        if not result.deleted_count: raise HTTPException(404, "Member not found")
        return {"ok": True}

    @router.get("/catalogue")
    async def catalogue(user=Depends(user_from_bearer)):
        rows = await db.catalogue.find({}, {"_id": 0}).sort("name", 1).to_list(500)
        return {"items": rows}

    @router.get("/inventory")
    async def inventory(user=Depends(user_from_bearer)):
        rows = await db.inventory.find({"user_id": user["id"]}, {"_id": 0}).to_list(500)
        return {"items": rows}

    @router.put("/inventory")
    async def set_inventory(body: InventoryChange, user=Depends(user_from_bearer)):
        cat = await db.catalogue.find_one({"id": body.catalogue_id}, {"_id": 0})
        if not cat: raise HTTPException(400, "Unknown catalogue item")
        existing = await db.inventory.find_one({"user_id": user["id"], "catalogue_id": body.catalogue_id})
        current = StockStatus(existing["status"]) if existing else StockStatus.ACTIVE
        try: target = resolve_action(body.action, current, body.quantity)
        except ValueError as exc: raise HTTPException(400, str(exc))
        now = datetime.now(timezone.utc)
        doc = {"user_id": user["id"], "catalogue_id": body.catalogue_id, "catalogue": cat,
               "quantity": str(body.quantity), "status": target.value, "updated_at": now}
        async with await mongo_client.start_session() as session:
            async with session.start_transaction():
                await db.inventory.update_one({"user_id": user["id"], "catalogue_id": body.catalogue_id},
                    {"$set": doc, "$setOnInsert": {"id": str(uuid4())}}, upsert=True, session=session)
                await db.inventory_events.insert_one({"id": str(uuid4()), "user_id": user["id"], "catalogue_id": body.catalogue_id,
                    "old_quantity": existing.get("quantity") if existing else None,
                    "new_quantity": str(body.quantity), "action": body.action, "at": now}, session=session)
        if target == StockStatus.ACTIVE:
            events = await db.inventory_events.find({"user_id": user["id"], "catalogue_id": body.catalogue_id},
                {"_id": 0, "at": 1, "new_quantity": 1}).sort("at", -1).to_list(30)
            observations = [Observation(utc(e["at"]), Decimal(e["new_quantity"])) for e in reversed(events)]
            result = predict(body.quantity, observations)
            if result.might_run_out:
                await db.recommendations.update_one({"user_id": user["id"], "catalogue_id": body.catalogue_id, "status": "pending"},
                    {"$setOnInsert": {"id": str(uuid4()), "reason": result.reason,
                     "estimated_days_remaining": result.days_remaining, "created_at": now}}, upsert=True)
            else:
                await db.recommendations.update_many({"user_id": user["id"], "catalogue_id": body.catalogue_id, "status": "pending"},
                    {"$set": {"status": "resolved", "resolved_at": now}})
        return {"item": _public(await db.inventory.find_one({"user_id": user["id"], "catalogue_id": body.catalogue_id}))}

    @router.get("/recommendations")
    async def recommendations(user=Depends(user_from_bearer)):
        rows = await db.recommendations.find({"user_id": user["id"], "$or": [{"status": "pending"}, {"status": "postponed", "remind_at": {"$lte": datetime.now(timezone.utc)}}]}, {"_id": 0}).to_list(100)
        return {"items": [_public(x) for x in rows]}

    @router.post("/recommendations/{recommendation_id}/respond")
    async def respond_to_recommendation(recommendation_id: str, body: Decision, user=Depends(user_from_bearer)):
        now = datetime.now(timezone.utc)
        row = await db.recommendations.find_one({"id": recommendation_id, "user_id": user["id"]})
        if not row: raise HTTPException(404, "Recommendation not found")
        try: status, due = respond(RecommendationStatus.PENDING if row["status"] == "postponed" and utc(row["remind_at"]) <= now else RecommendationStatus(row["status"]), body.action, now)
        except ValueError as exc: raise HTTPException(409, str(exc))
        result = await db.recommendations.update_one({"id": recommendation_id, "user_id": user["id"], "status": row["status"]}, {"$set": {"status": status.value, "remind_at": due, "responded_at": now}})
        if not result.modified_count: raise HTTPException(409, "Recommendation already handled")
        if status == RecommendationStatus.REJECTED:
            await db.inventory.update_one({"user_id": user["id"], "catalogue_id": row["catalogue_id"]}, {"$set": {"status": "dismissed", "updated_at": now}})
        return {"status": status.value, "remind_at": due.isoformat() if due else None}

    @router.get("/health")
    async def health():
        return {"status": "ok"}

    return router


async def ensure_indexes_and_catalogue(mongo_client) -> None:
    db = mongo_client["kitchen_mate"]
    await db.users.create_index("identity", unique=True)
    await db.sessions.create_index("id", unique=True)
    await db.sessions.create_index("expires_at", expireAfterSeconds=0)
    await db.otp_codes.create_index("phone_hash", unique=True)
    await db.otp_codes.create_index("expires_at", expireAfterSeconds=0)
    await db.otp_rates.create_index([("phone_hash", 1), ("window", 1)], unique=True)
    await db.otp_rates.create_index("expires_at", expireAfterSeconds=0)
    await db.households.create_index("user_id", unique=True)
    await db.members.create_index([("user_id", 1), ("id", 1)], unique=True)
    await db.catalogue.create_index("id", unique=True)
    await db.catalogue.create_index("name", unique=True)
    await db.inventory.create_index([("user_id", 1), ("catalogue_id", 1)], unique=True)
    await db.inventory_events.create_index([("user_id", 1), ("catalogue_id", 1), ("at", -1)])
    await db.recommendations.create_index([("user_id", 1), ("catalogue_id", 1), ("status", 1)])
    for name, category, unit in CATALOGUE:
        await db.catalogue.update_one({"name": name}, {"$setOnInsert": {"id": str(uuid4()), "name": name, "category": category, "unit": unit}}, upsert=True)
