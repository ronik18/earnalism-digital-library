"""Kitchen Mate rules, kept independent of FastAPI and MongoDB."""
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from enum import Enum


class StockStatus(str, Enum):
    ACTIVE = "active"
    OUT = "out"
    DISMISSED = "dismissed"


class RecommendationStatus(str, Enum):
    PENDING = "pending"
    ACCEPTED = "accepted"
    POSTPONED = "postponed"
    REJECTED = "rejected"


@dataclass(frozen=True)
class Observation:
    at: datetime
    quantity: Decimal


@dataclass(frozen=True)
class Prediction:
    might_run_out: bool
    days_remaining: int | None
    reason: str


def predict(quantity: Decimal, observations: list[Observation]) -> Prediction:
    if quantity < 0:
        raise ValueError("quantity cannot be negative")
    if quantity == 0:
        return Prediction(True, 0, "Recorded quantity is zero")
    if len(observations) < 3:
        return Prediction(False, None, "More household history is needed")
    ordered = sorted(observations, key=lambda x: x.at)
    used = Decimal(0)
    elapsed = Decimal(0)
    for previous, current in zip(ordered, ordered[1:]):
        difference = previous.quantity - current.quantity
        if difference > 0:
            used += difference
            elapsed += Decimal(str((current.at - previous.at).total_seconds())) / Decimal(86400)
    if used <= 0 or elapsed < 1:
        return Prediction(False, None, "No measured consumption yet")
    days = int((quantity * elapsed / used).to_integral_value(rounding="ROUND_CEILING"))
    return Prediction(days <= 3, days, "Based on recorded quantity decreases")


def resolve_action(action: str, current: StockStatus, quantity: Decimal) -> StockStatus:
    if quantity < 0:
        raise ValueError("quantity cannot be negative")
    if action == "mark_out" and current == StockStatus.ACTIVE:
        return StockStatus.OUT
    if action == "restock" and current in (StockStatus.OUT, StockStatus.DISMISSED) and quantity > 0:
        return StockStatus.ACTIVE
    if action == "queue_back" and current == StockStatus.DISMISSED:
        return StockStatus.OUT
    if action in ("add", "adjust") and current == StockStatus.ACTIVE:
        return StockStatus.ACTIVE
    raise ValueError("invalid stock transition")


def respond(status: RecommendationStatus, action: str, now: datetime) -> tuple[RecommendationStatus, datetime | None]:
    if status != RecommendationStatus.PENDING:
        raise ValueError("recommendation already handled")
    if action == "accept":
        return RecommendationStatus.ACCEPTED, None
    if action == "postpone":
        return RecommendationStatus.POSTPONED, now.astimezone(timezone.utc) + timedelta(days=3)
    if action == "reject":
        return RecommendationStatus.REJECTED, None
    raise ValueError("invalid recommendation response")
