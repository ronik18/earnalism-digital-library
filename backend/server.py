try:
    from backend.catalogue_phase_timing import catalogue_request as _catalogue_request, phase as _catalogue_phase
except ModuleNotFoundError as _catalogue_import_error:
    if _catalogue_import_error.name != "backend":
        raise
    from catalogue_phase_timing import catalogue_request as _catalogue_request, phase as _catalogue_phase

import html
from dotenv import load_dotenv
from pathlib import Path
try:
    from backend.api.schemas import (
        LoginIn,
        ChangePasswordIn,
        TokenOut,
        Category,
        CategoryIn,
        Chapter,
        ChapterIn,
        ChapterReorderIn,
        Book,
        AdminBookSummaryOut,
        PublicChapterOut,
        PublicBookOut,
        BookIn,
        HomeCurationIn,
        CoverPromotionIn,
        BookAudiobookIn,
        AudiobookPresignIn,
        AudiobookReleaseIn,
        ALLOWED_AUDIO_ASSET_KEYS,
        BlogPost,
        BlogPostIn,
        NewsletterIn,
        ContactIn,
        SocialIn,
        BrandIn,
        FeaturedIn,
        ContactStatusIn,
        VALID_CONTACT_STATUSES,
        UserSignupIn,
        UserLoginIn,
        UserOut,
        UserAuthOut,
        GoogleAuthIn,
        OTPRequestIn,
        OTPVerifyIn,
        WalletAdjustIn,
        WalletRefundApproveIn,
        WalletTransactionOut,
        ReaderSessionStartIn,
        ReaderHeartbeatIn,
        ReaderSessionEndIn,
        ReadingPulseIn,
        ReadingPassSessionStartIn,
        ReadingPassLeaseRenewIn,
        ReadingPassSessionEndIn,
        ReadingPassTextPublicationRevocationIn,
            ReadingPassPositionIn,
            ReadingPassPreviewActivationIn,
            ReadingPassSegmentMigrationIn,
            ReadingPassSegmentPromotionIn,
            ReadingPassSegmentBootstrapIn,
        ReaderCompletionIn,
        ReaderMetricIn,
        AnalyticsEventIn,
        SecureReaderEventIn,
        UserStatusIn,
        AdminUserCredentialRotationIn,
        PackOut,
        TopUpCreateIn,
        TopUpCreateOut,
        PaymentVerifyIn,
        PaymentReconcileIn,
    )
except ImportError:  # pragma: no cover - supports uvicorn from backend/
    from api.schemas import (
        LoginIn,
        ChangePasswordIn,
        TokenOut,
        Category,
        CategoryIn,
        Chapter,
        ChapterIn,
        ChapterReorderIn,
        Book,
        AdminBookSummaryOut,
        PublicChapterOut,
        PublicBookOut,
        BookIn,
        HomeCurationIn,
        CoverPromotionIn,
        BookAudiobookIn,
        AudiobookPresignIn,
        AudiobookReleaseIn,
        ALLOWED_AUDIO_ASSET_KEYS,
        BlogPost,
        BlogPostIn,
        NewsletterIn,
        ContactIn,
        SocialIn,
        BrandIn,
        FeaturedIn,
        ContactStatusIn,
        VALID_CONTACT_STATUSES,
        UserSignupIn,
        UserLoginIn,
        UserOut,
        UserAuthOut,
        GoogleAuthIn,
        OTPRequestIn,
        OTPVerifyIn,
        WalletAdjustIn,
        WalletRefundApproveIn,
        WalletTransactionOut,
        ReaderSessionStartIn,
        ReaderHeartbeatIn,
        ReaderSessionEndIn,
        ReadingPulseIn,
        ReadingPassSessionStartIn,
        ReadingPassLeaseRenewIn,
        ReadingPassSessionEndIn,
        ReadingPassTextPublicationRevocationIn,
            ReadingPassPositionIn,
            ReadingPassPreviewActivationIn,
        ReadingPassSegmentMigrationIn,
        ReadingPassSegmentPromotionIn,
        ReadingPassSegmentBootstrapIn,
        ReaderCompletionIn,
        ReaderMetricIn,
        AnalyticsEventIn,
        SecureReaderEventIn,
        UserStatusIn,
        AdminUserCredentialRotationIn,
        PackOut,
        TopUpCreateIn,
        TopUpCreateOut,
        PaymentVerifyIn,
        PaymentReconcileIn,
    )

try:
    from backend.domain.audiobook_release import (
        audiobook_release_fingerprint as _audiobook_release_fingerprint,
        audiobook_release_qa_blockers as _audiobook_release_qa_blockers,
        audiobook_release_qa_summary as _audiobook_release_qa_summary,
        release_sha256 as _release_sha256,
    )
except ImportError:  # pragma: no cover - supports uvicorn from backend/
    from domain.audiobook_release import (
        audiobook_release_fingerprint as _audiobook_release_fingerprint,
        audiobook_release_qa_blockers as _audiobook_release_qa_blockers,
        audiobook_release_qa_summary as _audiobook_release_qa_summary,
        release_sha256 as _release_sha256,
    )

try:
    from backend.domain.reading_billing import (
        billable_reading_seconds as _domain_billable_reading_seconds,
        should_reset_reading_clock as _domain_should_reset_reading_clock,
    )
except ImportError:  # pragma: no cover - supports uvicorn from backend/
    from domain.reading_billing import (
        billable_reading_seconds as _domain_billable_reading_seconds,
        should_reset_reading_clock as _domain_should_reset_reading_clock,
    )

try:
    from backend.domain.reading_pass import (
        PUBLIC_AUDIO_PREVIEW_SECONDS,
        PUBLIC_TEXT_PAGE_COUNT,
        ReadingPassConfig,
        ReadingPassError,
        canonical_segment_chapter_title,
        canonicalize_segment_manifest_chapters,
        canonical_page_records,
        _content_blocks as _canonical_reader_content_blocks,
        public_text_page,
        segment_manifest,
    )
    from backend.reading_pass_service import ReadingPassService, FREE_INDIA_READER_ENTITLEMENT, FREE_INDIA_READER_SLUGS
    from backend import audio_acceptance_budget, paired_audio_acceptance_budget, native_audiobook_replacement, native_audiobook_profiles, purchase_invoice_email
except ImportError:  # pragma: no cover - supports uvicorn from backend/
    from domain.reading_pass import (  # type: ignore
        PUBLIC_AUDIO_PREVIEW_SECONDS,
        PUBLIC_TEXT_PAGE_COUNT,
        ReadingPassConfig,
        ReadingPassError,
        canonical_segment_chapter_title,
        canonicalize_segment_manifest_chapters,
        canonical_page_records,
        _content_blocks as _canonical_reader_content_blocks,
        public_text_page,
        segment_manifest,
    )
    from reading_pass_service import ReadingPassService, FREE_INDIA_READER_ENTITLEMENT, FREE_INDIA_READER_SLUGS  # type: ignore
    import audio_acceptance_budget
    import paired_audio_acceptance_budget
    import purchase_invoice_email
    import native_audiobook_replacement
    import native_audiobook_profiles

try:
    from backend.domain.catalog import (
        CANONICAL_CATEGORY_SLUGS,
        DEFAULT_CATEGORY_SLUG,
        LEGACY_CATEGORY_SLUG_MAP,
        canonical_category_slug,
        category_value_to_slug as _category_value_to_slug,
        normalize_category_slug,
        normalize_text,
        slugify,
    )
except ImportError:  # pragma: no cover - supports uvicorn from backend/
    from domain.catalog import (
        CANONICAL_CATEGORY_SLUGS,
        DEFAULT_CATEGORY_SLUG,
        LEGACY_CATEGORY_SLUG_MAP,
        canonical_category_slug,
        category_value_to_slug as _category_value_to_slug,
        normalize_category_slug,
        normalize_text,
        slugify,
    )

try:
    from backend.domain.chapter_index import (
        CHAPTER_INDEX_CONTRACT_VERSION,
        build_chapter_index_entries,
        chapter_index_entry,
    )
except ImportError:  # pragma: no cover - supports uvicorn from backend/
    from domain.chapter_index import (
        CHAPTER_INDEX_CONTRACT_VERSION,
        build_chapter_index_entries,
        chapter_index_entry,
    )


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

import asyncio
import re
import os
import pickle
import signal
import zlib
import hmac
import hashlib
import html as _html
import io
import json as _json
import secrets
import uuid
import logging
import time
import resource
import math
import bcrypt
import jwt
import unicodedata
from collections import Counter, OrderedDict, defaultdict, deque
from datetime import datetime, timezone, timedelta
from typing import Any, Deque, Dict, List, Mapping, Optional, Tuple
from urllib.parse import quote, unquote, urlencode, urlparse
from urllib.error import HTTPError
from urllib.request import Request as UrlRequest, urlopen

from fastapi import FastAPI, APIRouter, HTTPException, Depends, Request, Response, Cookie, UploadFile, File
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, RedirectResponse, StreamingResponse
try:
    from utils.owned_stream_response import owned_streaming_response
except ModuleNotFoundError:
    from backend.utils.owned_stream_response import owned_streaming_response
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from starlette.middleware.cors import CORSMiddleware
from starlette.middleware.gzip import GZipMiddleware
from contextlib import asynccontextmanager, suppress
from contextvars import ContextVar
from functools import wraps
try:
    import public_metadata_cache as metadata_cache
except ModuleNotFoundError:
    from backend import public_metadata_cache as metadata_cache
from pymongo.errors import PyMongoError
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorGridFSBucket
from pydantic import BaseModel, Field, EmailStr, ConfigDict
from pymongo.errors import (
    AutoReconnect,
    ConnectionFailure,
    DuplicateKeyError,
    ExecutionTimeout,
    NetworkTimeout,
    ServerSelectionTimeoutError,
    WaitQueueTimeoutError,
)
try:
    from publication_workflow_adapter import canonical_update
except ImportError:  # pragma: no cover
    from backend.publication_workflow_adapter import canonical_update

try:
    from rights_engine import RIGHTS_REPORT_FILENAMES, rights_publish_blockers, rights_report_csv, rights_report_rows
except ImportError:  # pragma: no cover - supports package-style test imports
    from backend.rights_engine import RIGHTS_REPORT_FILENAMES, rights_publish_blockers, rights_report_csv, rights_report_rows

try:
    from release_proxy_auth import verify_release_proxy_request
except ImportError:  # pragma: no cover - supports package-style test imports
    from backend.release_proxy_auth import verify_release_proxy_request

try:
    from rights_decision_gate import DecisionGateVerdict, evaluate_runtime_path, load_production_registry, record_sha256, should_deny_runtime_action
except ImportError:  # pragma: no cover - supports package-style test imports
    from backend.rights_decision_gate import DecisionGateVerdict, evaluate_runtime_path, load_production_registry, record_sha256, should_deny_runtime_action
try:
    from evidence_response_ingestion import EvidenceResponseError, ingest_response, initialize_evidence_indexes
except ImportError:  # pragma: no cover
    from backend.evidence_response_ingestion import EvidenceResponseError, ingest_response, initialize_evidence_indexes

try:
    from catalog_truth import (
        CONTROLLED_LAUNCH_CONFIG,
        CONTROLLED_LIVE_BOOK_SLUGS as CATALOG_TRUTH_LIVE_BOOK_SLUGS,
        AUDIO_ENABLED_SLUGS as CATALOG_TRUTH_AUDIO_ENABLED_SLUGS,
        PUBLIC_READER_EXPOSURE_ENABLED,
        AUDIOBOOK_RELEASE_CONVEYOR_SCHEMA,
        PIPELINE_CANDIDATE_SLUGS as CATALOG_TRUTH_PIPELINE_SLUGS,
        PUBLIC_CATALOG_EXCLUDED_SLUGS as CATALOG_TRUTH_EXCLUDED_SLUGS,
        audio_release_qa_status,
        can_expose_audio,
        can_expose_reader,
        clear_controlled_artifact_caches,
        controlled_artifact_dir_candidates,
        controlled_artifact_integrity_quarantined,
        controlled_artifact_status,
        dracula_artifact_status,
        explicit_preview_chapter_ids,
        file_sha256,
        live_approved_mongo_query,
        load_controlled_artifact_book,
        load_dracula_artifact_book,
        public_book_projection,
        read_json_file,
    )
except ImportError:  # pragma: no cover - supports package-style test imports
    from backend.catalog_truth import (
        CONTROLLED_LAUNCH_CONFIG,
        CONTROLLED_LIVE_BOOK_SLUGS as CATALOG_TRUTH_LIVE_BOOK_SLUGS,
        AUDIO_ENABLED_SLUGS as CATALOG_TRUTH_AUDIO_ENABLED_SLUGS,
        PUBLIC_READER_EXPOSURE_ENABLED,
        AUDIOBOOK_RELEASE_CONVEYOR_SCHEMA,
        PIPELINE_CANDIDATE_SLUGS as CATALOG_TRUTH_PIPELINE_SLUGS,
        PUBLIC_CATALOG_EXCLUDED_SLUGS as CATALOG_TRUTH_EXCLUDED_SLUGS,
        audio_release_qa_status,
        can_expose_audio,
        can_expose_reader,
        clear_controlled_artifact_caches,
        controlled_artifact_dir_candidates,
        controlled_artifact_integrity_quarantined,
        controlled_artifact_status,
        dracula_artifact_status,
        explicit_preview_chapter_ids,
        file_sha256,
        live_approved_mongo_query,
        load_controlled_artifact_book,
        load_dracula_artifact_book,
        public_book_projection,
        read_json_file,
    )

try:
    from home_curation import build_home_curated_payload, compact_home_curated_payload, _read_config as home_curation_config
except ImportError:  # pragma: no cover - supports package-style test imports
    from backend.home_curation import build_home_curated_payload, compact_home_curated_payload, _read_config as home_curation_config

try:
    from home_curation_v4 import build_home_curated_payload_v4
except ImportError:  # pragma: no cover - supports package-style test imports
    from backend.home_curation_v4 import build_home_curated_payload_v4

try:
    from home_surface_contracts import LISTENING_SCHEMA_VERSION, build_home_hero_contract, build_home_listening_contract
except ImportError:  # pragma: no cover - supports package-style test imports
    from backend.home_surface_contracts import LISTENING_SCHEMA_VERSION, build_home_hero_contract, build_home_listening_contract

try:
    from audiobook_packages import (
        ACTIVE_RELEASE_SCHEMA_VERSION,
        PACKAGE_SCHEMA_VERSION as AUDIOBOOK_PACKAGE_SCHEMA_VERSION,
        AudiobookPackageValidationError,
        AudiobookReleaseSelectionError,
        canonical_json_bytes,
        select_release_descriptor_sha256,
        validate_active_release_state,
        validate_audiobook_package as validate_audiobook_package_contract,
    )
except ImportError:  # pragma: no cover - supports package-style test imports
    from backend.audiobook_packages import (
        ACTIVE_RELEASE_SCHEMA_VERSION,
        PACKAGE_SCHEMA_VERSION as AUDIOBOOK_PACKAGE_SCHEMA_VERSION,
        AudiobookPackageValidationError,
        AudiobookReleaseSelectionError,
        canonical_json_bytes,
        select_release_descriptor_sha256,
        validate_active_release_state,
        validate_audiobook_package as validate_audiobook_package_contract,
    )

try:
    from config.brand_logo import validate_brand_logo
except ImportError:  # pragma: no cover - supports package-style test imports
    from backend.config.brand_logo import validate_brand_logo

try:
    from config.book_cover import (
        build_private_cover_candidate,
        canonical_cover_kind,
        content_addressed_cover_candidate_asset_id,
        validate_book_cover,
        validate_raster_upload,
    )
except ImportError:  # pragma: no cover - supports package-style test imports
    from backend.config.book_cover import (
        build_private_cover_candidate,
        canonical_cover_kind,
        content_addressed_cover_candidate_asset_id,
        validate_book_cover,
        validate_raster_upload,
    )

try:
    from config.book_cover_promotion import (
        APPROVAL_DECISION as COVER_APPROVAL_DECISION,
        CoverPromotionError,
        promote_cover_candidate,
        validate_immutable_candidate,
    )
except ImportError:  # pragma: no cover - supports package-style test imports
    from backend.config.book_cover_promotion import (
        APPROVAL_DECISION as COVER_APPROVAL_DECISION,
        CoverPromotionError,
        promote_cover_candidate,
        validate_immutable_candidate,
    )


# ---------- Environment / DB ----------
ENVIRONMENT = os.environ.get("ENVIRONMENT", "production").strip().lower()
LOG_LEVEL = os.environ.get("LOG_LEVEL", "INFO").strip().upper()
logging.basicConfig(level=getattr(logging, LOG_LEVEL, logging.INFO), format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)
_PROCESS_STARTED_AT = time.monotonic()


class UTF8JSONResponse(JSONResponse):
    media_type = "application/json; charset=utf-8"

    def render(self, content) -> bytes:
        return _json.dumps(
            content,
            ensure_ascii=False,
            allow_nan=False,
            separators=(",", ":"),
        ).encode("utf-8")


def _env_bool(name: str, default: bool) -> bool:
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() not in {"0", "false", "no", "off"}


def _env_int(name: str, default: int, minimum: int = 1) -> int:
    try:
        return max(minimum, int(os.environ.get(name, default)))
    except (TypeError, ValueError):
        return default


def _env_float(name: str, default: float, minimum: float = 0.1) -> float:
    try:
        return max(minimum, float(os.environ.get(name, default)))
    except (TypeError, ValueError):
        return default


# Railway cost-control defaults are fail-closed: the web service serves API
# traffic only unless an operator explicitly enables expensive jobs.
COST_CONTROL_MODE = _env_bool("COST_CONTROL_MODE", ENVIRONMENT == "production")
ENABLE_BACKGROUND_WORKERS = _env_bool("ENABLE_BACKGROUND_WORKERS", False)
ENABLE_AUDIOBOOK_PIPELINE = _env_bool("ENABLE_AUDIOBOOK_PIPELINE", False)
ENABLE_BOOK_RENDERING_JOBS = _env_bool("ENABLE_BOOK_RENDERING_JOBS", False)
ENABLE_COVER_GENERATION = _env_bool("ENABLE_COVER_GENERATION", False)
# Direct owner cover uploads are a small, authenticated, size-bounded admin
# action. Keep them independent from generative cover jobs so production does
# not require the expensive cover-generation worker to accept finished art.
ENABLE_ADMIN_COVER_UPLOADS = _env_bool("ENABLE_ADMIN_COVER_UPLOADS", True)
# Canonical promotion mutates checksum-bound controlled mirrors and is therefore
# opt-in even though private candidate intake is enabled by default.
ENABLE_ADMIN_COVER_PROMOTIONS = _env_bool("ENABLE_ADMIN_COVER_PROMOTIONS", False)
_EARNALISM_CANONICAL_REPO_ROOT_RAW = os.environ.get(
    "EARNALISM_CANONICAL_REPO_ROOT", ""
).strip()
EARNALISM_CANONICAL_REPO_ROOT: Optional[Path] = (
    Path(_EARNALISM_CANONICAL_REPO_ROOT_RAW).expanduser().resolve()
    if _EARNALISM_CANONICAL_REPO_ROOT_RAW
    else None
)
ENABLE_SCHEDULED_JOBS = _env_bool("ENABLE_SCHEDULED_JOBS", False)
ENABLE_QUEUE_CONSUMER = _env_bool("ENABLE_QUEUE_CONSUMER", False)
ENABLE_ADMIN_MEDIA_UPLOADS = _env_bool("ENABLE_ADMIN_MEDIA_UPLOADS", False)
ENABLE_JOURNAL_MEDIA_UPLOADS = _env_bool("ENABLE_JOURNAL_MEDIA_UPLOADS", False)
ENABLE_STARTUP_DB_MAINTENANCE = _env_bool("ENABLE_STARTUP_DB_MAINTENANCE", not COST_CONTROL_MODE)
MAX_CONCURRENT_JOBS = _env_int("MAX_CONCURRENT_JOBS", 1)
REQUEST_BODY_LIMIT_BYTES = _env_int(
    "REQUEST_BODY_LIMIT_BYTES",
    2 * 1024 * 1024 if COST_CONTROL_MODE else 8 * 1024 * 1024,
)
DOCX_UPLOAD_MAX_BYTES = _env_int(
    "DOCX_UPLOAD_MAX_BYTES",
    8 * 1024 * 1024 if COST_CONTROL_MODE else 50 * 1024 * 1024,
)
CHAPTER_UPLOAD_MAX_BYTES = _env_int(
    "CHAPTER_UPLOAD_MAX_BYTES",
    8 * 1024 * 1024 if COST_CONTROL_MODE else 50 * 1024 * 1024,
)
ADMIN_MEDIA_UPLOAD_MAX_BYTES = _env_int(
    "ADMIN_MEDIA_UPLOAD_MAX_BYTES",
    4 * 1024 * 1024 if COST_CONTROL_MODE else 10 * 1024 * 1024,
)
_expensive_job_state: Dict[str, Any] = {"active": 0, "started": defaultdict(int), "blocked": defaultdict(int)}
_expensive_job_lock: Optional[asyncio.Lock] = None


mongo_url = os.environ.get("MONGODB_URL") or os.environ.get("MONGO_URL")
if not mongo_url:
    raise RuntimeError("MONGODB_URL is required")

def _database_name_from_mongo_url(url: str) -> str:
    parsed = urlparse(url)
    db_name = parsed.path.lstrip("/").split("/", 1)[0]
    return db_name or "earnalism"

MONGODB_MAX_POOL_SIZE = _env_int("MONGODB_MAX_POOL_SIZE", 8 if COST_CONTROL_MODE else 25)
MONGODB_MIN_POOL_SIZE = _env_int("MONGODB_MIN_POOL_SIZE", 1, minimum=0)
MONGODB_MAX_CONNECTING = _env_int("MONGODB_MAX_CONNECTING", 2)
MONGODB_SERVER_SELECTION_TIMEOUT_MS = _env_int("MONGODB_SERVER_SELECTION_TIMEOUT_MS", 15000)
MONGODB_WAIT_QUEUE_TIMEOUT_MS = _env_int("MONGODB_WAIT_QUEUE_TIMEOUT_MS", 5000)
client = AsyncIOMotorClient(
    mongo_url,
    maxPoolSize=MONGODB_MAX_POOL_SIZE,
    minPoolSize=min(MONGODB_MIN_POOL_SIZE, MONGODB_MAX_POOL_SIZE),
    maxConnecting=MONGODB_MAX_CONNECTING,
    serverSelectionTimeoutMS=MONGODB_SERVER_SELECTION_TIMEOUT_MS,
    waitQueueTimeoutMS=MONGODB_WAIT_QUEUE_TIMEOUT_MS,
    uuidRepresentation="standard",
)
db = client[os.environ.get("DB_NAME") or _database_name_from_mongo_url(mongo_url)]
admin_upload_files = AsyncIOMotorGridFSBucket(db, bucket_name="admin_upload_files")

JWT_SECRET = os.environ.get("JWT_SECRET")
if not JWT_SECRET:
    raise RuntimeError("JWT_SECRET is required")
JWT_ALG = "HS256"
JWT_EXPIRE_MINUTES = _env_int("JWT_EXPIRE_MINUTES", 1440)
USER_ACCESS_TOKEN_EXPIRE_MINUTES = _env_int("USER_ACCESS_TOKEN_EXPIRE_MINUTES", 30)
USER_REFRESH_IDLE_MINUTES = _env_int("USER_REFRESH_IDLE_MINUTES", 30)
USER_REFRESH_TOTAL_HOURS = _env_int("USER_REFRESH_TOTAL_HOURS", 12)
READING_PASS_V2_ENABLED = _env_bool("READING_PASS_V2_ENABLED", False)
READING_PASS_SCOPED_ADMISSION_ENABLED = _env_bool("READING_PASS_SCOPED_ADMISSION_ENABLED", False)
TRUSTED_DEVICE_MAX_ACTIVE_SESSIONS = _env_int(
    "TRUSTED_DEVICE_MAX_ACTIVE_SESSIONS", 5 if READING_PASS_V2_ENABLED else 1
)
READING_HEARTBEAT_EARLY_GRACE_SECONDS = _env_int("READING_HEARTBEAT_EARLY_GRACE_SECONDS", 5)
READING_SESSION_IDLE_GRACE_SECONDS = _env_int("READING_SESSION_IDLE_GRACE_SECONDS", 120)
READING_PASS_HEARTBEAT_SECONDS = _env_int("READING_PASS_HEARTBEAT_SECONDS", 10)
READING_PASS_MAX_LEASE_SECONDS = _env_int("READING_PASS_MAX_LEASE_SECONDS", 20)
READING_PASS_RECONNECT_GRACE_SECONDS = _env_int("READING_PASS_RECONNECT_GRACE_SECONDS", 15, minimum=0)
READING_PASS_TEXT_INACTIVITY_SECONDS = _env_int("READING_PASS_TEXT_INACTIVITY_SECONDS", 120)
READING_PASS_CONFIG = ReadingPassConfig(
    heartbeat_seconds=READING_PASS_HEARTBEAT_SECONDS,
    maximum_lease_seconds=READING_PASS_MAX_LEASE_SECONDS,
    reconnect_grace_seconds=READING_PASS_RECONNECT_GRACE_SECONDS,
    text_inactivity_seconds=READING_PASS_TEXT_INACTIVITY_SECONDS,
)
_reading_pass_token_secret = os.environ.get("READING_PASS_TOKEN_SECRET", "").strip()
if READING_PASS_V2_ENABLED and len(_reading_pass_token_secret) < 32:
    raise RuntimeError("READING_PASS_TOKEN_SECRET must be a dedicated secret of at least 32 characters when Reading Pass v2 is enabled")
READING_PASS_TOKEN_SECRET = _reading_pass_token_secret or JWT_SECRET
PURCHASE_INVOICE_CONFIG = purchase_invoice_email.configuration(os.environ)
reading_pass_service = ReadingPassService(
    db=db,
    client=client,
    config=READING_PASS_CONFIG,
    token_secret=READING_PASS_TOKEN_SECRET,
    invoice_email_enabled=PURCHASE_INVOICE_CONFIG is not None,
)

# Keep the original service/database/client identities for payments, refunds and
# all non-renewal operations. Only the original instance renewal method is rebound to the admitted view.
_reading_pass_scoped_admission = None
_reading_pass_scoped_original_service = None
_reading_pass_scoped_renewal_service = None
_reading_pass_scoped_renewal_function = None
_reading_pass_scoped_config = None
_reading_pass_scoped_token_secret = None


def _initialize_reading_pass_scoped_admission() -> None:
    global _reading_pass_scoped_admission
    global _reading_pass_scoped_original_service
    global _reading_pass_scoped_renewal_service
    global _reading_pass_scoped_renewal_function, _reading_pass_scoped_config, _reading_pass_scoped_token_secret
    if not READING_PASS_SCOPED_ADMISSION_ENABLED:
        return
    if _reading_pass_scoped_admission is not None:
        raise RuntimeError("Reading Pass scoped admission already initialized")
    if reading_pass_service.db is not db or reading_pass_service.client is not client:
        raise RuntimeError("Original Reading Pass client/database binding changed")
    function = ReadingPassService.renew_lease
    if getattr(reading_pass_service.renew_lease, "__func__", None) is not function:
        raise RuntimeError("Original renewal implementation changed")
    try:
        from backend.reading_pass_admission import ScopedAdmission
    except ImportError:
        from reading_pass_admission import ScopedAdmission
    admission = ScopedAdmission(client, capacity=8)
    renewal_service = ReadingPassService(
        db=admission.database(db),
        client=admission,
        config=reading_pass_service.config,
        token_secret=reading_pass_service.token_secret,
    )
    # Explicit dependency composition, not a business/HTTP function rewrite.
    reading_pass_service.renew_lease = function.__get__(renewal_service, ReadingPassService)
    _reading_pass_scoped_renewal_function = function
    _reading_pass_scoped_config = reading_pass_service.config
    _reading_pass_scoped_token_secret = reading_pass_service.token_secret
    _reading_pass_scoped_original_service = reading_pass_service
    _reading_pass_scoped_renewal_service = renewal_service
    _reading_pass_scoped_admission = admission


def _reading_pass_renewal_engine():
    """Validate opt-in composition; never select a raw enabled bypass."""
    if not READING_PASS_SCOPED_ADMISSION_ENABLED:
        return reading_pass_service
    original = _reading_pass_scoped_original_service
    renewal = _reading_pass_scoped_renewal_service
    admission = _reading_pass_scoped_admission
    function = _reading_pass_scoped_renewal_function
    if (
        admission is None or admission.closed or original is None or renewal is None
        or reading_pass_service is not original
        or getattr(original, "db", None) is not db or getattr(original, "client", None) is not client
        or getattr(admission, "raw", None) is not client or getattr(renewal, "client", None) is not admission
        or getattr(getattr(renewal, "db", None), "raw", None) is not db
        or getattr(original, "config", None) is not _reading_pass_scoped_config
        or getattr(renewal, "config", None) is not _reading_pass_scoped_config
        or getattr(original, "token_secret", None) != _reading_pass_scoped_token_secret
        or getattr(renewal, "token_secret", None) != _reading_pass_scoped_token_secret
        or function is not ReadingPassService.renew_lease
        or getattr(getattr(original, "renew_lease", None), "__self__", None) is not renewal
        or getattr(getattr(original, "renew_lease", None), "__func__", None) is not function
    ):
        raise HTTPException(status_code=503, detail="Reading Pass admission binding unavailable")
    return renewal


async def _drain_reading_pass_scoped_admission(deadline: float) -> None:
    if not READING_PASS_SCOPED_ADMISSION_ENABLED:
        return
    if _reading_pass_scoped_admission is None:
        raise RuntimeError("Reading Pass admission shutdown binding is missing")
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        _reading_pass_scoped_admission.closed = True
        raise asyncio.TimeoutError("Reading Pass admission drain budget exhausted")
    await _reading_pass_scoped_admission.drain(timeout=remaining)


SESSION_TOUCH_INTERVAL_SECONDS = _env_int("SESSION_TOUCH_INTERVAL_SECONDS", 60)
if SESSION_TOUCH_INTERVAL_SECONDS > 0:
    SESSION_TOUCH_INTERVAL_SECONDS = min(
        SESSION_TOUCH_INTERVAL_SECONDS,
        max(1, (USER_REFRESH_IDLE_MINUTES * 60) // 2),
    )
ADMIN_EMAIL = os.environ.get("ADMIN_EMAIL", "admin@theearnalism.com").strip()
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "").strip()
SEED_TEST_READER = os.environ.get("SEED_TEST_READER", "false").strip().lower() == "true"
SEED_TEST_READER_EMAIL = os.environ.get("SEED_TEST_READER_EMAIL", "reader@earnalism.com").strip()
SEED_TEST_READER_PASSWORD = os.environ.get("SEED_TEST_READER_PASSWORD", "").strip()

# Cookie config — httpOnly session cookie. SECURE flag is on by default (HTTPS in prod);
# can be disabled via env for plain-HTTP local dev only.
SESSION_COOKIE = "ear_session"
USER_REFRESH_COOKIE = "ear_user_refresh"
USER_DEVICE_COOKIE = "ear_user_device"
SESSION_TTL_SECONDS = JWT_EXPIRE_MINUTES * 60
COOKIE_SECURE = os.environ.get("COOKIE_SECURE", "true").lower() != "false"
COOKIE_SAMESITE = os.environ.get("COOKIE_SAMESITE", "lax")

# Trial-safe horizontal-scaling switch. Keep false on Railway Trial. When Pro is
# active, set MULTI_REPLICA_ENABLED=true with REDIS_URL so shared request state
# moves out of each process.
MULTI_REPLICA_ENABLED = _env_bool("MULTI_REPLICA_ENABLED", False)
REDIS_URL = os.environ.get("REDIS_URL", "").strip()
REDIS_KEY_PREFIX = os.environ.get("REDIS_KEY_PREFIX", "earnalism").strip() or "earnalism"
REDIS_CACHE_ENABLED = _env_bool("REDIS_CACHE_ENABLED", bool(REDIS_URL) or MULTI_REPLICA_ENABLED)
# Opt-in public metadata only; does not enable auth, wallet or limiter state.
REDIS_PUBLIC_METADATA_ENABLED = _env_bool("REDIS_PUBLIC_METADATA_ENABLED", False)
REDIS_CACHE_FAIL_FAST = _env_bool("REDIS_CACHE_FAIL_FAST", MULTI_REPLICA_ENABLED)
REDIS_SOCKET_CONNECT_TIMEOUT_SECONDS = _env_float("REDIS_SOCKET_CONNECT_TIMEOUT_SECONDS", 2.0)
REDIS_SOCKET_TIMEOUT_SECONDS = _env_float("REDIS_SOCKET_TIMEOUT_SECONDS", 2.0)
REDIS_CACHE_COMPRESS_MIN_BYTES = _env_int("REDIS_CACHE_COMPRESS_MIN_BYTES", 4096)
REDIS_CACHE_TTL_JITTER_SECONDS = _env_int("REDIS_CACHE_TTL_JITTER_SECONDS", 30, minimum=0)
REDIS_CONFIGURE_ON_STARTUP = _env_bool("REDIS_CONFIGURE_ON_STARTUP", False)
REDIS_MAXMEMORY = os.environ.get("REDIS_MAXMEMORY", "").strip()
REDIS_MAXMEMORY_POLICY = os.environ.get("REDIS_MAXMEMORY_POLICY", "volatile-lfu").strip()
USER_AUTH_CACHE_TTL_SECONDS = _env_int("USER_AUTH_CACHE_TTL_SECONDS", 20)
USER_SESSION_CACHE_TTL_SECONDS = _env_int("USER_SESSION_CACHE_TTL_SECONDS", 20)
USER_WALLET_CACHE_TTL_SECONDS = _env_int("USER_WALLET_CACHE_TTL_SECONDS", 8)
USER_TRANSACTIONS_CACHE_TTL_SECONDS = _env_int("USER_TRANSACTIONS_CACHE_TTL_SECONDS", 20)
USER_PAYMENT_INTENTS_CACHE_TTL_SECONDS = _env_int("USER_PAYMENT_INTENTS_CACHE_TTL_SECONDS", 15)
READER_MANIFEST_CACHE_TTL_SECONDS = _env_int("READER_MANIFEST_CACHE_TTL_SECONDS", 1800)
READER_BOOK_CACHE_TTL_SECONDS = _env_int("READER_BOOK_CACHE_TTL_SECONDS", 900)
READER_CHAPTER_CACHE_TTL_SECONDS = _env_int("READER_CHAPTER_CACHE_TTL_SECONDS", 3600)
READER_RUM_ENABLED = _env_bool("READER_RUM_ENABLED", True)
READER_RUM_SAMPLE_RATE = min(1.0, _env_float("READER_RUM_SAMPLE_RATE", 0.15, minimum=0.0))
READER_RUM_SLOW_MS = _env_int("READER_RUM_SLOW_MS", 1800)
READER_RUM_AGGREGATE_TTL_SECONDS = _env_int("READER_RUM_AGGREGATE_TTL_SECONDS", 7 * 24 * 3600)
STARTUP_MAINTENANCE_VERSION = os.environ.get("STARTUP_MAINTENANCE_VERSION", "2026-06-03-autoscale-v2").strip()
STARTUP_MAINTENANCE_LOCK_SECONDS = _env_int("STARTUP_MAINTENANCE_LOCK_SECONDS", 180)
STARTUP_MAINTENANCE_WAIT_SECONDS = _env_int("STARTUP_MAINTENANCE_WAIT_SECONDS", 45)
STARTUP_MAINTENANCE_DONE_TTL_SECONDS = _env_int("STARTUP_MAINTENANCE_DONE_TTL_SECONDS", 600)
STARTUP_DB_MAINTENANCE_ATTEMPTS = _env_int("STARTUP_DB_MAINTENANCE_ATTEMPTS", 5)
_redis_client: Any = None
_redis_available = False
_cache_stats: Dict[str, int] = defaultdict(int)
_redis_config_status: Dict[str, Any] = {}


# ---------- Razorpay test-mode config ----------
RAZORPAY_KEY_ID = os.environ.get("RAZORPAY_KEY_ID", "").strip()
RAZORPAY_KEY_SECRET = os.environ.get("RAZORPAY_KEY_SECRET", "").strip()
RAZORPAY_WEBHOOK_SECRET = os.environ.get("RAZORPAY_WEBHOOK_SECRET", "").strip()
RAZORPAY_MODE = os.environ.get("RAZORPAY_MODE", "test").strip().lower()
TOPUP_INTENT_TTL_SECONDS = _env_int("TOPUP_INTENT_TTL_SECONDS", 24 * 60 * 60, minimum=60)

B2_S3_ENDPOINT = (os.environ.get("B2_S3_ENDPOINT") or os.environ.get("B2_ENDPOINT") or "").strip().rstrip("/")
B2_REGION = os.environ.get("B2_REGION", "").strip()
B2_BUCKET = (os.environ.get("B2_BUCKET") or os.environ.get("B2_BUCKET_NAME") or "").strip()
B2_ACCESS_KEY_ID = (os.environ.get("B2_ACCESS_KEY_ID") or os.environ.get("B2_KEY_ID") or "").strip()
B2_SECRET_ACCESS_KEY = (os.environ.get("B2_SECRET_ACCESS_KEY") or os.environ.get("B2_APP_KEY") or "").strip()
B2_PRIVATE_AUDIO_S3_ENDPOINT = (
    os.environ.get("B2_PRIVATE_AUDIO_S3_ENDPOINT")
    or os.environ.get("B2_PRIVATE_QA_S3_ENDPOINT")
    or ""
).strip().rstrip("/")
B2_PRIVATE_AUDIO_REGION = (
    os.environ.get("B2_PRIVATE_AUDIO_REGION")
    or os.environ.get("B2_PRIVATE_QA_REGION")
    or ""
).strip()
B2_PRIVATE_AUDIO_BUCKET = (
    os.environ.get("B2_PRIVATE_AUDIO_BUCKET")
    or os.environ.get("B2_PRIVATE_QA_BUCKET")
    or ""
).strip()
B2_PRIVATE_AUDIO_ACCESS_KEY_ID = (
    os.environ.get("B2_PRIVATE_AUDIO_ACCESS_KEY_ID")
    or os.environ.get("B2_PRIVATE_QA_ACCESS_KEY_ID")
    or ""
).strip()
B2_PRIVATE_AUDIO_SECRET_ACCESS_KEY = (
    os.environ.get("B2_PRIVATE_AUDIO_SECRET_ACCESS_KEY")
    or os.environ.get("B2_PRIVATE_QA_SECRET_ACCESS_KEY")
    or ""
).strip()
B2_AUDIOBOOK_PROD_S3_ENDPOINT = os.environ.get("B2_AUDIOBOOK_PROD_S3_ENDPOINT", "").strip().rstrip("/")
B2_AUDIOBOOK_PROD_REGION = os.environ.get("B2_AUDIOBOOK_PROD_REGION", "").strip()
B2_AUDIOBOOK_PROD_BUCKET = os.environ.get("B2_AUDIOBOOK_PROD_BUCKET", "").strip()
B2_AUDIOBOOK_PROD_READ_ACCESS_KEY_ID = os.environ.get(
    "B2_AUDIOBOOK_PROD_READ_ACCESS_KEY_ID",
    "",
).strip()
B2_AUDIOBOOK_PROD_READ_SECRET_ACCESS_KEY = os.environ.get(
    "B2_AUDIOBOOK_PROD_READ_SECRET_ACCESS_KEY",
    "",
).strip()
B2_AUDIOBOOK_PROD_WRITE_ACCESS_KEY_ID = (
    os.environ.get("B2_AUDIOBOOK_PROD_WRITE_ACCESS_KEY_ID")
    or B2_ACCESS_KEY_ID
).strip()
B2_AUDIOBOOK_PROD_WRITE_SECRET_ACCESS_KEY = (
    os.environ.get("B2_AUDIOBOOK_PROD_WRITE_SECRET_ACCESS_KEY")
    or B2_SECRET_ACCESS_KEY
).strip()

# Dependency-free per-process rate limits. For multi-instance scaling, move this
# counter to Redis or an edge/WAF layer so limits are shared across replicas.
RATE_LIMIT_ENABLED = _env_bool("RATE_LIMIT_ENABLED", True)
RATE_LIMIT_WINDOW_SECONDS = _env_int("RATE_LIMIT_WINDOW_SECONDS", 60)
# No activation default: a finite policy must be explicitly admitted first.
REDIS_LIMITER_SLOTS = _env_int("REDIS_LIMITER_SLOTS", 0, minimum=0)
REDIS_LIMITER_GENERATION = os.environ.get("REDIS_LIMITER_GENERATION", "").strip()
RATE_LIMIT_DEFAULT_PER_MINUTE = _env_int("RATE_LIMIT_DEFAULT_PER_MINUTE", 1200)
RATE_LIMIT_PUBLIC_PER_MINUTE = _env_int("RATE_LIMIT_PUBLIC_PER_MINUTE", 30000)
RATE_LIMIT_READER_PER_MINUTE = _env_int("RATE_LIMIT_READER_PER_MINUTE", 15000)
RATE_LIMIT_AUTH_PER_MINUTE = _env_int("RATE_LIMIT_AUTH_PER_MINUTE", 120)
RATE_LIMIT_PAYMENT_PER_MINUTE = _env_int("RATE_LIMIT_PAYMENT_PER_MINUTE", 300)
RATE_LIMIT_WEBHOOK_PER_MINUTE = _env_int("RATE_LIMIT_WEBHOOK_PER_MINUTE", 600)
RATE_LIMIT_ANALYTICS_PER_MINUTE = _env_int("RATE_LIMIT_ANALYTICS_PER_MINUTE", 1800)
RATE_LIMIT_UPLOAD_PER_MINUTE = _env_int("RATE_LIMIT_UPLOAD_PER_MINUTE", 60)
RATE_LIMIT_READING_PASS_PER_MINUTE = _env_int("RATE_LIMIT_READING_PASS_PER_MINUTE", 180)
_rate_limit_hits: Dict[str, Deque[float]] = defaultdict(deque)
_rate_limit_next_sweep = 0.0

# Small per-process cache for anonymous public catalogue reads. It intentionally
# excludes authenticated/user/admin routes. In multi-replica mode it is backed by
# Redis so public cache reads and invalidation are shared across Railway replicas.
PUBLIC_CACHE_ENABLED = _env_bool("PUBLIC_CACHE_ENABLED", True)
PUBLIC_CACHE_TTL_SECONDS = _env_int("PUBLIC_CACHE_TTL_SECONDS", 300)
PUBLIC_CACHE_MAX_ENTRIES = _env_int("PUBLIC_CACHE_MAX_ENTRIES", 96 if COST_CONTROL_MODE else 256)
HOME_BOOK_LIMIT = _env_int("HOME_BOOK_LIMIT", 120 if COST_CONTROL_MODE else 500)
HOME_BOOK_PAGE_DEFAULT_LIMIT = _env_int("HOME_BOOK_PAGE_DEFAULT_LIMIT", 8)
HOME_BOOK_PAGE_MAX_LIMIT = _env_int("HOME_BOOK_PAGE_MAX_LIMIT", 24)
HEALTH_CACHE_TTL_SECONDS = _env_int("HEALTH_CACHE_TTL_SECONDS", 5)
_public_cache: "OrderedDict[str, Tuple[float, Any]]" = OrderedDict()
_health_cache: dict = {"expires_at": 0.0, "payload": None}
_public_cache_generation = 0
_shutdown_state: dict = {"draining": False, "inflight": 0}


def _cloudinary_config_detected() -> bool:
    return bool(
        os.environ.get("CLOUDINARY_CLOUD_NAME")
        and os.environ.get("CLOUDINARY_API_KEY")
        and os.environ.get("CLOUDINARY_API_SECRET")
    )


def _cost_control_flags() -> Dict[str, Any]:
    return {
        "cost_control_mode": COST_CONTROL_MODE,
        "background_workers_enabled": ENABLE_BACKGROUND_WORKERS,
        "audiobook_pipeline_enabled": ENABLE_AUDIOBOOK_PIPELINE,
        "book_rendering_jobs_enabled": ENABLE_BOOK_RENDERING_JOBS,
        "cover_generation_enabled": ENABLE_COVER_GENERATION,
        "admin_cover_uploads_enabled": ENABLE_ADMIN_COVER_UPLOADS,
        "scheduled_jobs_enabled": ENABLE_SCHEDULED_JOBS,
        "queue_consumer_enabled": ENABLE_QUEUE_CONSUMER,
        "admin_media_uploads_enabled": ENABLE_ADMIN_MEDIA_UPLOADS,
        "startup_db_maintenance_enabled": ENABLE_STARTUP_DB_MAINTENANCE,
        "max_concurrent_jobs": MAX_CONCURRENT_JOBS,
        "request_body_limit_bytes": REQUEST_BODY_LIMIT_BYTES,
        "docx_upload_max_bytes": DOCX_UPLOAD_MAX_BYTES,
        "chapter_upload_max_bytes": CHAPTER_UPLOAD_MAX_BYTES,
        "admin_media_upload_max_bytes": ADMIN_MEDIA_UPLOAD_MAX_BYTES,
        "mongodb_max_pool_size": MONGODB_MAX_POOL_SIZE,
        "public_cache_max_entries": PUBLIC_CACHE_MAX_ENTRIES,
        "home_book_limit": HOME_BOOK_LIMIT,
    }


def _log_cost_control_startup() -> None:
    logger.info(
        "Railway cost-control startup: %s",
        _json.dumps(
            {
                **_cost_control_flags(),
                "openai_key_detected": bool(os.environ.get("OPENAI_API_KEY")),
                "cloudinary_config_detected": _cloudinary_config_detected(),
                "b2_storage_config_detected": _b2_is_configured() if "_b2_is_configured" in globals() else False,
            },
            sort_keys=True,
            ensure_ascii=True,
        ),
    )


def _request_body_limit_for_path(path: str) -> int:
    if path in {"/api/upload_docx", "/api/admin/books/import-template"}:
        return DOCX_UPLOAD_MAX_BYTES
    if path.startswith("/api/admin/books/") and path.endswith("/cover"):
        return ADMIN_MEDIA_UPLOAD_MAX_BYTES
    if path.startswith("/api/admin/books/") and "/chapters/" in path and path.endswith("/upload"):
        return CHAPTER_UPLOAD_MAX_BYTES
    if path == "/api/admin/upload/image":
        return ADMIN_MEDIA_UPLOAD_MAX_BYTES
    return REQUEST_BODY_LIMIT_BYTES


def _require_expensive_job_enabled(job_type: str, *, enabled: bool, confirm_expensive_job: bool) -> None:
    if not enabled:
        _expensive_job_state["blocked"][job_type] += 1
        raise HTTPException(
            status_code=503,
            detail=(
                f"{job_type} is disabled on the production web service by cost-control mode. "
                "Run the explicit manual worker/pipeline command with the matching ENABLE_* flag instead."
            ),
        )
    if not confirm_expensive_job:
        _expensive_job_state["blocked"][job_type] += 1
        raise HTTPException(
            status_code=400,
            detail=f"Set confirm_expensive_job=true to run {job_type}.",
        )


def _expensive_job_lock_for_loop() -> asyncio.Lock:
    global _expensive_job_lock
    if _expensive_job_lock is None:
        _expensive_job_lock = asyncio.Lock()
    return _expensive_job_lock


@asynccontextmanager
async def _expensive_job_slot(job_type: str):
    lock = _expensive_job_lock_for_loop()
    async with lock:
        active = int(_expensive_job_state.get("active", 0))
        if active >= MAX_CONCURRENT_JOBS:
            _expensive_job_state["blocked"][job_type] += 1
            raise HTTPException(
                status_code=429,
                detail=f"Maximum expensive job concurrency reached ({MAX_CONCURRENT_JOBS}).",
            )
        _expensive_job_state["active"] = active + 1
        _expensive_job_state["started"][job_type] += 1
    try:
        logger.warning("Starting explicitly confirmed expensive job: %s", job_type)
        yield
    finally:
        async with lock:
            _expensive_job_state["active"] = max(0, int(_expensive_job_state.get("active", 1)) - 1)

# Controlled-launch public truth gate. The production database can contain
# older published records, but the public launch surface must expose only the
# rights-approved Tier A core reading candidate until the next approval packet
# is intentionally merged.
CONTROLLED_PUBLICATION_TRUTH_GATE_VERSION = "audio-contract-v17"
# Rotate only public catalog/home cache keys for controlled-cover precedence.
# Reader/audio manifest cache namespaces remain unchanged.
PUBLIC_CATALOG_TRUTH_CACHE_VERSION = "canonical-preview-bounded-v3"
READER_CONTENT_RENDER_VERSION = "semantic-html-v1"
CONTROLLED_LIVE_BOOK_SLUGS = CATALOG_TRUTH_LIVE_BOOK_SLUGS
CONTROLLED_PIPELINE_SLUGS = tuple(sorted(CATALOG_TRUTH_PIPELINE_SLUGS))
CONTROLLED_AUDIO_ENABLED_SLUGS = tuple(sorted(CATALOG_TRUTH_AUDIO_ENABLED_SLUGS))
PUBLIC_PAID_COMMERCE_ENABLED = CONTROLLED_LAUNCH_CONFIG.get("public_paid_commerce_enabled") is True
TEXT_ACCESS_MODE = CONTROLLED_LAUNCH_CONFIG.get("text_access_mode", "PILOT_FULL_FREE")
if TEXT_ACCESS_MODE not in {"PILOT_FULL_FREE", "COMMERCIAL_ENTITLEMENT"}:
    raise RuntimeError("Invalid controlled text access mode")
TITLE_ACCESS_MODES = CONTROLLED_LAUNCH_CONFIG.get("title_access_modes", {})
if not isinstance(TITLE_ACCESS_MODES, dict) or any(
    not isinstance(slug, str)
    or not slug.strip()
    or mode not in {"PILOT_FULL_FREE", "COMMERCIAL_ENTITLEMENT"}
    for slug, mode in TITLE_ACCESS_MODES.items()
):
    raise RuntimeError("Invalid per-title text access modes")

# Server-owned pack catalogue. Frontend cannot influence amount/minutes.
# amount is in PAISE (Razorpay's smallest INR unit); minutes is integer minutes.
PACKS: List[dict] = [
    {
        "id": "30m",
        "label": "The Opening Hour",
        "minutes": 30,
        "amount_paise": 4900,
        "price_inr": 49,
        "note": "Continue after the free preview, one careful sitting at a time.",
    },
    {
        "id": "1h",
        "label": "The Quiet Hour",
        "minutes": 60,
        "amount_paise": 8900,
        "price_inr": 89,
        "note": "An unhurried first return to any eligible title.",
    },
    {
        "id": "3h",
        "label": "The Deep Reading Pass",
        "minutes": 180,
        "amount_paise": 23900,
        "price_inr": 239,
        "note": "A longer weekend return to the classics you choose.",
    },
    {
        "id": "10h",
        "label": "The Reader’s Reserve",
        "minutes": 600,
        "amount_paise": 49900,
        "price_inr": 499,
        "note": "Ten quiet hours kept for every eligible classic.",
    },
]
PACKS_BY_ID = {p["id"]: p for p in PACKS}
READER_STREAK_REWARD_KEY = "reader_reserve_streak_3"
READER_STREAK_REQUIRED_DAYS = 3
READER_STREAK_REWARD_SECONDS = 10 * 60


def razorpay_keys_configured() -> bool:
    return bool(RAZORPAY_KEY_ID and RAZORPAY_KEY_SECRET)


def _title_text_access_mode(slug: str) -> Optional[str]:
    """Resolve a title's access mode; unknown titles fail closed."""
    normalized = str(slug or "").strip().lower()
    configured = TITLE_ACCESS_MODES.get(normalized)
    if configured in {"PILOT_FULL_FREE", "COMMERCIAL_ENTITLEMENT"}:
        return configured
    # Compatibility for test fixtures and older configs: only the existing
    # free pilot may inherit the legacy global mode. New titles require an
    # explicit per-title mode before they can be admitted.
    if normalized in FREE_INDIA_READER_SLUGS:
        return TEXT_ACCESS_MODE
    return None


def _production_payment_ready() -> bool:
    """Never expose test/simulated wallet credit as production commerce."""
    return (
        ENVIRONMENT != "production"
        or (
            RAZORPAY_MODE == "live"
            and razorpay_keys_configured()
            and bool(RAZORPAY_WEBHOOK_SECRET)
        )
    )


def _public_paid_commerce_available() -> bool:
    return PUBLIC_PAID_COMMERCE_ENABLED is True and _production_payment_ready()


def get_razorpay_client():
    """Lazy-import the SDK so the app boots even if it's not installed."""
    if not razorpay_keys_configured():
        return None
    try:
        import razorpay  # type: ignore
    except ImportError:
        return None
    return razorpay.Client(auth=(RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET))


def _public_paid_commerce_enabled_or_404() -> None:
    """Keep unfinished checkout unavailable even when a caller bypasses the UI."""
    if not _public_paid_commerce_available():
        raise HTTPException(status_code=404, detail="Paid checkout is not available in this launch.")


def _hmac_sha256_hex(secret: str, body: bytes) -> str:
    return hmac.new(secret.encode("utf-8"), body, hashlib.sha256).hexdigest()

def _verified_razorpay_signature(secret: str, raw_body: bytes, signature_values: list[str]) -> tuple[bool, str]:
    if len(signature_values) != 1:
        return False, "missing" if not signature_values else "ambiguous"
    signature = signature_values[0]
    if not re.fullmatch(r"[0-9a-fA-F]{64}", signature or ""):
        return False, "malformed"
    expected = _hmac_sha256_hex(secret, raw_body)
    valid = hmac.compare_digest(expected, signature.lower())
    return valid, "valid" if valid else "invalid"


def _razorpay_payment_matches_intent(payment: dict, intent: dict) -> bool:
    """Accept only the exact, captured provider payment for this server order.

    A checkout signature authenticates the browser return, but the wallet must
    not rely on browser state to decide whether money was captured. Both the
    direct verification path and the signed webhook path use this predicate
    before they can enter the atomic credit transaction.
    """
    try:
        amount_matches = int(payment.get("amount", -1)) == int(intent["amount_paise"])
    except (TypeError, ValueError):
        amount_matches = False
    return (
        str(payment.get("order_id") or "") == str(intent["razorpay_order_id"])
        and str(payment.get("currency") or "").upper() == str(intent.get("currency") or "").upper()
        and str(payment.get("status") or "").lower() == "captured"
        and bool(payment.get("id"))
        and amount_matches
    )


def _fetch_captured_razorpay_payment(intent: dict, payment_id: str) -> dict:
    """Fetch the authoritative provider record for a browser success return."""
    client = get_razorpay_client()
    if client is None:
        raise HTTPException(status_code=503, detail="Razorpay is not configured")
    try:
        payment = client.payment.fetch(payment_id)
    except Exception as exc:
        logger.warning("Razorpay payment.fetch failed for verification", exc_info=True)
        raise HTTPException(status_code=502, detail="Could not verify payment with Razorpay") from exc
    if (not isinstance(payment, dict)
            or str(payment.get("id") or "") != str(payment_id)
            or not _razorpay_payment_matches_intent(payment, intent)):
        raise HTTPException(status_code=409, detail="Payment is not captured for this Reading Pass order")
    return payment


# ---------- Auth helpers ----------
def hash_password(p: str) -> str:
    return bcrypt.hashpw(p.encode(), bcrypt.gensalt()).decode()

def verify_password(p: str, h: Optional[str]) -> bool:
    if not h or not isinstance(h, str):
        return False
    try:
        return bcrypt.checkpw(p.encode(), h.encode())
    except (TypeError, ValueError):
        return False


def _password_login_unavailable_detail(user: dict) -> str:
    provider = str(user.get("auth_provider") or "this sign-in method").replace("_", " ")
    if provider == "email":
        provider = "this account"
    return (
        f"This account was created with {provider} and does not have a password credential yet. "
        "Please use the original sign-in method or contact sales@reoenterprise.org to add a password."
    )


def _has_password_credential(user: Optional[dict]) -> bool:
    return bool(user and isinstance(user.get("password_hash"), str) and user.get("password_hash"))

def create_token(sub: str, email: str) -> str:
    payload = {
        "sub": sub,
        "email": email,
        "role": "admin",
        "exp": datetime.now(timezone.utc) + timedelta(minutes=JWT_EXPIRE_MINUTES),
        "type": "access",
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALG)


async def _active_admin_from_payload(payload: dict) -> Optional[dict]:
    """Resolve admin authority from current server-side state.

    The signed role claim is only a routing hint. It is never sufficient to
    grant administrator access because a user can be demoted or disabled
    after a token is issued.
    """
    subject = payload.get("sub")
    if not isinstance(subject, str) or not subject:
        return None
    users = getattr(db, "users", None)
    if users is None:
        return None
    user = await users.find_one({"id": subject}, {"_id": 0})
    if not user or user.get("role") != "admin":
        return None
    if user.get("status") in {"blocked", "disabled", "inactive", "revoked"}:
        return None
    if user.get("is_active") is False or user.get("admin_active") is False:
        return None
    return user

def create_user_token(sub: str, email: str, session_id: str, device_fingerprint: str) -> str:
    payload = {
        "sub": sub,
        "email": email,
        "role": "user",
        "sid": session_id,
        "fp": device_fingerprint,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=USER_ACCESS_TOKEN_EXPIRE_MINUTES),
        "type": "access",
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALG)


def _as_utc_dt(value) -> Optional[datetime]:
    if isinstance(value, datetime):
        return value.replace(tzinfo=timezone.utc) if value.tzinfo is None else value.astimezone(timezone.utc)
    if isinstance(value, str) and value:
        try:
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
            return parsed.replace(tzinfo=timezone.utc) if parsed.tzinfo is None else parsed.astimezone(timezone.utc)
        except ValueError:
            return None
    return None


def _hash_secret(value: str) -> str:
    return hmac.new(JWT_SECRET.encode("utf-8"), value.encode("utf-8"), hashlib.sha256).hexdigest()


def _legacy_device_fingerprint(request: Request) -> str:
    ua = request.headers.get("user-agent", "")[:240]
    lang = request.headers.get("accept-language", "")[:80]
    browser_hint = request.headers.get("x-client-fingerprint", "")[:120]
    raw = f"{_client_ip(request)}|{ua}|{lang}|{browser_hint}"
    return _hash_secret(raw)


def _user_device_id(request: Request) -> str:
    value = request.cookies.get(USER_DEVICE_COOKIE, "")
    return value if isinstance(value, str) and re.fullmatch(r"[a-f0-9]{64}", value) else ""


def _device_fingerprint(request: Request) -> str:
    device_id = _user_device_id(request)
    if device_id:
        return _hash_secret(f"reader-device-v1|{device_id}")
    return _legacy_device_fingerprint(request)


def _set_user_device_cookie(response: Response, device_id: str) -> None:
    response.set_cookie(
        key=USER_DEVICE_COOKIE, value=device_id,
        max_age=USER_REFRESH_TOTAL_HOURS * 3600,
        httponly=True, secure=COOKIE_SECURE, samesite=COOKIE_SAMESITE, path="/",
    )


def _set_user_refresh_cookie(response: Response, refresh_token: str) -> None:
    response.set_cookie(
        key=USER_REFRESH_COOKIE,
        value=refresh_token,
        max_age=USER_REFRESH_TOTAL_HOURS * 3600,
        httponly=True,
        secure=COOKIE_SECURE,
        samesite=COOKIE_SAMESITE,
        path="/",
    )


def _clear_user_refresh_cookie(response: Response) -> None:
    response.delete_cookie(
        key=USER_REFRESH_COOKIE,
        httponly=True,
        secure=COOKIE_SECURE,
        samesite=COOKIE_SAMESITE,
        path="/",
    )


async def _create_user_session(user: dict, request: Request, response: Response) -> str:
    """Create a new reader session and revoke older active sessions.

    TRUSTED_DEVICE_MAX_ACTIVE_SESSIONS defaults to 1, which enforces one active
    login. Raising it later allows a small trusted-device whitelist without
    changing token semantics.
    """
    # Never mint a reader token or write reader sessions for another role.
    if user.get("role") != "user":
        raise HTTPException(status_code=403, detail="User access required")
    now = datetime.now(timezone.utc)
    session_id = str(uuid.uuid4())
    refresh_token = secrets.token_urlsafe(48)
    # A private random browser binding survives mobile IP/proxy changes. Both
    # the signed access token and this HttpOnly cookie are required thereafter.
    device_id = _user_device_id(request) or secrets.token_hex(32)
    device_fp = _hash_secret(f"reader-device-v1|{device_id}")

    await db.user_sessions.insert_one({
        "id": session_id,
        "user_id": user["id"],
        "email": user["email"],
        "device_fingerprint": device_fp,
        "device_binding_version": 1,
        "refresh_token_hash": _hash_secret(refresh_token),
        "status": "active",
        "created_at": now,
        "last_seen_at": now,
        "idle_expires_at": now + timedelta(minutes=USER_REFRESH_IDLE_MINUTES),
        "absolute_expires_at": now + timedelta(hours=USER_REFRESH_TOTAL_HOURS),
        "ip_hash": _hash_secret(_client_ip(request)),
        "user_agent": request.headers.get("user-agent", "")[:240],
    })

    active = await db.user_sessions.find(
        {"user_id": user["id"], "status": "active"},
        {"_id": 0, "id": 1, "created_at": 1},
    ).sort("created_at", -1).to_list(50)
    keep = {row["id"] for row in active[:TRUSTED_DEVICE_MAX_ACTIVE_SESSIONS]}
    revoked = [row["id"] for row in active if row["id"] not in keep]
    if revoked:
        await db.user_sessions.update_many(
            {"id": {"$in": revoked}},
            {"$set": {"status": "revoked", "revoked_at": now, "revoked_reason": "new_login"}},
        )

    await db.users.update_one(
        {"id": user["id"]},
        {"$set": {"active_user_session_id": session_id, "last_login_at": now}},
    )
    await _invalidate_user_cache(user["id"], session_ids=revoked)
    await _cache_user_session({
        "id": session_id,
        "user_id": user["id"],
        "email": user["email"],
        "device_fingerprint": device_fp,
        "device_binding_version": 1,
        "status": "active",
        "created_at": now,
        "last_seen_at": now,
        "idle_expires_at": now + timedelta(minutes=USER_REFRESH_IDLE_MINUTES),
        "absolute_expires_at": now + timedelta(hours=USER_REFRESH_TOTAL_HOURS),
    })
    _set_user_refresh_cookie(response, refresh_token)
    _set_user_device_cookie(response, device_id)
    return create_user_token(user["id"], user["email"], session_id, device_fp)


async def _refresh_user_session(refresh_token: str, request: Request, response: Response) -> Optional[dict]:
    now = datetime.now(timezone.utc)
    token_hash = _hash_secret(refresh_token)
    session = await db.user_sessions.find_one({"refresh_token_hash": token_hash, "status": "active"}, {"_id": 0})
    if not session:
        return None
    idle_expires = _as_utc_dt(session.get("idle_expires_at"))
    absolute_expires = _as_utc_dt(session.get("absolute_expires_at"))
    if not idle_expires or not absolute_expires or idle_expires <= now or absolute_expires <= now:
        await db.user_sessions.update_one(
            {"id": session["id"]},
            {"$set": {"status": "expired", "expired_at": now}},
        )
        await _invalidate_user_cache(session.get("user_id", ""), session_ids=[session["id"]])
        _clear_user_refresh_cookie(response)
        return None

    user = await _cached_user_doc(session["user_id"])
    if user and user.get("role") != "user":
        user = None
    if not user or user.get("status") == "blocked":
        return None
    if TRUSTED_DEVICE_MAX_ACTIVE_SESSIONS <= 1 and user.get("active_user_session_id") != session["id"]:
        await db.user_sessions.update_one(
            {"id": session["id"]},
            {"$set": {"status": "revoked", "revoked_at": now, "revoked_reason": "new_login"}},
        )
        await _invalidate_user_cache(user["id"], session_ids=[session["id"]])
        _clear_user_refresh_cookie(response)
        return None

    device_fp = _device_fingerprint(request)
    legacy_binding = session.get("device_binding_version") != 1
    # The refresh-cookie hash already authenticated this exact retained
    # session. Legacy migration additionally preserves its original UA; it
    # never extends an expired/revoked session or accepts an access token alone.
    binding_matches = (
        request.headers.get("user-agent", "")[:240] == session.get("user_agent", "")
        if legacy_binding else session.get("device_fingerprint") == device_fp
    )
    if not binding_matches:
        await db.user_sessions.update_one(
            {"id": session["id"]},
            {"$set": {"status": "revoked", "revoked_at": now, "revoked_reason": "device_fingerprint_changed"}},
        )
        await _invalidate_user_cache(user["id"], session_ids=[session["id"]])
        _clear_user_refresh_cookie(response)
        return None

    if legacy_binding:
        device_id = _user_device_id(request) or secrets.token_hex(32)
        device_fp = _hash_secret(f"reader-device-v1|{device_id}")
        migration = await db.user_sessions.update_one(
            {"id": session["id"], "status": "active", "refresh_token_hash": token_hash, "device_binding_version": {"$ne": 1}},
            {"$set": {"device_fingerprint": device_fp, "device_binding_version": 1, "device_binding_migrated_at": now}},
        )
        if migration.modified_count != 1:
            raise HTTPException(status_code=503, detail="Session verification is already in progress; please retry.")
        session["device_fingerprint"] = device_fp
        session["device_binding_version"] = 1
        _set_user_device_cookie(response, device_id)

    idle_expires_at = now + timedelta(minutes=USER_REFRESH_IDLE_MINUTES)
    await db.user_sessions.update_one(
        {"id": session["id"]},
        {"$set": {"last_seen_at": now, "idle_expires_at": idle_expires_at}},
    )
    session["last_seen_at"] = now
    session["idle_expires_at"] = idle_expires_at
    await _cache_user_session(session)
    token = create_user_token(user["id"], user["email"], session["id"], device_fp)
    return {"token": token, "user": UserOut(**_user_public(user))}

bearer = HTTPBearer(auto_error=False)

async def require_admin(
    creds: Optional[HTTPAuthorizationCredentials] = Depends(bearer),
    ear_session: Optional[str] = Cookie(default=None, alias=SESSION_COOKIE),
) -> dict:
    # Accept either an Authorization Bearer header OR the httpOnly session cookie.
    # Cookies are preferred for browsers; Bearer is kept for server-side tests / curl.
    token: Optional[str] = None
    if creds and creds.scheme.lower() == "bearer":
        token = creds.credentials
    elif ear_session:
        token = ear_session
    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated")
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALG])
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
    if payload.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    admin = await _active_admin_from_payload(payload)
    if not admin:
        raise HTTPException(status_code=403, detail="Admin access required")
    return {**payload, "id": admin.get("id"), "email": admin.get("email"), "role": "admin"}


async def require_user(
    request: Request,
    creds: Optional[HTTPAuthorizationCredentials] = Depends(bearer),
) -> dict:
    """Authenticate a reader user via Bearer token; reject admin tokens."""
    if not creds or creds.scheme.lower() != "bearer":
        raise HTTPException(status_code=401, detail="Not authenticated")
    try:
        payload = jwt.decode(creds.credentials, JWT_SECRET, algorithms=[JWT_ALG])
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
    if payload.get("role") != "user":
        raise HTTPException(status_code=403, detail="User access required")
    session_id = payload.get("sid")
    token_fp = payload.get("fp")
    if not session_id or not token_fp:
        raise HTTPException(status_code=401, detail="Session expired, please login again.")
    if token_fp != _device_fingerprint(request):
        raise HTTPException(status_code=401, detail="Session security check failed. Please login again.")
    user = await _cached_user_doc(payload["sub"])
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    if user.get("role") != "user":
        raise HTTPException(status_code=403, detail="User access required")
    if user.get("status") == "blocked":
        raise HTTPException(status_code=403, detail="Account is blocked")
    if TRUSTED_DEVICE_MAX_ACTIVE_SESSIONS <= 1 and user.get("active_user_session_id") != session_id:
        raise HTTPException(status_code=401, detail="You've been logged out: new login detected.")
    session = await _cached_user_session(session_id, user["id"])
    if not session or session.get("status") != "active":
        raise HTTPException(status_code=401, detail="You've been logged out: new login detected.")
    now = datetime.now(timezone.utc)
    idle_expires = _as_utc_dt(session.get("idle_expires_at"))
    absolute_expires = _as_utc_dt(session.get("absolute_expires_at"))
    if not idle_expires or not absolute_expires or idle_expires <= now or absolute_expires <= now:
        await db.user_sessions.update_one(
            {"id": session_id},
            {"$set": {"status": "expired", "expired_at": now}},
        )
        await _invalidate_user_cache(user["id"], session_ids=[session_id])
        raise HTTPException(status_code=401, detail="Session expired, please login again.")
    last_seen_at = _as_utc_dt(session.get("last_seen_at"))
    should_touch_session = (
        SESSION_TOUCH_INTERVAL_SECONDS <= 0
        or not last_seen_at
        or (now - last_seen_at).total_seconds() >= SESSION_TOUCH_INTERVAL_SECONDS
    )
    if should_touch_session:
        idle_expires_at = now + timedelta(minutes=USER_REFRESH_IDLE_MINUTES)
        await db.user_sessions.update_one(
            {"id": session_id},
            {"$set": {"last_seen_at": now, "idle_expires_at": idle_expires_at}},
        )
        session["last_seen_at"] = now
        session["idle_expires_at"] = idle_expires_at
        await _cache_user_session(session)
    user["session_id"] = session_id
    user["device_fingerprint"] = token_fp
    if request.method == "POST" and request.url.path == "/api/reading-pass/leases/renew":
        await _native_replacement_renewal_authority(request, user["id"])
    return user


async def optional_principal(
    request: Request,
    creds: Optional[HTTPAuthorizationCredentials] = Depends(bearer),
) -> Optional[dict]:
    """Return the caller as a dict tagged with role, or None for guests.

    Never raises. Used by endpoints that return different shapes for
    guests / readers / admins (e.g. content-gated chapter fetch).
    """
    if not creds or creds.scheme.lower() != "bearer":
        return None
    try:
        payload = jwt.decode(creds.credentials, JWT_SECRET, algorithms=[JWT_ALG])
    except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
        return None
    role = payload.get("role")
    if role == "admin":
        admin = await _active_admin_from_payload(payload)
        if not admin:
            return None
        return {**admin, "role": "admin", "id": admin.get("id"), "email": admin.get("email")}
    if role == "user":
        u = await _cached_user_doc(payload.get("sub"))
        if not u or u.get("role") != "user":
            return None
        session_id = payload.get("sid")
        if not session_id or payload.get("fp") != _device_fingerprint(request):
            return None
        if TRUSTED_DEVICE_MAX_ACTIVE_SESSIONS <= 1 and u.get("active_user_session_id") != session_id:
            return None
        session = await _cached_user_session(session_id, u["id"])
        if not session or session.get("status") != "active":
            return None
        now = datetime.now(timezone.utc)
        idle_expires = _as_utc_dt(session.get("idle_expires_at"))
        absolute_expires = _as_utc_dt(session.get("absolute_expires_at"))
        if not idle_expires or not absolute_expires or idle_expires <= now or absolute_expires <= now:
            return None
        return {**u, "session_id": session_id}
    return None


def _set_session_cookie(response: Response, token: str) -> None:
    response.set_cookie(
        key=SESSION_COOKIE,
        value=token,
        max_age=SESSION_TTL_SECONDS,
        httponly=True,
        secure=COOKIE_SECURE,
        samesite=COOKIE_SAMESITE,
        path="/",
    )


def _clear_session_cookie(response: Response) -> None:
    response.delete_cookie(key=SESSION_COOKIE, path="/")


# ---------- Utils ----------
# Catalog normalization is imported above; these names remain server-compatible.

def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def topup_intent_expires_at(created_at: Optional[str] = None) -> str:
    created = _as_utc_dt(created_at) or datetime.now(timezone.utc)
    return (created + timedelta(seconds=TOPUP_INTENT_TTL_SECONDS)).isoformat()


def _topup_intent_is_expired(intent: dict) -> bool:
    if intent.get("status") == "credited":
        return False
    expires = _as_utc_dt(intent.get("expires_at"))
    if not expires:
        created = _as_utc_dt(intent.get("created_at"))
        if not created:
            return True
        expires = created + timedelta(seconds=TOPUP_INTENT_TTL_SECONDS)
    return expires <= datetime.now(timezone.utc)


BOOK_METADATA_PROJECTION = {
    "_id": 0,
    "chapters.content": 0,
    "rights_metadata": 0,
}
READER_ACCESS_PROJECTION = {
    "_id": 0,
    "slug": 1,
    "title": 1,
    "is_published": 1,
    "publication_status": 1,
    "approved_to_publish": 1,
    "rights_metadata": 1,
    "source_url": 1,
    "source_name": 1,
    "source_license": 1,
    "source_hash": 1,
    "content_hash": 1,
    "provenance_hash": 1,
    "qa_status": 1,
    "chapters.id": 1,
    "chapters.title": 1,
    "chapters.order": 1,
    "chapters.is_preview": 1,
}
CHAPTER_CONTENT_PROJECTION = {
    "_id": 0,
    "chapters.$": 1,
}
BOOK_LIST_PROJECTION = {
    "_id": 0,
    "rights_metadata": 0,
    "chapters": 0,
}
BOOK_SUMMARY_PROJECTION = {
    "_id": 0,
    "id": 1,
    "slug": 1,
    "title": 1,
    "subtitle": 1,
    "author": 1,
    "category_slug": 1,
    "short_description": 1,
    "cover_url": 1,
    "cover_image_url": 1,
    "front_cover_url": 1,
    "cover_candidates": 1,
    "cover_valid": 1,
    "cover_audit_status": 1,
    "canonical_cover_match": 1,
    "is_placeholder": 1,
    "is_typographic_only": 1,
    "thumbnail_url": 1,
    "blur_placeholder": 1,
    "dominant_color": 1,
    "estimated_reading_time": 1,
    "is_published": 1,
    "created_at": 1,
    "updated_at": 1,
    "publication_status": 1,
    "approved_to_publish": 1,
    "rights_metadata": 1,
    "source_url": 1,
    "source_name": 1,
    "source_license": 1,
    "source_hash": 1,
    "content_hash": 1,
    "provenance_hash": 1,
    "qa_status": 1,
    "chapters.id": 1,
    "chapters.is_preview": 1,
    "language": 1,
    "language_code": 1,
    "editorial_shelf_ids": 1,
    "home_shelf_ids": 1,
    "home_feature_eligible": 1,
    "home_shelf_rank": 1,
    "admin_pinned": 1,
    "do_not_feature": 1,
    "popularity_score": 1,
    "sprint_id": 1,
    "release_cycle": 1,
    "published_at": 1,
}
HOME_CURATION_DB_FIELDS = (
    "editorial_shelf_ids",
    "home_shelf_ids",
    "home_feature_eligible",
    "home_shelf_rank",
    "admin_pinned",
    "do_not_feature",
    "popularity_score",
    "freshness_score",
    "release_cycle",
    "sprint_id",
    "published_at",
)
# File-backed controlled publications own every customer-facing catalog and
# release-truth field. MongoDB may influence only these explicit curation
# controls; a same-slug row must never shadow canonical covers, reader state,
# or audiobook gates.
CONTROLLED_PUBLICATION_DB_EDITORIAL_FIELDS = HOME_CURATION_DB_FIELDS
CONTROLLED_PUBLICATION_DB_CONVEYOR_AUDIO_FIELDS = (
    "audio_enabled",
    "audiobook_enabled",
    "generate_audiobook",
    "audiobook_provider",
    "audiobook_voice",
    "audio_asset_slug",
    "audiobook_assets",
    "audiobook",
    "audiobook_manuscript_sha256",
    "audiobook_release_conveyor",
    "audiobook_assets_updated_at",
    "audio_status",
    "audiobook_release_gate",
    "audio_qa_status",
)
PUBLIC_CACHE_PATHS = {
    "/api/home",
    "/api/home/books",
    "/api/home/curated",
    "/api/home/hero",
    "/api/home/listening",
    "/api/categories",
    "/api/books",
    "/api/blog",
    "/api/featured",
    "/api/settings/social",
    "/api/settings/brand",
    "/api/settings/public",
    "/api/payments/packs",
    "/api/payments/config",
    "/api/payments/offers",
    "/api/reading/packs",
}
PUBLIC_CACHE_PREFIXES = (
    "/api/books/",
    "/api/blog/",
)


async def initialize_replica_state_backends() -> None:
    global _redis_client, _redis_available
    _redis_available = False
    if (REDIS_PUBLIC_METADATA_ENABLED and not (REDIS_CACHE_ENABLED or MULTI_REPLICA_ENABLED)
            and ENABLE_STARTUP_DB_MAINTENANCE):
        # Maintenance mixes metadata and financial migrations. It must not run
        # behind admitted shared readers or acquire a cache dependency itself.
        raise RuntimeError("Public metadata Redis admission requires startup database maintenance OFF")
    if not REDIS_CACHE_ENABLED and not MULTI_REPLICA_ENABLED and not REDIS_PUBLIC_METADATA_ENABLED:
        logger.info("Redis cache/state disabled; using per-process local cache and rate-limit state.")
        return
    if not REDIS_URL:
        message = "REDIS_URL is required for shared Redis cache/state."
        if REDIS_CACHE_ENABLED or MULTI_REPLICA_ENABLED:
            raise RuntimeError(message)
        logger.warning("%s Continuing without Redis.", message)
        return
    try:
        import redis.asyncio as redis  # type: ignore
    except Exception as exc:
        message = "Redis cache/state requires the redis Python package."
        if REDIS_CACHE_ENABLED or MULTI_REPLICA_ENABLED:
            raise RuntimeError(message) from exc
        logger.warning("%s Continuing without Redis.", message)
        return
    _redis_client = redis.from_url(
        REDIS_URL,
        socket_connect_timeout=(max(.05, min(.25, REDIS_SOCKET_CONNECT_TIMEOUT_SECONDS))
                                if REDIS_PUBLIC_METADATA_ENABLED and not (REDIS_CACHE_ENABLED or MULTI_REPLICA_ENABLED)
                                else REDIS_SOCKET_CONNECT_TIMEOUT_SECONDS),
        socket_timeout=(max(.05, min(.25, REDIS_SOCKET_TIMEOUT_SECONDS))
                        if REDIS_PUBLIC_METADATA_ENABLED and not (REDIS_CACHE_ENABLED or MULTI_REPLICA_ENABLED)
                        else REDIS_SOCKET_TIMEOUT_SECONDS),
        retry_on_timeout=not (REDIS_PUBLIC_METADATA_ENABLED and not (REDIS_CACHE_ENABLED or MULTI_REPLICA_ENABLED)),
        max_connections=16,  # finite per-process pool; not a fleet/cost budget
    )
    try:
        if MULTI_REPLICA_ENABLED:
            # URL query options override redis-py constructor keywords. Inspect
            # the actual pool before any connection; never enlarge a lower cap.
            actual_pool_limit = getattr(getattr(_redis_client, "connection_pool", None), "max_connections", None)
            if type(actual_pool_limit) is not int or not 1 <= actual_pool_limit <= 16:
                raise RuntimeError("Bounded shared Redis requires an effective pool limit of 1..16")
        await _redis_client.ping()
    except Exception as exc:
        close = getattr(_redis_client, "aclose", None)
        if callable(close):
            try:
                await asyncio.wait_for(close(), .25)
            except Exception:
                logger.warning("Optional Redis startup connection cleanup incomplete")
        _redis_client = None
        _redis_available = False
        message = f"Redis cache/state ping failed: {exc}"
        if REDIS_CACHE_ENABLED or MULTI_REPLICA_ENABLED:
            raise RuntimeError(message) from exc
        logger.warning("%s Continuing without Redis.", message)
        return
    # Never expose shared state, or initialize its keys, before actual safe
    # read-only policy admission. Public-only metadata remains independent.
    if REDIS_CACHE_ENABLED or MULTI_REPLICA_ENABLED:
        try:
            await _configure_redis_cache_policy()
            if MULTI_REPLICA_ENABLED:
                await _configure_bounded_shared_state()
            if PUBLIC_CACHE_ENABLED and REDIS_CACHE_ENABLED:
                await _redis_client.set(_redis_key("public-cache-v2", "generation"), uuid.uuid4().hex, nx=True)
        except (Exception, asyncio.CancelledError):
            _redis_available = False
            try:
                await asyncio.wait_for(_redis_client.aclose(), .25)
            except (Exception, asyncio.CancelledError):
                logger.warning("Rejected Redis startup connection cleanup incomplete")
            _redis_client = None
            raise
    _redis_available = True
    if (PUBLIC_CACHE_ENABLED and REDIS_PUBLIC_METADATA_ENABLED
            and not (REDIS_CACHE_ENABLED or MULTI_REPLICA_ENABLED)):
        try:
            if not await metadata_cache.Control(db).startup():
                _redis_available = False
                logger.warning("Public metadata cache remains bypassed: durable fence/admission unavailable")
        except Exception:
            _redis_available = False
            logger.warning("Public metadata cache startup unavailable; authoritative routes remain available")
    logger.info("Redis-backed cache/state enabled." if _redis_available else "Public metadata cache bypassed; authoritative routes remain available.")


async def close_replica_state_backends() -> None:
    global _redis_available
    if _redis_client is not None:
        await _redis_client.aclose()
    _redis_available = False


def _redis_key(*parts: str) -> str:
    cleaned = [re.sub(r"[^a-zA-Z0-9_.:-]", "_", str(part)) for part in parts if str(part)]
    return ":".join([REDIS_KEY_PREFIX, *cleaned])


def _redis_state_enabled() -> bool:
    return bool(_redis_available and _redis_client is not None and (REDIS_CACHE_ENABLED or MULTI_REPLICA_ENABLED))


def _redis_cache_enabled() -> bool:
    # Optional cache population must not follow essential shared-state activation.
    return bool(_redis_available and _redis_client is not None and REDIS_CACHE_ENABLED)


def _bounded_redis_policy():
    try:
        from backend.bounded_redis_limiter import Policy
    except ModuleNotFoundError:
        from bounded_redis_limiter import Policy
    return Policy(REDIS_LIMITER_SLOTS, RATE_LIMIT_WINDOW_SECONDS, {
        "public": RATE_LIMIT_PUBLIC_PER_MINUTE, "reading-pass": RATE_LIMIT_READING_PASS_PER_MINUTE,
        "reader": RATE_LIMIT_READER_PER_MINUTE, "auth": RATE_LIMIT_AUTH_PER_MINUTE,
        "webhook": RATE_LIMIT_WEBHOOK_PER_MINUTE, "payments": RATE_LIMIT_PAYMENT_PER_MINUTE,
        "analytics": RATE_LIMIT_ANALYTICS_PER_MINUTE, "upload": RATE_LIMIT_UPLOAD_PER_MINUTE,
        "api": RATE_LIMIT_DEFAULT_PER_MINUTE,
    }, REDIS_LIMITER_GENERATION)


async def _configure_bounded_shared_state():
    # First protected activation has only the essential limiter writer. Optional
    # caches, unbounded RUM vocabulary and maintenance require separate budgets.
    if PUBLIC_CACHE_ENABLED or REDIS_CACHE_ENABLED or REDIS_PUBLIC_METADATA_ENABLED or READER_RUM_ENABLED or ENABLE_STARTUP_DB_MAINTENANCE:
        raise RuntimeError("Bounded shared Redis requires local/shared cache/RUM/maintenance OFF")
    try:
        from backend.bounded_redis_limiter import verify_policy
    except ModuleNotFoundError:
        from bounded_redis_limiter import verify_policy
    await verify_policy(_redis_client, REDIS_KEY_PREFIX, _bounded_redis_policy())


def _redis_text(value: Any) -> str:
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    return "" if value is None else str(value)


async def _configure_redis_cache_policy() -> None:
    """Read-only protected-state admission; application startup never CONFIG SETs."""
    global _redis_config_status
    _redis_config_status = {
        "attempted": False, "applied": {}, "errors": {},
        "scope": "READ_ONLY_PROTECTED_STATE_POLICY", "protected_policy_verified": False,
    }
    if REDIS_CONFIGURE_ON_STARTUP:
        _redis_config_status["errors"]["policy"] = "STARTUP_CONFIGURATION_WRITES_FORBIDDEN"
        raise RuntimeError("Protected Redis requires REDIS_CONFIGURE_ON_STARTUP=false")
    if _redis_client is None:
        _redis_config_status["errors"]["policy"] = "POLICY_CLIENT_UNAVAILABLE"
        raise RuntimeError("Protected Redis policy client unavailable")
    timeout = max(.05, min(2.0, REDIS_SOCKET_TIMEOUT_SECONDS))
    try:
        config = await asyncio.wait_for(
            _redis_client.config_get("maxmemory", "maxmemory-policy"), timeout,
        )
        memory = await asyncio.wait_for(_redis_client.info("memory"), timeout)
        if not isinstance(config, dict) or not isinstance(memory, dict):
            raise ValueError("Unknown policy response shape")
        def text(value):
            if isinstance(value, bytes):
                return value.decode("ascii", errors="strict")
            if isinstance(value, str):
                return value
            raise ValueError("Unknown policy value type")
        policy = {text(key): text(value) for key, value in config.items()}
        used = memory.get("used_memory", memory.get(b"used_memory"))
        if type(used) is not int or used < 0:
            raise ValueError("Unknown memory observation")
        maximum = policy.get("maxmemory", "")
        if not maximum.isascii() or not maximum.isdecimal():
            raise ValueError("Unknown memory limit")
        maximum = int(maximum)
    except Exception:
        _redis_config_status["errors"]["policy"] = "READ_ONLY_POLICY_UNAVAILABLE"
        raise RuntimeError("Protected Redis policy could not be verified") from None
    if policy.get("maxmemory-policy") != "noeviction" or maximum <= 0 or used >= maximum:
        _redis_config_status["errors"]["policy"] = "UNSAFE_EVICTION_OR_MEMORY_POLICY"
        raise RuntimeError("Protected Redis requires noeviction and bounded available memory")
    _redis_config_status["observed"] = {
        "maxmemory-policy": "noeviction", "maxmemory": maximum, "used_memory": used,
    }
    _redis_config_status["protected_policy_verified"] = True


def _ttl_with_jitter(ttl_seconds: int) -> int:
    ttl = int(ttl_seconds or 0)
    if ttl <= 0:
        return ttl
    jitter = min(max(0, REDIS_CACHE_TTL_JITTER_SECONDS), max(0, ttl // 5))
    if jitter <= 0:
        return ttl
    return ttl + secrets.randbelow(jitter + 1)


REDIS_CACHE_ALLOWED_PAYLOADS = (
    "metadata",
    "reader_manifests",
    "chapter_text",
    "short_lived_user_state",
    "session_state",
    "payment_state",
    "rate_limit_state",
    "reader_rum_aggregates",
)
REDIS_CACHE_EXCLUDED_PAYLOADS = (
    "book_cover_image_binaries",
    "audiobook_binaries",
    "video_binaries",
    "file_upload_streams",
    "response_objects",
    "inline_media_data_uris",
)
MEDIA_DATA_URI_RE = re.compile(
    r"data:(?:image|audio|video|application/octet-stream|application/pdf)/",
    re.IGNORECASE,
)


def _redis_cache_payload_is_media(value: Any, *, _seen: int = 0) -> bool:
    if _seen > 800:
        return False
    if isinstance(value, (bytes, bytearray, memoryview, io.IOBase, Response, UploadFile)):
        return True
    if isinstance(value, str):
        return bool(MEDIA_DATA_URI_RE.search(value))
    if isinstance(value, dict):
        for key, nested in value.items():
            key_text = str(key).lower()
            if isinstance(nested, (bytes, bytearray, memoryview, io.IOBase)):
                return True
            if (
                isinstance(nested, str)
                and key_text in {"body", "blob", "bytes", "binary", "file", "stream", "content"}
                and MEDIA_DATA_URI_RE.search(nested)
            ):
                return True
            if _redis_cache_payload_is_media(nested, _seen=_seen + 1):
                return True
        return False
    if isinstance(value, (list, tuple, set)):
        return any(_redis_cache_payload_is_media(item, _seen=_seen + 1) for item in value)
    return False


def _cache_payload_encode(value: Any) -> bytes:
    blob = pickle.dumps(value, protocol=pickle.HIGHEST_PROTOCOL)
    if len(blob) >= REDIS_CACHE_COMPRESS_MIN_BYTES:
        return b"z:" + zlib.compress(blob, level=6)
    return b"p:" + blob


def _cache_payload_encode_for_redis(namespace: str, value: Any) -> Optional[bytes]:
    if _redis_cache_payload_is_media(value):
        _cache_stats[f"{namespace}_media_skip"] += 1
        logger.info("Redis cache skipped media/binary payload for namespace=%s", namespace)
        return None
    return _cache_payload_encode(value)


def _cache_payload_decode(blob: bytes) -> Any:
    if blob.startswith(b"z:"):
        return pickle.loads(zlib.decompress(blob[2:]))
    if blob.startswith(b"p:"):
        return pickle.loads(blob[2:])
    # Backward-compatible reader for entries written before payload markers.
    return pickle.loads(blob)


def _cache_digest_key(namespace: str, key: str) -> str:
    digest = hashlib.sha256(key.encode("utf-8")).hexdigest()
    return _redis_key("cache", namespace, digest)


async def _redis_cache_get(namespace: str, key: str) -> Any:
    if not _redis_cache_enabled():
        _cache_stats[f"{namespace}_miss"] += 1
        return None
    redis_key = _cache_digest_key(namespace, key)
    try:
        blob = await _redis_client.get(redis_key)
    except Exception:
        logger.warning("Redis cache get failed for namespace=%s", namespace, exc_info=True)
        _cache_stats[f"{namespace}_error"] += 1
        return None
    if not blob:
        _cache_stats[f"{namespace}_miss"] += 1
        return None
    try:
        value = _cache_payload_decode(blob)
    except Exception:
        logger.warning("Failed to decode Redis cache entry namespace=%s key=%s", namespace, key)
        _cache_stats[f"{namespace}_error"] += 1
        return None
    _cache_stats[f"{namespace}_hit"] += 1
    return value


async def _redis_cache_set(namespace: str, key: str, value: Any, ttl_seconds: int) -> None:
    if ttl_seconds <= 0 or not _redis_cache_enabled():
        return
    redis_key = _cache_digest_key(namespace, key)
    try:
        payload = _cache_payload_encode_for_redis(namespace, value)
        if payload is None:
            return
        await _redis_client.setex(redis_key, _ttl_with_jitter(ttl_seconds), payload)
    except Exception:
        logger.warning("Redis cache set failed for namespace=%s", namespace, exc_info=True)
        _cache_stats[f"{namespace}_error"] += 1


async def _redis_cache_delete(namespace: str, key: str) -> None:
    if not _redis_cache_enabled():
        return
    try:
        await _redis_client.delete(_cache_digest_key(namespace, key))
    except Exception:
        logger.warning("Redis cache delete failed for namespace=%s", namespace, exc_info=True)
        _cache_stats[f"{namespace}_error"] += 1


async def _redis_cache_delete_keys(*keys: str) -> None:
    if not keys or not _redis_cache_enabled():
        return
    try:
        await _redis_client.delete(*keys)
    except Exception:
        logger.warning("Redis cache key delete failed", exc_info=True)
        _cache_stats["redis_delete_error"] += 1


def _public_cache_key(scope: str, **params) -> str:
    payload = {
        "truth_gate": CONTROLLED_PUBLICATION_TRUTH_GATE_VERSION,
        "catalog_truth": PUBLIC_CATALOG_TRUTH_CACHE_VERSION,
        **params,
    }
    return f"{scope}:{_json.dumps(payload, sort_keys=True, ensure_ascii=True, default=str)}"


def _controlled_public_book_query(extra: Optional[dict] = None) -> dict:
    return live_approved_mongo_query(extra)


def _is_controlled_public_slug(slug: str) -> bool:
    return (
        PUBLIC_READER_EXPOSURE_ENABLED
        and str(slug or "").strip().lower() in CONTROLLED_LIVE_BOOK_SLUGS
    )


def _is_release_proxy_protected_path(path: str) -> bool:
    """Restrict signed proxy assertions to public catalogue/Reader content."""
    if not isinstance(path, str):
        return False
    return (
        path == "/api/books"
        or path.startswith("/api/books/")
        or path.startswith("/api/home")
        or path.startswith("/api/reader/")
        or path.startswith("/api/reading-pass/books/")
    )


RELEASE_PROXY_FREE_SESSION_PATHS = frozenset({
    "/api/reading-pass/sessions/start",
    "/api/reading-pass/sessions/transfer",
    "/api/reading-pass/leases/renew",
})


def _free_india_reader_verdict(request: Request, slug: str) -> bool:
    """Only an authenticated India proxy assertion plus accepted text delivery grants free time."""
    if _title_text_access_mode(slug) != "PILOT_FULL_FREE":
        return False
    if not _is_controlled_public_slug(slug) or slug not in FREE_INDIA_READER_SLUGS:
        return False
    proxy_verdict = _release_proxy_access_verdict(request)
    if not proxy_verdict.allowed or proxy_verdict.country != "IN":
        return False
    record, components = _release_rights_artifact(slug)
    try:
        accepted, revoked = load_production_registry()
    except (OSError, ValueError, TypeError, _json.JSONDecodeError):
        return False
    # A free, non-commercial lease is a delivery control; it does not assert
    # a paid Reading Pass grant that the accepted decision did not contain.
    verdict = evaluate_runtime_path(
        "free_reader_entitlement", record=record, edition_id=slug,
        operator_id=RELEASE_RIGHTS_OPERATOR_ID, country="IN", country_trusted=True,
        required_components=components, accepted_records=accepted,
        revoked_decision_ids=revoked, now=datetime.now(timezone.utc),
    )
    return verdict.passed is True


def _commercial_india_reader_verdict(request: Request, slug: str) -> bool:
    """Paid text requires the separate accepted Pass use, never just Reader rights."""
    if (
        _title_text_access_mode(slug) != "COMMERCIAL_ENTITLEMENT"
        or not _public_paid_commerce_available()
    ):
        return False
    # Commercial candidates intentionally do not belong to the temporary free
    # pilot slug set. Publication allowlisting plus the per-title commercial
    # mode and hash-bound Reading Pass decision are their authority.
    if not _is_controlled_public_slug(slug):
        return False
    proxy_verdict = _release_proxy_access_verdict(request)
    if not proxy_verdict.allowed or proxy_verdict.country != "IN":
        return False
    record, components = _release_rights_artifact(slug)
    try:
        accepted, revoked = load_production_registry()
    except (OSError, ValueError, TypeError, _json.JSONDecodeError):
        return False
    for action in ("reading_pass_session_start", "reading_pass_page", "reading_pass_lease_renewal"):
        verdict = evaluate_runtime_path(
            action, record=record, edition_id=slug,
            operator_id=RELEASE_RIGHTS_OPERATOR_ID, country="IN", country_trusted=True,
            required_components=components, accepted_records=accepted,
            revoked_decision_ids=revoked, now=datetime.now(timezone.utc),
        )
        if verdict.passed is not True:
            return False
    return True


def _release_proxy_access_verdict(request: Request):
    return verify_release_proxy_request(
        request.headers,
        method=request.method,
        path=request.url.path,
        secret=os.getenv("EARNALISM_RELEASE_PROXY_SECRET", ""),
    )


# Public Reader traffic may open only after the release proxy has authenticated
# the request and every requested title has a separately accepted, immutable
# decision. The proxy-observed country is signed and matched to the exact
# accepted rights scope; a client-supplied location cannot broaden it. The files
# below are metadata-only artifacts; chapter bodies are never read here.
RELEASE_RIGHTS_OPERATOR_ID = "reo-enterprise"
RELEASE_RIGHTS_COMPONENT_FILENAMES = (
    "public_book.json",
    "reader_manifest.json",
    "source_evidence.json",
    "approval_evidence.json",
    "checksum_manifest.json",
    "publication_manifest.json",
)


def _release_rights_action_targets(path: str) -> tuple[tuple[str, str], ...] | None:
    """Map every proxy-protected public path to an exact rights action."""
    if not isinstance(path, str):
        return None
    all_catalogue = tuple((slug, "catalog_cta") for slug in CONTROLLED_LIVE_BOOK_SLUGS)
    if path == "/api/books" or path.startswith("/api/home"):
        return all_catalogue
    parts = tuple(segment for segment in path.split("/") if segment)
    if len(parts) >= 3 and parts[:2] == ("api", "books"):
        slug = parts[2]
        return ((slug, "catalog_cta" if len(parts) == 3 else "reader_preview"),)
    if len(parts) >= 4 and parts[:3] == ("api", "reader", "book"):
        return ((parts[3], "reader_manifest"),)
    if len(parts) >= 4 and parts[:3] == ("api", "reader", "chapter"):
        return ((parts[3], "reader_chapter"),)
    if len(parts) >= 5 and parts[:3] == ("api", "reading-pass", "books"):
        action = "reader_manifest" if parts[4] == "manifest" else "reading_pass_page"
        return ((parts[3], action),)
    return None


def _release_rights_artifact(slug: str) -> tuple[dict[str, Any] | None, dict[str, str]]:
    """Load a decision and hash only its fixed metadata components."""
    normalized_slug = str(slug or "").strip().lower()
    if not normalized_slug:
        return None, {}
    # The backend mirror is the active runtime package. The root package keeps
    # historical evidence, so it must not shadow a newer accepted runtime
    # decision merely because it appears first in the repository search order.
    for package_dir in reversed(controlled_artifact_dir_candidates(normalized_slug)):
        decision_path = package_dir / "rights_decision.json"
        component_paths = {name.removesuffix(".json"): package_dir / name for name in RELEASE_RIGHTS_COMPONENT_FILENAMES}
        if not decision_path.exists() or any(not path.is_file() for path in component_paths.values()):
            continue
        try:
            components = {name: file_sha256(path) for name, path in component_paths.items()}
        except OSError:
            continue
        decision = read_json_file(decision_path)
        return (decision or None), components
    return None, {}


def _release_rights_verdict(request: Request, *, country: str = "") -> DecisionGateVerdict:
    """Evaluate every public release target without exposing decision details."""
    targets = _release_rights_action_targets(request.url.path)
    if not targets:
        return DecisionGateVerdict(False, ("PUBLIC_RELEASE_PATH_UNMAPPED",))
    if not re.fullmatch(r"[A-Z]{2}", country):
        return DecisionGateVerdict(False, ("RELEASE_COUNTRY_UNTRUSTED",))
    try:
        accepted_records, revoked_decision_ids = load_production_registry()
    except (OSError, ValueError, TypeError, _json.JSONDecodeError):
        return DecisionGateVerdict(False, ("RIGHTS_REGISTRY_UNAVAILABLE",))
    reasons: list[str] = []
    for slug, action in targets:
        record, components = _release_rights_artifact(slug)
        verdict = evaluate_runtime_path(
            action,
            record=record,
            edition_id=slug,
            operator_id=RELEASE_RIGHTS_OPERATOR_ID,
            country=country,
            country_trusted=bool(country),
            required_components=components,
            accepted_records=accepted_records,
            revoked_decision_ids=revoked_decision_ids,
            now=datetime.now(timezone.utc),
        )
        if should_deny_runtime_action(verdict, strict_enforcement_enabled=True):
            reasons.extend(verdict.reasons or ("RELEASE_RIGHTS_DENIED",))
    return DecisionGateVerdict(not reasons, tuple(dict.fromkeys(reasons)))


# This is deliberately a fixed server-side scope, not a client-provided book
# selector. It makes PR409's runtime preflight observable without preparing,
# promoting, or otherwise changing a publication.
YUGALANGURIYA_PUBLICATION_INSPECTION_SLUG = "yugalanguriya"
YUGALANGURIYA_ARCHIVE_PACKAGE_DIR = (
    Path(__file__).resolve().parents[1]
    / "internal"
    / "archives"
    / "held_titles"
    / "yugalanguriya"
    / "controlled-publication-package"
)
YUGALANGURIYA_INSPECTION_MANIFEST_LIMIT = 20
YUGALANGURIYA_PROTECTED_PAGE_INDEX = PUBLIC_TEXT_PAGE_COUNT + 1
YUGALANGURIYA_INSPECTION_QUERY_MAX_TIME_MS = 250
YUGALANGURIYA_INSPECTION_DEADLINE_MS = 1500
YUGALANGURIYA_INSPECTION_VERSION_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{2,79}$")
READING_PASS_RELEASE_PREFLIGHT_POINTER_LIMIT = 64
READING_PASS_RELEASE_PREFLIGHT_INDEX_BATCH_SIZE = 32
READING_PASS_RELEASE_PREFLIGHT_QUERY_MAX_TIME_MS = 250
READING_PASS_RELEASE_PREFLIGHT_DEADLINE_MS = 1500


def _inspection_safe_scalar(value: Any) -> Optional[str | int]:
    """Return a bounded, display-safe metadata scalar without serializing docs."""
    if isinstance(value, datetime):
        return value.astimezone(timezone.utc).isoformat()
    if isinstance(value, str):
        return value[:160]
    if isinstance(value, int) and not isinstance(value, bool):
        return value
    return None


def _inspection_version_identifier(value: Any) -> Optional[str]:
    """Accept only complete, query-safe stored version identifiers.

    The inspector never truncates an identifier before using it as a query
    key. Invalid values are reported as malformed metadata and are not used
    for a follow-up count or page lookup.
    """
    if not isinstance(value, str) or not YUGALANGURIYA_INSPECTION_VERSION_PATTERN.fullmatch(value):
        return None
    return value


def _inspection_manifest_metadata(row: Any, slug: str) -> Optional[dict]:
    """Project a manifest document into bounded public inspector metadata."""
    if not isinstance(row, Mapping) or row.get("book_slug") != slug:
        return None
    segmentation_version = _inspection_version_identifier(row.get("segmentation_version"))
    manifest_version = _inspection_safe_scalar(row.get("version"))
    status = _inspection_safe_scalar(row.get("status"))
    total_pages = row.get("total_pages")
    valid_total_pages = isinstance(total_pages, int) and not isinstance(total_pages, bool) and total_pages >= 0
    metadata_status = "OBSERVED" if segmentation_version and isinstance(manifest_version, str) and isinstance(status, str) and valid_total_pages else "MALFORMED"
    return {
        "segmentation_version": segmentation_version,
        "manifest_version": manifest_version if isinstance(manifest_version, str) else None,
        "status": status if isinstance(status, str) else None,
        "total_pages": total_pages if valid_total_pages else None,
        "metadata_status": metadata_status,
    }


async def _inspection_read(deadline: float, component: str, operation) -> tuple[Any, Optional[str]]:
    """Run one bounded metadata read without leaking driver exception text."""
    loop = asyncio.get_running_loop()
    started_at = loop.time()
    remaining_seconds = deadline - loop.time()
    if remaining_seconds <= 0:
        # This component was never dispatched.  Keep that distinct from a
        # query which ran until the shared deadline, so callers cannot turn a
        # dependent, unattempted observation into a separate query timeout.
        return None, "NOT_ATTEMPTED_OVERALL_DEADLINE_EXCEEDED"
    max_time_ms = max(1, min(YUGALANGURIYA_INSPECTION_QUERY_MAX_TIME_MS, int(remaining_seconds * 1000)))
    # maxTimeMS bounds only MongoDB's *server execution*.  Connection-pool
    # acquisition, server selection, scheduling, and the driver's response
    # handling are not server execution, so cancelling the whole await at the
    # same 250 ms makes a healthy capped query look like a query timeout.
    # The one monotonic inspection deadline remains the client-side bound.
    task = asyncio.ensure_future(operation(max_time_ms))
    try:
        done, _pending = await asyncio.wait({task}, timeout=remaining_seconds)
        if task not in done:
            task.cancel()
            # Do not leave a cancelled Motor operation detached in the event
            # loop.  Motor/PyMongo cancellation is awaited before returning;
            # no retry is scheduled by this helper.
            with suppress(asyncio.CancelledError, Exception):
                await task
            code = "OVERALL_DEADLINE_EXCEEDED"
        else:
            return task.result(), None
    except asyncio.CancelledError:
        if not task.done():
            task.cancel()
            with suppress(asyncio.CancelledError, Exception):
                await task
        # A caller cancellation is control flow, not a read failure.
        raise
    except ExecutionTimeout:
        code = "SERVER_EXECUTION_TIMEOUT"
    except ServerSelectionTimeoutError:
        code = "SERVER_SELECTION_TIMEOUT"
    except WaitQueueTimeoutError:
        code = "CONNECTION_POOL_TIMEOUT"
    except NetworkTimeout:
        code = "NETWORK_TIMEOUT"
    except ConnectionFailure:
        code = "CONNECTION_FAILURE"
    except Exception:
        code = "READ_FAILED"
    elapsed_ms = max(0, int((loop.time() - started_at) * 1000))
    remaining_ms = max(0, int((deadline - loop.time()) * 1000))
    logger.warning(
        "Yugalanguriya publication inspection unavailable: component=%s code=%s elapsed_ms=%s remaining_ms=%s",
        component,
        code,
        elapsed_ms,
        remaining_ms,
    )
    return None, code


def _yugalanguriya_inspection_identity() -> dict:
    """Read only the held title's archival identity, never an active package."""
    public_book = read_json_file(YUGALANGURIYA_ARCHIVE_PACKAGE_DIR / "public_book.json")
    if public_book:
        return {
            "slug": YUGALANGURIYA_PUBLICATION_INSPECTION_SLUG,
            "canonical_title": _inspection_safe_scalar(public_book.get("title")) or "UNKNOWN",
            "edition_identity": _inspection_safe_scalar(public_book.get("edition_id") or public_book.get("id")) or "UNKNOWN",
            "package_metadata_status": "ARCHIVED",
        }
    return {
        "slug": YUGALANGURIYA_PUBLICATION_INSPECTION_SLUG,
        "canonical_title": "UNKNOWN",
        "edition_identity": "UNKNOWN",
        "package_metadata_status": "NOT_FOUND",
    }


async def _yugalanguriya_publication_inspection() -> dict:
    """Collect a bounded, non-transactional, metadata-only runtime observation.

    Independent read-only queries are deliberately used here. This is not an
    atomic database snapshot and cannot certify CDN, cache, or object storage.
    Each failed component becomes UNKNOWN, never a false empty-state success.
    """
    slug = YUGALANGURIYA_PUBLICATION_INSPECTION_SLUG
    deadline = asyncio.get_running_loop().time() + (YUGALANGURIYA_INSPECTION_DEADLINE_MS / 1000)
    errors: list[dict[str, str]] = []
    complete = True

    def record_error(component: str, code: str) -> None:
        if not any(error["component"] == component and error["code"] == code for error in errors):
            errors.append({"component": component, "code": code})

    def unavailable(component: str, code: Optional[str]) -> bool:
        nonlocal complete
        if not code:
            return False
        complete = False
        record_error(component, code)
        return True

    try:
        identity = _yugalanguriya_inspection_identity()
    except Exception:
        # Package metadata is local release evidence. Keep the log bounded too:
        # filenames and parsing errors can include unreviewed external input.
        logger.warning("Yugalanguriya publication inspection unavailable: component=package_identity code=READ_FAILED")
        unavailable("package_identity", "READ_FAILED")
        identity = {
            "slug": slug,
            "canonical_title": "UNKNOWN",
            "edition_identity": "UNKNOWN",
            "package_metadata_status": "UNKNOWN",
        }
    identity["availability_reason"] = (
        "CONTROLLED_LIVE_CATALOG" if _is_controlled_public_slug(slug)
        else "NOT_IN_CURRENT_CONTROLLED_LIVE_CATALOG"
    )

    async def read_pointer(max_time_ms: int):
        return await db.reader_segment_activation_state.find_one(
            {"book_slug": slug},
            {"_id": 0, "book_slug": 1, "active_segmentation_version": 1, "generation": 1},
            max_time_ms=max_time_ms,
        )

    pointer, pointer_error = await _inspection_read(deadline, "activation_pointer", read_pointer)
    if unavailable("activation_pointer", pointer_error):
        pointer_result = {"status": "UNKNOWN", "selected_version": None, "generation": None, "metadata_status": "UNKNOWN"}
    elif pointer is None:
        pointer_result = {"status": "ABSENT", "selected_version": None, "generation": None, "metadata_status": "OBSERVED"}
    else:
        selected_version = _inspection_version_identifier(pointer.get("active_segmentation_version"))
        generation = pointer.get("generation")
        pointer_result = {
            "status": "PRESENT",
            "selected_version": selected_version,
            "generation": generation if isinstance(generation, int) and not isinstance(generation, bool) and generation >= 0 else None,
            "metadata_status": "OBSERVED" if pointer.get("book_slug") == slug and selected_version and isinstance(generation, int) and not isinstance(generation, bool) and generation >= 0 else "MALFORMED",
        }

    async def read_retained_manifests(max_time_ms: int):
        return await db.reader_segment_manifests.find(
            {"book_slug": slug},
            {"_id": 0, "book_slug": 1, "segmentation_version": 1, "version": 1, "status": 1, "total_pages": 1},
            max_time_ms=max_time_ms,
        ).sort([("segmentation_version", 1)]).to_list(YUGALANGURIYA_INSPECTION_MANIFEST_LIMIT + 1)

    rows, manifests_error = await _inspection_read(deadline, "retained_manifests", read_retained_manifests)
    manifests: list[dict] = []
    manifests_truncated = False
    if unavailable("retained_manifests", manifests_error):
        rows = []
    else:
        manifests_truncated = len(rows) > YUGALANGURIYA_INSPECTION_MANIFEST_LIMIT
        if manifests_truncated:
            complete = False
            record_error("retained_manifests", "RESULT_TRUNCATED")
        for row in rows[:YUGALANGURIYA_INSPECTION_MANIFEST_LIMIT]:
            metadata = _inspection_manifest_metadata(row, slug)
            if metadata is None:
                complete = False
                record_error("retained_manifests", "WRONG_TITLE_OR_MALFORMED_RECORD")
                continue
            manifests.append(metadata)

    async def read_active_manifests(max_time_ms: int):
        return await db.reader_segment_manifests.find(
            {"book_slug": slug, "status": "active"},
            {"_id": 0, "book_slug": 1, "segmentation_version": 1, "version": 1, "status": 1, "total_pages": 1},
            max_time_ms=max_time_ms,
        ).sort([("segmentation_version", 1)]).to_list(2)

    active_rows, active_error = await _inspection_read(deadline, "active_manifest", read_active_manifests)
    active_manifests: list[dict] = []
    if not unavailable("active_manifest", active_error):
        for row in active_rows:
            metadata = _inspection_manifest_metadata(row, slug)
            if metadata is None or metadata["metadata_status"] != "OBSERVED" or metadata["status"] != "active":
                complete = False
                record_error("active_manifest", "WRONG_TITLE_OR_MALFORMED_RECORD")
            else:
                active_manifests.append(metadata)

    observable_manifests = {manifest["segmentation_version"]: manifest for manifest in manifests if manifest["metadata_status"] == "OBSERVED"}
    observable_manifests.update({manifest["segmentation_version"]: manifest for manifest in active_manifests})
    manifest_observations_by_version: dict[str, dict] = {}
    for version, manifest in observable_manifests.items():
        observation = dict(manifest)
        async def count_segments(max_time_ms: int, version: str = version):
            return await db.reader_content_segments.count_documents(
                {"book_slug": slug, "segmentation_version": version}, maxTimeMS=max_time_ms
            )

        segment_count, segment_error = await _inspection_read(deadline, "stored_segments", count_segments)
        if unavailable("stored_segments", segment_error):
            observation["stored_segment_count"] = None
            observation["segment_count_status"] = "UNKNOWN"
        elif isinstance(segment_count, int) and not isinstance(segment_count, bool) and segment_count >= 0:
            observation["stored_segment_count"] = segment_count
            observation["segment_count_status"] = "OBSERVED"
        else:
            unavailable("stored_segments", "MALFORMED_COUNT")
            observation["stored_segment_count"] = None
            observation["segment_count_status"] = "MALFORMED"

        async def read_protected_page(max_time_ms: int, version: str = version):
            return await db.reader_content_segments.find_one(
                {"book_slug": slug, "segmentation_version": version, "page_index": YUGALANGURIYA_PROTECTED_PAGE_INDEX},
                {"_id": 1}, max_time_ms=max_time_ms,
            )

        protected, protected_error = await _inspection_read(deadline, "retained_protected_page", read_protected_page)
        if unavailable("retained_protected_page", protected_error):
            observation["protected_page_status"] = "UNKNOWN"
            observation["protected_page_exists"] = None
        else:
            observation["protected_page_status"] = "OBSERVED"
            observation["protected_page_exists"] = bool(protected)
        manifest_observations_by_version[version] = observation

    manifest_observations = [
        manifest_observations_by_version.get(manifest["segmentation_version"], manifest)
        for manifest in manifests
    ]
    active_observations = [manifest_observations_by_version[manifest["segmentation_version"]] for manifest in active_manifests]
    if active_error:
        active_manifest_result = {"status": "UNKNOWN", "active_count": None, "selection_state": "UNKNOWN", "selected": None}
    elif not active_observations:
        active_manifest_result = {"status": "OBSERVED", "active_count": 0, "selection_state": "ABSENT", "selected": None}
    elif len(active_observations) == 1:
        active_manifest_result = {"status": "OBSERVED", "active_count": 1, "selection_state": "SINGLE_ACTIVE_MANIFEST", "selected": active_observations[0]}
    else:
        active_manifest_result = {"status": "OBSERVED", "active_count": len(active_observations), "selection_state": "MULTIPLE_ACTIVE_MANIFESTS", "selected": None}

    selected_version = pointer_result["selected_version"]
    returned_versions = {row["segmentation_version"] for row in manifest_observations if row.get("segmentation_version")}
    if pointer_result["status"] == "PRESENT" and pointer_result["metadata_status"] == "OBSERVED":
        pointer_in_manifest_results = (
            "PRESENT_IN_RETURNED_SET" if selected_version in returned_versions
            else "SELECTED_VERSION_OUTSIDE_RETURNED_BOUND" if manifests_truncated
            else "SELECTED_VERSION_NOT_IN_COMPLETE_RETURNED_SET"
        )
    elif pointer_result["status"] == "ABSENT":
        pointer_in_manifest_results = "NO_ACTIVATION_STATE"
    else:
        pointer_in_manifest_results = "UNKNOWN"

    active_selected = active_manifest_result.get("selected")
    if active_manifest_result["status"] != "OBSERVED":
        consistency_status = "UNKNOWN"
    elif active_manifest_result["selection_state"] == "MULTIPLE_ACTIVE_MANIFESTS":
        consistency_status = "NONATOMIC_MULTIPLE_ACTIVE_MANIFESTS"
    elif active_manifest_result["selection_state"] == "ABSENT":
        consistency_status = "NO_ACTIVE_MANIFEST_OBSERVED"
    elif pointer_result["status"] == "ABSENT":
        consistency_status = "ACTIVE_MANIFEST_WITHOUT_ACTIVATION_STATE"
    elif pointer_result["metadata_status"] != "OBSERVED":
        consistency_status = "MALFORMED_ACTIVATION_STATE"
    elif active_selected and active_selected["segmentation_version"] == selected_version:
        consistency_status = "POINTER_MATCHES_ACTIVE_MANIFEST"
    else:
        consistency_status = "NONATOMIC_POINTER_ACTIVE_MANIFEST_MISMATCH"

    if consistency_status.startswith("NONATOMIC_") or consistency_status == "MALFORMED_ACTIVATION_STATE":
        complete = False
        record_error("selection_consistency", "INCONSISTENT_NONATOMIC_STATE")

    if active_selected:
        protected_page = {
            "segmentation_version": active_selected["segmentation_version"],
            "page_index": YUGALANGURIYA_PROTECTED_PAGE_INDEX,
            "status": active_selected.get("protected_page_status", "UNKNOWN"),
            "exists": active_selected.get("protected_page_exists"),
        }
    else:
        protected_page = {
            "page_index": YUGALANGURIYA_PROTECTED_PAGE_INDEX,
            "status": active_manifest_result["selection_state"],
            "exists": None,
        }

    async def count_active_text_sessions(max_time_ms: int):
        return await db.reading_pass_sessions.count_documents(
            {"content_type": "text", "content_id": slug, "status": "active"}, maxTimeMS=max_time_ms
        )

    active_text_sessions, sessions_error = await _inspection_read(deadline, "active_text_sessions", count_active_text_sessions)
    if unavailable("active_text_sessions", sessions_error):
        sessions = {"status": "UNKNOWN", "active_text_session_count": None}
    elif isinstance(active_text_sessions, int) and not isinstance(active_text_sessions, bool) and active_text_sessions >= 0:
        sessions = {"status": "OBSERVED", "active_text_session_count": active_text_sessions}
    else:
        unavailable("active_text_sessions", "MALFORMED_COUNT")
        sessions = {"status": "UNKNOWN", "active_text_session_count": None}
    return {
        "inspection_scope": "YUGALANGURIYA_ONLY",
        "observed_at": datetime.now(timezone.utc).isoformat(),
        "complete": complete,
        "errors": errors,
        "limitations": {
            "atomic_snapshot": False,
            "storage_or_cdn_certification": False,
            "query_max_time_ms": YUGALANGURIYA_INSPECTION_QUERY_MAX_TIME_MS,
            "overall_deadline_ms": YUGALANGURIYA_INSPECTION_DEADLINE_MS,
            "note": "Independent read-only metadata queries; absence and non-atomic inconsistencies require follow-up and do not certify storage, cache, or release readiness.",
        },
        "identity": identity,
        "activation_pointer": pointer_result,
        "retained_manifests": {
            "status": "UNKNOWN" if manifests_error else "OBSERVED",
            "limit": YUGALANGURIYA_INSPECTION_MANIFEST_LIMIT,
            "truncated": manifests_truncated,
            "pointer_version_in_returned_records": pointer_in_manifest_results,
            "records": manifest_observations,
        },
        "active_manifest": active_manifest_result,
        "consistency": {
            "status": consistency_status,
            "non_atomic": True,
            "release_readiness": "NOT_DETERMINED_BY_METADATA_INSPECTION",
        },
        "protected_page": protected_page,
        "active_text_sessions": sessions,
    }


def _release_preflight_index_status(command_result: Any) -> tuple[dict, Optional[str]]:
    """Classify only the required revocation-operation index from listIndexes.

    The caller must never receive index names, arbitrary index keys, or driver
    error text.  A non-exhausted cursor is deliberately partial evidence: the
    preflight does not issue a follow-up getMore because a fixed first batch is
    sufficient only when it is complete.
    """
    if not isinstance(command_result, Mapping):
        return {"status": "UNKNOWN", "exact_unique_operation_id_index": None}, "MALFORMED_INDEX_RESPONSE"
    cursor = command_result.get("cursor")
    if not isinstance(cursor, Mapping) or not isinstance(cursor.get("firstBatch"), list):
        return {"status": "UNKNOWN", "exact_unique_operation_id_index": None}, "MALFORMED_INDEX_RESPONSE"
    if cursor.get("id") not in (0, None):
        return {"status": "UNKNOWN", "exact_unique_operation_id_index": None}, "INDEX_RESULT_TRUNCATED"

    exact = False
    for index in cursor["firstBatch"]:
        if not isinstance(index, Mapping):
            continue
        keys = index.get("key")
        if isinstance(keys, Mapping):
            key_pairs = list(keys.items())
        elif isinstance(keys, list):
            key_pairs = [tuple(pair) for pair in keys if isinstance(pair, (list, tuple)) and len(pair) == 2]
        else:
            continue
        # A partial or sparse unique index does not establish global
        # idempotency: it allows duplicate operation IDs outside its indexed
        # subset.  Treat only MongoDB's ordinary, unfiltered exact index as
        # compatible.  The implementation index created at startup has none
        # of these modifiers.
        if (
            key_pairs == [("operation_id", 1)]
            and index.get("unique") is True
            and index.get("sparse") is not True
            and "partialFilterExpression" not in index
        ):
            exact = True
            break
    return {
        "status": "PRESENT_UNIQUE_EXACT" if exact else "ABSENT_OR_INCOMPATIBLE",
        "exact_unique_operation_id_index": exact,
    }, None


async def _reading_pass_revocation_release_preflight() -> dict:
    """Read bounded revocation prerequisites without changing publication state.

    This is a current-instance, non-atomic metadata observation for the
    protected-text revocation release.  It does not create indexes, seed
    pointers, prepare publications, inspect manuscript content, or decide
    release readiness.  Its narrow result avoids requiring a generic database
    console or exposing database credentials to an administrator.
    """
    deadline = asyncio.get_running_loop().time() + (READING_PASS_RELEASE_PREFLIGHT_DEADLINE_MS / 1000)
    errors: list[dict[str, str]] = []
    complete = True

    def record_error(component: str, code: str) -> None:
        nonlocal complete
        complete = False
        if not any(error["component"] == component and error["code"] == code for error in errors):
            errors.append({"component": component, "code": code})

    async def read_operation_index(max_time_ms: int):
        # Use the driver command directly so MongoDB enforces maxTimeMS for
        # listIndexes too; index_information() has no server-side timeout.
        return await db.command({
            "listIndexes": "reading_pass_text_revocation_operations",
            "cursor": {"batchSize": READING_PASS_RELEASE_PREFLIGHT_INDEX_BATCH_SIZE},
            "maxTimeMS": max_time_ms,
        })

    index_command, index_error = await _inspection_read(deadline, "revocation_operation_index", read_operation_index)
    if index_error:
        record_error("revocation_operation_index", index_error)
        operation_index = {"status": "UNKNOWN", "exact_unique_operation_id_index": None}
    else:
        operation_index, index_shape_error = _release_preflight_index_status(index_command)
        if index_shape_error:
            record_error("revocation_operation_index", index_shape_error)

    async def read_pointers(max_time_ms: int):
        return await db.reader_segment_activation_state.find(
            {},
            {"_id": 0, "book_slug": 1, "active_segmentation_version": 1, "generation": 1},
            max_time_ms=max_time_ms,
        ).sort([("book_slug", 1)]).to_list(READING_PASS_RELEASE_PREFLIGHT_POINTER_LIMIT + 1)

    pointer_rows, pointer_error = await _inspection_read(deadline, "activation_pointers", read_pointers)
    if pointer_error:
        record_error("activation_pointers", pointer_error)
        pointers_result = {
            "status": "UNKNOWN", "limit": READING_PASS_RELEASE_PREFLIGHT_POINTER_LIMIT,
            "truncated": False, "manifest_truncated": None, "duplicate_count": None,
            "observed_count": None, "valid_count": None,
            "compatible_count": None, "incompatible_count": None,
            "compatibility": "UNKNOWN",
        }
    elif not isinstance(pointer_rows, list):
        record_error("activation_pointers", "MALFORMED_POINTER_RESPONSE")
        pointers_result = {
            "status": "UNKNOWN", "limit": READING_PASS_RELEASE_PREFLIGHT_POINTER_LIMIT,
            "truncated": False, "manifest_truncated": None, "duplicate_count": None,
            "observed_count": None, "valid_count": None,
            "compatible_count": None, "incompatible_count": None,
            "compatibility": "UNKNOWN",
        }
    else:
        truncated = len(pointer_rows) > READING_PASS_RELEASE_PREFLIGHT_POINTER_LIMIT
        if truncated:
            record_error("activation_pointers", "RESULT_TRUNCATED")
        rows = pointer_rows[:READING_PASS_RELEASE_PREFLIGHT_POINTER_LIMIT]
        valid_pointers: list[dict[str, Any]] = []
        malformed_count = 0
        duplicate_count = 0
        observed_slugs: set[str] = set()
        for row in rows:
            slug = row.get("book_slug") if isinstance(row, Mapping) else None
            version = _inspection_version_identifier(row.get("active_segmentation_version")) if isinstance(row, Mapping) else None
            generation = row.get("generation") if isinstance(row, Mapping) else None
            if not isinstance(slug, str) or not slug or len(slug) > 160 or not version or not isinstance(generation, int) or isinstance(generation, bool) or generation < 0:
                malformed_count += 1
                continue
            if slug in observed_slugs:
                duplicate_count += 1
                continue
            observed_slugs.add(slug)
            valid_pointers.append({"book_slug": slug, "segmentation_version": version})
        if malformed_count:
            record_error("activation_pointers", "MALFORMED_POINTER_RECORD")
        if duplicate_count:
            record_error("activation_pointers", "DUPLICATE_POINTER_TITLE")

        manifests_error: Optional[str] = None
        manifests_truncated: Optional[bool] = False
        malformed_manifest_count = 0
        active_manifests: list[Any] = []
        if valid_pointers:
            async def read_active_manifests(max_time_ms: int):
                return await db.reader_segment_manifests.find(
                    {"status": "active", "$or": valid_pointers},
                    {"_id": 0, "book_slug": 1, "segmentation_version": 1, "status": 1},
                    max_time_ms=max_time_ms,
                ).to_list(READING_PASS_RELEASE_PREFLIGHT_POINTER_LIMIT + 1)

            active_manifests, manifests_error = await _inspection_read(deadline, "active_manifests", read_active_manifests)
            if manifests_error:
                record_error("active_manifests", manifests_error)
            elif not isinstance(active_manifests, list):
                manifests_error = "MALFORMED_MANIFEST_RESPONSE"
                record_error("active_manifests", manifests_error)
            else:
                manifests_truncated = len(active_manifests) > READING_PASS_RELEASE_PREFLIGHT_POINTER_LIMIT
                if manifests_truncated:
                    record_error("active_manifests", "RESULT_TRUNCATED")
                    active_manifests = active_manifests[:READING_PASS_RELEASE_PREFLIGHT_POINTER_LIMIT]

        if manifests_error:
            compatible_count = None
            incompatible_count = None
            compatibility = "UNKNOWN"
        else:
            manifests_by_pair: dict[tuple[str, str], int] = {}
            for manifest in active_manifests:
                if not isinstance(manifest, Mapping) or manifest.get("status") != "active":
                    malformed_manifest_count += 1
                    continue
                slug = manifest.get("book_slug")
                version = _inspection_version_identifier(manifest.get("segmentation_version"))
                if not isinstance(slug, str) or not slug or len(slug) > 160 or not version:
                    malformed_manifest_count += 1
                    continue
                key = (slug, version)
                manifests_by_pair[key] = manifests_by_pair.get(key, 0) + 1
            if malformed_manifest_count:
                record_error("active_manifests", "MALFORMED_MANIFEST_RECORD")
            compatible_count = sum(
                manifests_by_pair.get((pointer["book_slug"], pointer["segmentation_version"]), 0) == 1
                for pointer in valid_pointers
            )
            incompatible_count = len(valid_pointers) - compatible_count
            compatibility = "NO_ACTIVE_POINTERS_OBSERVED" if not valid_pointers and malformed_count == 0 else (
                "ALL_OBSERVED_POINTERS_MATCH_SINGLE_ACTIVE_MANIFEST"
                if not truncated and not manifests_truncated and malformed_count == 0 and duplicate_count == 0 and malformed_manifest_count == 0 and incompatible_count == 0
                else "INCOMPLETE_OR_INCONSISTENT_POINTER_MANIFEST_STATE"
            )
            if not valid_pointers and malformed_count == 0:
                record_error("activation_pointers", "NO_ACTIVE_POINTERS_OBSERVED")
            if incompatible_count:
                record_error("pointer_manifest_compatibility", "POINTER_ACTIVE_MANIFEST_MISMATCH")

        pointers_result = {
            "status": "OBSERVED", "limit": READING_PASS_RELEASE_PREFLIGHT_POINTER_LIMIT,
            "truncated": truncated, "manifest_truncated": manifests_truncated, "duplicate_count": duplicate_count,
            "observed_count": len(rows), "valid_count": len(valid_pointers),
            "compatible_count": compatible_count, "incompatible_count": incompatible_count,
            "compatibility": compatibility,
        }

    return {
        "inspection_scope": "READING_PASS_REVOCATION_RELEASE_PRECONDITIONS",
        "observed_at": datetime.now(timezone.utc).isoformat(),
        "complete": complete,
        "errors": errors,
        "runtime": {
            "startup_db_maintenance_enabled": ENABLE_STARTUP_DB_MAINTENANCE,
            "instance_scope": "CURRENT_INSTANCE_ONLY" if MULTI_REPLICA_ENABLED else "SINGLE_INSTANCE",
        },
        "revocation_operation_index": operation_index,
        "activation_pointers": pointers_result,
        "limitations": {
            "atomic_snapshot": False,
            "all_replica_certification": False,
            "query_max_time_ms": READING_PASS_RELEASE_PREFLIGHT_QUERY_MAX_TIME_MS,
            "overall_deadline_ms": READING_PASS_RELEASE_PREFLIGHT_DEADLINE_MS,
            "note": "Independent, bounded metadata reads only; this does not create an index, seed pointers, certify every replica, or make a release decision.",
        },
    }


def _public_projection_is_live(projected: Optional[dict]) -> bool:
    preview_enabled = projected.get("preview_enabled") if projected else None
    audio_enabled = projected.get("audio_enabled") if projected else None
    audio_url = str(projected.get("audio_url") or "") if projected else ""
    audio_status = str(projected.get("audio_status") or "") if projected else ""
    audio_release_gate = str(projected.get("audiobook_release_gate") or "") if projected else ""
    audio_qa_status = str(projected.get("audio_qa_status") or "").upper() if projected else ""
    audio_contract_is_consistent = bool(
        isinstance(audio_enabled, bool)
        and projected.get("audiobook_enabled") is audio_enabled
        and not audio_url
        and audio_status == ("AVAILABLE" if audio_enabled else "NOT_AVAILABLE")
        and (
            (
                audio_release_gate == "APPROVED"
                and audio_qa_status in {"APPROVED", "PASS", "PASSED", "QA_PASSED"}
            )
            if audio_enabled
            else not audio_release_gate and not audio_qa_status
        )
    )
    return bool(
        projected
        and projected.get("slug") in CONTROLLED_LIVE_BOOK_SLUGS
        and projected.get("publication_status") == "LIVE_APPROVED"
        and projected.get("reader_enabled") is True
        and isinstance(preview_enabled, bool)
        and bool(projected.get("preview_url")) is preview_enabled
        and audio_contract_is_consistent
    )


def _safe_live_public_projection(book: Optional[dict]) -> Optional[dict]:
    projected = public_book_projection(_strip_all_chapter_content(book)) if book else None
    # Legacy chapter-level preview markers cannot safely express the fixed
    # canonical-page boundary. When Reading Pass v2 is disabled, keep the
    # edition discoverable but never advertise a free preview that the legacy
    # chapter endpoint cannot enforce page-by-page.
    if projected and not READING_PASS_V2_ENABLED:
        projected["preview_enabled"] = False
        projected["preview_url"] = ""
        if projected.get("secondary_cta_label") == "Read the first 3 pages free":
            projected["secondary_cta_label"] = "Details"
    return projected if _public_projection_is_live(projected) else None


def _controlled_artifact_is_integrity_quarantined(slug: str) -> bool:
    return controlled_artifact_integrity_quarantined(str(slug or "").strip().lower())


def _slug_is_dracula(slug: str) -> bool:
    return str(slug or "").strip().lower() == "dracula"


def _controlled_artifact_doc(slug: str, *, include_content: bool = False) -> Optional[dict]:
    normalized_slug = str(slug or "").strip().lower()
    if normalized_slug not in CONTROLLED_LIVE_BOOK_SLUGS:
        return None
    if _controlled_artifact_is_integrity_quarantined(normalized_slug):
        return None
    doc = load_controlled_artifact_book(normalized_slug, include_content=include_content)
    if not doc:
        return None
    projected = public_book_projection(_strip_all_chapter_content(doc)) or {}
    if not _public_projection_is_live(projected):
        return None
    return doc


def _reader_audio_truth_doc(book: Optional[dict], slug: str) -> Optional[dict]:
    normalized_slug = str(slug or "").strip().lower()
    artifact = _controlled_artifact_doc(normalized_slug, include_content=False)
    if artifact and book:
        merged = _merge_controlled_publication_truth(book, artifact, slug=normalized_slug)
        if can_expose_audio(merged):
            return merged
        # A controlled artifact is authoritative even when it deliberately
        # disables audio.  Falling through to the MongoDB row here would let a
        # stale package or URL reappear in the reader.
        return merged
    if artifact and can_expose_audio({**artifact, "slug": normalized_slug}):
        return artifact
    if normalized_slug in CATALOG_TRUTH_AUDIO_ENABLED_SLUGS:
        return None
    return book


def _dracula_artifact_doc(*, include_content: bool = False) -> Optional[dict]:
    return _controlled_artifact_doc("dracula", include_content=include_content)


def _matches_public_filters(book: dict, *, category_filter: Optional[str] = None, q: str = "") -> bool:
    if category_filter and book.get("category_slug") != category_filter:
        return False
    q_norm = normalize_text(q).strip().lower()
    if not q_norm:
        return True
    searchable = " ".join(
        normalize_text(book.get(key))
        for key in ("title", "subtitle", "author", "short_description", "description", "category_slug")
    ).lower()
    chapter_titles = " ".join(normalize_text(chapter.get("title")) for chapter in book.get("chapters") or []).lower()
    return q_norm in searchable or q_norm in chapter_titles


def _append_controlled_artifact_projections(
    books: list[dict],
    *,
    category_filter: Optional[str] = None,
    q: str = "",
) -> list[dict]:
    resolved_books: list[dict] = []
    existing_slugs: set[str] = set()
    for book in books:
        slug = str(book.get("slug") or "").strip().lower()
        if not slug:
            resolved_books.append(book)
            continue
        existing_slugs.add(slug)
        if _controlled_artifact_is_integrity_quarantined(slug):
            continue
        artifact = _controlled_artifact_doc(slug, include_content=False)
        if not artifact:
            resolved_books.append(book)
            continue
        merged = _merge_controlled_publication_truth(book, artifact, slug=slug)
        projected = _safe_live_public_projection(merged)
        if projected and _matches_public_filters(
            projected,
            category_filter=category_filter,
            q=q,
        ):
            resolved_books.append(projected)

    appended: list[dict] = []
    for slug in CONTROLLED_LIVE_BOOK_SLUGS:
        if slug in existing_slugs:
            continue
        if _controlled_artifact_is_integrity_quarantined(slug):
            continue
        artifact = _controlled_artifact_doc(slug, include_content=False)
        if not artifact or not _matches_public_filters(artifact, category_filter=category_filter, q=q):
            continue
        projected = _safe_live_public_projection(artifact)
        if projected:
            appended.append(projected)
    return [*appended, *resolved_books]


def _merge_controlled_publication_truth(
    database_book: Optional[dict],
    artifact: dict,
    *,
    slug: str,
) -> dict:
    """Return canonical public truth with only allowlisted DB curation fields.

    Starting from the artifact (instead of overlaying it onto MongoDB) is
    intentional: absent canonical audio/cover fields must remain absent rather
    than inheriting stale database values.
    """

    merged = {**artifact, "slug": str(slug or "").strip().lower()}
    if database_book:
        for field in CONTROLLED_PUBLICATION_DB_EDITORIAL_FIELDS:
            if field in database_book:
                merged[field] = database_book[field]
        conveyor = database_book.get("audiobook_release_conveyor")
        if (
            isinstance(conveyor, dict)
            and conveyor.get("schema_version") == AUDIOBOOK_RELEASE_CONVEYOR_SCHEMA
            and conveyor.get("audio_release_approved") is True
            # Canonical protected packages carry their own exact approval,
            # rights and immutable receipts. Legacy conveyor fields cannot
            # override that contract; invalid packages still fail closed in
            # the existing protected-publication validator.
            and artifact.get("audiobook_release_mode") != "PROTECTED_PACKAGE_V2"
        ):
            for field in CONTROLLED_PUBLICATION_DB_CONVEYOR_AUDIO_FIELDS:
                if field in database_book:
                    merged[field] = database_book[field]

    # The controlled publication owns release truth.  A false value is an
    # explicit deny, not an invitation to fill missing values from MongoDB.
    # Clear every audio-shaped field so a stale release record cannot expose
    # controls, manifests, sidecars, or a playable URL for any controlled
    # title (including Dracula).
    if artifact.get("audio_enabled") is False or artifact.get("audiobook_enabled") is False:
        merged.update(
            {
                "audio_enabled": False,
                "audiobook_enabled": False,
                "generate_audiobook": False,
                "audiobook_provider": "",
                "audiobook_voice": "",
                "audio_asset_slug": "",
                "audiobook_assets": {},
                "audiobook": {},
                "audiobook_manuscript_sha256": "",
                "audiobook_release_conveyor": {},
                "audiobook_assets_updated_at": "",
                "audio_status": "",
                "audiobook_release_gate": "",
                "audio_qa_status": "",
            }
        )
    return merged


def _audiobook_release_reader_truth(existing: dict, slug: str) -> dict:
    """Resolve reader eligibility from validated controlled-publication truth.

    Some controlled titles intentionally retain a legacy Mongo shell while the
    file-backed artifact owns the already-live reader, rights, cover, chapter,
    and manuscript truth. Audio activation may use that validated artifact for
    eligibility, but the release conveyor and storage mutation remain
    database-owned.
    """

    normalized_slug = str(slug or "").strip().lower()
    artifact = load_controlled_artifact_book(normalized_slug, include_content=False)
    if not artifact:
        return existing
    return _merge_controlled_publication_truth(
        existing,
        artifact,
        slug=normalized_slug,
    )


def _home_curation_controlled_truth_docs(books: list[dict]) -> list[dict]:
    """Resolve Home books with controlled publication truth taking precedence.

    The Home query intentionally uses a compact projection that excludes audio
    assets and release evidence. A same-slug database summary must therefore
    never shadow its complete controlled artifact. Editorial fields remain
    database-controlled, but reader, rights, cover, and audio truth come from
    the validated artifact.
    """

    database_by_slug: dict[str, dict] = {}
    database_order: list[str] = []
    unkeyed: list[dict] = []
    for book in books:
        slug = str(book.get("slug") or "").strip().lower()
        if not slug:
            unkeyed.append(book)
            continue
        if slug not in database_by_slug:
            database_order.append(slug)
        database_by_slug[slug] = book

    resolved: list[dict] = []
    resolved_slugs: set[str] = set()
    for slug in CONTROLLED_LIVE_BOOK_SLUGS:
        database_book = database_by_slug.get(slug)
        artifact = _controlled_artifact_doc(slug, include_content=False)
        if artifact:
            merged = _merge_controlled_publication_truth(
                database_book,
                artifact,
                slug=slug,
            )
            resolved.append(merged)
            resolved_slugs.add(slug)
        elif database_book:
            resolved.append(database_book)
            resolved_slugs.add(slug)

    for slug in database_order:
        if slug not in resolved_slugs:
            resolved.append(database_by_slug[slug])
    resolved.extend(unkeyed)
    return resolved


def _append_dracula_artifact_projection(
    books: list[dict],
    *,
    category_filter: Optional[str] = None,
    q: str = "",
) -> list[dict]:
    return _append_controlled_artifact_projections(books, category_filter=category_filter, q=q)


async def _find_public_book_candidate(
    slug: str,
    projection: dict,
    *,
    include_artifact_content: bool = False,
) -> tuple[Optional[dict], str]:
    if not _is_controlled_public_slug(slug):
        return None, "missing"
    normalized_slug = str(slug or "").strip().lower()
    if _controlled_artifact_is_integrity_quarantined(normalized_slug):
        return None, "integrity_quarantined"
    doc = await db.books.find_one(
        _controlled_public_book_query({"slug": normalized_slug}),
        projection,
    )
    artifact = _controlled_artifact_doc(
        normalized_slug,
        include_content=include_artifact_content,
    )
    if artifact:
        resolved = _merge_controlled_publication_truth(
            doc,
            artifact,
            slug=normalized_slug,
        )
        if _safe_live_public_projection(resolved):
            return resolved, "artifact"
    if doc and _safe_live_public_projection(doc):
        return doc, "db"
    return None, "missing"


# A fresh opaque epoch prevents old entries becoming reachable after marker loss.
# Standalone Redis only: the read script derives the payload key from the epoch.
_PUBLIC_CACHE_READ_SCRIPT = """
local generation = redis.call('GET', KEYS[1])
if not generation or #generation ~= 32 or string.find(generation, '[^0-9a-f]') then
    return false
end
return {generation, redis.call('GET', ARGV[1] .. generation .. ':' .. ARGV[2])}
"""
_PUBLIC_CACHE_FILL_SCRIPT = """
if redis.call('GET', KEYS[1]) ~= ARGV[1] then return 0 end
redis.call('SETEX', KEYS[2], ARGV[2], ARGV[3])
return 1
"""
# Compare-and-rotate makes a transport replay a no-op after any intervening
# invalidation. A replay must never restore an earlier epoch with retained data.
_PUBLIC_CACHE_INVALIDATE_SCRIPT = """
local current = redis.call('GET', KEYS[1])
if current ~= ARGV[1] and not (not current and ARGV[1] == '') then return 0 end
redis.call('SET', KEYS[1], ARGV[2])
return 1
"""
# Copy-on-write task context: concurrent requests cannot replace each other's fill
# tickets. Bounded and consumed on fill; an unpaired/warm writer cannot cache a
# payload computed before a generation change.
_public_cache_fill_tickets: ContextVar = ContextVar("public_cache_fill_tickets", default=None)


def _public_metadata_redis_enabled() -> bool:
    return bool(_redis_available and _redis_client is not None and
                (REDIS_PUBLIC_METADATA_ENABLED or _redis_cache_enabled()))


# Positive opt-in scopes only. Legacy public preview/blog bodies retain their
# existing local behavior unless the broader shared-state flags are enabled.
_PUBLIC_METADATA_REDIS_SCOPES = frozenset({
    "home_payload", "home_books_page", "categories", "home_curated_v4_controlled_truth_v3",
    "home_surface_catalog_docs_v1", "home_surface_audio_contracts_v1",
    "home_hero_contract_v1", "home_listening_contract_v1", "books", "book_detail",
    "book_chapters", "featured", "settings_social", "settings_brand", "settings_public",
    "reading_packs", "payment_packs", "payment_config", "payment_offers",
})


def _public_cache_redis_for_key(key: str) -> bool:
    return bool(_public_metadata_redis_enabled() and
                (_redis_cache_enabled() or key.split(":", 1)[0] in _PUBLIC_METADATA_REDIS_SCOPES))


def _public_metadata_only_key(key: str) -> bool:
    return bool(REDIS_PUBLIC_METADATA_ENABLED and not (REDIS_CACHE_ENABLED or MULTI_REPLICA_ENABLED)
                and key.split(":", 1)[0] in _PUBLIC_METADATA_REDIS_SCOPES)


def _public_metadata_source_binding():
    try:
        try:
            from utils.runtime_source_attestation import runtime_source_attestation
        except ModuleNotFoundError:
            from backend.utils.runtime_source_attestation import runtime_source_attestation
        source = runtime_source_attestation()
        digest = source.get("observed_sha256", "")
        return digest if source.get("status") == "MEASURED_MATCHES_MANIFEST" and re.fullmatch(r"[0-9a-f]{64}", digest) else None
    except Exception:
        return None


def _clear_local_public_metadata():
    global _public_cache_generation
    _public_cache_generation += 1
    _public_cache.clear()


def _public_metadata_mutation(handler=None, *, preserve_existing_control=False,
                              failure_detail="Metadata mutation unavailable or requires reconciliation; do not retry blindly"):
    if handler is None:
        return lambda selected: _public_metadata_mutation(
            selected, preserve_existing_control=preserve_existing_control,
            failure_detail=failure_detail)
    # Original FastAPI signature resolves require_admin before this wrapper.
    @wraps(handler)
    async def guarded(*args, **kwargs):
        enabled = REDIS_PUBLIC_METADATA_ENABLED and not (REDIS_CACHE_ENABLED or MULTI_REPLICA_ENABLED)
        if not enabled and not preserve_existing_control:
            return await handler(*args, **kwargs)  # Defaults OFF/legacy unchanged.
        result = None
        completed = False
        try:
            async with metadata_cache.mutation(db, enabled, operation=handler.__name__):
                _clear_local_public_metadata()
                operation = metadata_cache.current_operation(db)
                result = await handler(*args, **kwargs)
                if isinstance(result, Response) and result.status_code >= 400:
                    raise metadata_cache.AmbiguousResponse(result)
                completed = True
            return result
        except metadata_cache.AmbiguousResponse as exc:
            return exc.response  # Preserve response; durable fence remains.
        except HTTPException:
            raise
        except Exception as exc:
            if completed:
                logger.warning("Metadata applied; cache finalization pending; do not replay source write operation=%s", operation, exc_info=True)
                return result  # A lost finalization reply cannot turn success into 500.
            logger.warning("Metadata mutation unavailable/ambiguous; do not replay", exc_info=True)
            raise HTTPException(status_code=503, detail=failure_detail) from exc
    return guarded


def _public_cache_ticket(key: str, ticket=None, *, consume: bool = False):
    tickets = dict(_public_cache_fill_tickets.get() or {})
    previous = tickets.pop(key, None)
    if not consume and ticket is not None:
        while len(tickets) >= 32:
            tickets.pop(next(iter(tickets)))
        tickets[key] = ticket
    _public_cache_fill_tickets.set(tickets)
    return previous


async def _public_cache_get(key: str):
    _public_cache_ticket(key, consume=True)
    if not PUBLIC_CACHE_ENABLED:
        return None
    if _public_metadata_only_key(key):
        if not _public_metadata_redis_enabled():
            return None  # Optional Redis down: no extra Mongo authority round trip.
        try:
            authority = await metadata_cache.Control(db).read(cache=True)
            if not authority or authority["state"] != "ACTIVE" or not _public_metadata_redis_enabled():
                return None
            source = _public_metadata_source_binding()
            if not source:
                return None
            slot_key, logical = metadata_cache.slot(REDIS_KEY_PREFIX, key + ":source:" + source)
            blob = await _redis_client.execute_command("EVAL_RO", metadata_cache.READ, 1, slot_key, authority["epoch"], logical)
            if blob:
                return metadata_cache.decode(blob)
            _public_cache_ticket(key, ("durable", authority["epoch"], source))
        except Exception:
            _cache_stats["public-cache_read_error"] += 1
        return None
    if _public_cache_redis_for_key(key):
        try:
            # Exactly one application command on a hit or miss; no EVALSHA load retry.
            row = await _redis_client.execute_command(
                "EVAL_RO", _PUBLIC_CACHE_READ_SCRIPT, 1,
                _redis_key("public-cache-v2", "generation"),
                _redis_key("public-cache-v2") + ":", hashlib.sha256(key.encode("utf-8")).hexdigest(),
            )
            if not row or len(row) != 2:
                return None
            generation = _redis_text(row[0])
            if not re.fullmatch(r"[0-9a-f]{32}", generation):
                return None
            if row[1] is not None:
                try:
                    return _cache_payload_decode(row[1])
                except Exception:
                    _cache_stats["public-cache_decode_error"] += 1
            _public_cache_ticket(key, ("redis", generation))
        except Exception:
            # Metadata is rebuilt through the authoritative route; never fall back
            # to a stale local or generation-zero entry on Redis failure.
            _cache_stats["public-cache_read_error"] += 1
        return None
    generation = _public_cache_generation
    item = _public_cache.get(key)
    if item:
        expires_at, value = item
        if expires_at > time.monotonic():
            _public_cache.move_to_end(key)
            return value
        _public_cache.pop(key, None)
    _public_cache_ticket(key, ("local", generation))
    return None


async def _public_cache_set(key: str, value) -> None:
    ticket = _public_cache_ticket(key, consume=True)
    if not PUBLIC_CACHE_ENABLED or ticket is None:
        return
    if _public_metadata_only_key(key):
        try:
            if ticket[0] != "durable" or not _public_metadata_redis_enabled():
                return
            authority = await metadata_cache.Control(db).read(cache=True)
            if not authority or authority["state"] != "ACTIVE" or authority["epoch"] != ticket[1]:
                return
            if len(ticket) != 3 or _public_metadata_source_binding() != ticket[2]:
                return
            payload = metadata_cache.encode(value)
            slot_key, logical = metadata_cache.slot(REDIS_KEY_PREFIX, key + ":source:" + ticket[2])
            await _redis_client.eval(metadata_cache.FILL, 1, slot_key, ticket[1], logical, payload,
                                     min(600, max(1, _ttl_with_jitter(PUBLIC_CACHE_TTL_SECONDS))))
        except Exception:
            _cache_stats["public-cache_write_error"] += 1
        return
    if _public_cache_redis_for_key(key):
        if ticket[0] != "redis":
            return
        try:
            payload = _cache_payload_encode_for_redis("public-cache", value)
            if payload is None:
                return
            await _redis_client.eval(
                _PUBLIC_CACHE_FILL_SCRIPT, 2,
                _redis_key("public-cache-v2", "generation"),
                _redis_key("public-cache-v2", ticket[1], hashlib.sha256(key.encode("utf-8")).hexdigest()),
                ticket[1], _ttl_with_jitter(PUBLIC_CACHE_TTL_SECONDS), payload,
            )
        except Exception:
            _cache_stats["public-cache_write_error"] += 1
        return
    if ticket != ("local", _public_cache_generation):
        return
    if _redis_cache_payload_is_media(value):
        _cache_stats["public-cache_media_skip"] += 1
        return
    _public_cache[key] = (time.monotonic() + PUBLIC_CACHE_TTL_SECONDS, value)
    _public_cache.move_to_end(key)
    while len(_public_cache) > PUBLIC_CACHE_MAX_ENTRIES:
        _public_cache.popitem(last=False)


async def _public_cache_clear(*, public_metadata: bool = True) -> None:
    global _public_cache_generation
    _public_cache_generation += 1
    _public_cache.clear()
    if REDIS_PUBLIC_METADATA_ENABLED and not (REDIS_CACHE_ENABLED or MULTI_REPLICA_ENABLED):
        if public_metadata and not metadata_cache.mutation_held(db):
            await metadata_cache.Control(db).rotate()
        return
    if _public_metadata_redis_enabled():
        # Read AFTER the source mutation, then compare-and-rotate atomically.
        # If another clear supersedes this epoch (or our reply is lost), the Lua
        # replay is a no-op, not a SET that could restore old retained entries.
        marker = _redis_key("public-cache-v2", "generation")
        expected = await _redis_client.get(marker)
        await _redis_client.eval(
            _PUBLIC_CACHE_INVALIDATE_SCRIPT, 1, marker,
            expected if expected is not None else b"", uuid.uuid4().hex,
        )
    if _redis_cache_enabled():
        await _redis_client.incr(_redis_key("reader-content-cache", "generation"))


def _client_etag_matches(request: Request, etag: str) -> bool:
    if not etag:
        return False
    raw = request.headers.get("if-none-match", "")
    if not raw:
        return False
    candidates = {item.strip() for item in raw.split(",") if item.strip()}
    return "*" in candidates or etag in candidates


def _is_public_cache_path(path: str) -> bool:
    return path in PUBLIC_CACHE_PATHS or any(path.startswith(prefix) for prefix in PUBLIC_CACHE_PREFIXES)


def _is_public_anonymous_cacheable_response(
    method: str,
    path: str,
    status_code: int,
    authorization: str = "",
) -> bool:
    return (
        method == "GET"
        and status_code == 200
        and not authorization
        and _is_public_cache_path(path)
    )


def _cache_control_is_publicly_cacheable(headers: List[Tuple[bytes, bytes]]) -> bool:
    cache_control_values = [
        value.decode("latin-1")
        for name, value in headers
        if name.lower() == b"cache-control"
    ]
    directives = {
        directive.strip().lower()
        for value in cache_control_values
        for directive in value.split(",")
        if directive.strip()
    }
    return "public" in directives and "no-store" not in directives


def _merge_vary_origin(headers: List[Tuple[bytes, bytes]]) -> List[Tuple[bytes, bytes]]:
    vary_values = [
        value.decode("latin-1")
        for name, value in headers
        if name.lower() == b"vary"
    ]
    tokens = [
        token.strip()
        for value in vary_values
        for token in value.split(",")
        if token.strip()
    ]
    if any(token == "*" for token in tokens):
        return list(headers)

    merged_tokens: List[str] = []
    seen = set()
    for token in tokens:
        normalized = token.lower()
        if normalized not in seen:
            seen.add(normalized)
            merged_tokens.append(token)
    if "origin" not in seen:
        merged_tokens.append("Origin")

    without_vary = [(name, value) for name, value in headers if name.lower() != b"vary"]
    without_vary.append((b"vary", ", ".join(merged_tokens).encode("latin-1")))
    return without_vary


class PublicCacheVaryOriginMiddleware:
    """Ensure every public cache variant is separated by browser Origin."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope.get("type") != "http":
            await self.app(scope, receive, send)
            return

        request_headers = {
            name.lower(): value
            for name, value in scope.get("headers", [])
        }
        authorization = request_headers.get(b"authorization", b"").decode("latin-1")

        async def send_with_public_vary(message):
            if message["type"] == "http.response.start":
                response_headers = list(message.get("headers", []))
                if (
                    _is_public_anonymous_cacheable_response(
                        scope.get("method", ""),
                        scope.get("path", ""),
                        message.get("status", 500),
                        authorization,
                    )
                    and _cache_control_is_publicly_cacheable(response_headers)
                ):
                    message = dict(message)
                    message["headers"] = _merge_vary_origin(response_headers)
            await send(message)

        await self.app(scope, receive, send_with_public_vary)


async def _reader_content_cache_generation_value() -> int:
    if not _redis_cache_enabled():
        return 0
    raw = await _redis_client.get(_redis_key("reader-content-cache", "generation"))
    if raw is None:
        return 0
    try:
        return int(raw)
    except (TypeError, ValueError):
        return 0


def _user_cache_key(user_id: str) -> str:
    return _redis_key("user", user_id)


def _user_wallet_cache_key(user_id: str) -> str:
    return _redis_key("user-wallet", user_id)


def _user_session_cache_key(session_id: str) -> str:
    return _redis_key("user-session", session_id)


def _user_transactions_cache_id(user_id: str) -> str:
    return f"user:{user_id}:wallet-transactions"


def _user_payment_intents_cache_id(user_id: str) -> str:
    return f"user:{user_id}:payment-intents"


async def _cache_user_doc(user: Optional[dict]) -> None:
    if not user or not _redis_cache_enabled():
        return
    doc = {k: v for k, v in dict(user).items() if k not in {"_id", "password_hash"}}
    try:
        payload = _cache_payload_encode_for_redis("user_doc", doc)
        if payload is None:
            return
        await _redis_client.setex(_user_cache_key(doc["id"]), _ttl_with_jitter(USER_AUTH_CACHE_TTL_SECONDS), payload)
    except Exception:
        logger.warning("Redis user cache set failed", exc_info=True)
        _cache_stats["user_doc_error"] += 1


async def _cached_user_doc(user_id: str) -> Optional[dict]:
    if not user_id:
        return None
    if _redis_cache_enabled():
        try:
            blob = await _redis_client.get(_user_cache_key(user_id))
            if blob:
                _cache_stats["user_doc_hit"] += 1
                return _cache_payload_decode(blob)
        except Exception:
            logger.warning("Redis user cache get failed", exc_info=True)
            _cache_stats["user_doc_error"] += 1
    _cache_stats["user_doc_miss"] += 1
    user = await db.users.find_one({"id": user_id}, {"_id": 0, "password_hash": 0})
    await _cache_user_doc(user)
    return user


async def _cache_user_session(session: Optional[dict]) -> None:
    if not session or not _redis_cache_enabled():
        return
    doc = {k: v for k, v in dict(session).items() if k != "_id"}
    try:
        payload = _cache_payload_encode_for_redis("user_session", doc)
        if payload is None:
            return
        await _redis_client.setex(_user_session_cache_key(doc["id"]), _ttl_with_jitter(USER_SESSION_CACHE_TTL_SECONDS), payload)
    except Exception:
        logger.warning("Redis user session cache set failed", exc_info=True)
        _cache_stats["user_session_error"] += 1


async def _cached_user_session(session_id: str, user_id: Optional[str] = None) -> Optional[dict]:
    if not session_id:
        return None
    if _redis_cache_enabled():
        try:
            blob = await _redis_client.get(_user_session_cache_key(session_id))
            if blob:
                session = _cache_payload_decode(blob)
                if not user_id or session.get("user_id") == user_id:
                    _cache_stats["user_session_hit"] += 1
                    return session
        except Exception:
            logger.warning("Redis user session cache get failed", exc_info=True)
            _cache_stats["user_session_error"] += 1
    _cache_stats["user_session_miss"] += 1
    query = {"id": session_id}
    if user_id:
        query["user_id"] = user_id
    session = await db.user_sessions.find_one(query, {"_id": 0})
    await _cache_user_session(session)
    return session


async def _set_user_wallet_cache(user_id: str, wallet_seconds: int) -> None:
    if not user_id or not _redis_cache_enabled():
        return
    try:
        await _redis_client.setex(_user_wallet_cache_key(user_id), _ttl_with_jitter(USER_WALLET_CACHE_TTL_SECONDS), int(wallet_seconds))
    except Exception:
        logger.warning("Redis wallet cache set failed", exc_info=True)
        _cache_stats["user_wallet_error"] += 1


async def _cached_user_wallet_seconds(user_id: str) -> int:
    if _redis_cache_enabled():
        try:
            raw = await _redis_client.get(_user_wallet_cache_key(user_id))
            if raw is not None:
                _cache_stats["user_wallet_hit"] += 1
                return int(_redis_text(raw) or 0)
        except Exception:
            logger.warning("Redis wallet cache get failed", exc_info=True)
            _cache_stats["user_wallet_error"] += 1
    _cache_stats["user_wallet_miss"] += 1
    fresh = await db.users.find_one({"id": user_id}, {"_id": 0, "reading_seconds_balance": 1, "wallet_seconds": 1}) or {}
    wallet = int(fresh.get("reading_seconds_balance", fresh.get("wallet_seconds", 0)) or 0)
    await _set_user_wallet_cache(user_id, wallet)
    return wallet


async def _invalidate_user_cache(user_id: str, *, session_ids: Optional[List[str]] = None) -> None:
    if not user_id or not _redis_cache_enabled():
        return
    keys = [_user_cache_key(user_id), _user_wallet_cache_key(user_id)]
    for session_id in session_ids or []:
        if session_id:
            keys.append(_user_session_cache_key(session_id))
    await _redis_cache_delete("user-private", _user_transactions_cache_id(user_id))
    await _redis_cache_delete("user-private", _user_payment_intents_cache_id(user_id))
    await _redis_cache_delete_keys(*keys)


async def _invalidate_user_cache_strict(user_id: str, *, session_ids: Optional[List[str]] = None) -> None:
    """Invalidate authentication caches or raise so credential recovery can resume.

    Normal cache invalidation is best-effort for customer requests. A password
    rotation is different: returning success while an old authentication cache
    is still usable is unsafe. This intentionally bypasses the best-effort
    wrappers and lets the operator retry the same persisted operation.
    """
    if not user_id or not _redis_cache_enabled():
        return
    keys = [
        _user_cache_key(user_id),
        _user_wallet_cache_key(user_id),
        _cache_digest_key("user-private", _user_transactions_cache_id(user_id)),
        _cache_digest_key("user-private", _user_payment_intents_cache_id(user_id)),
    ]
    for session_id in session_ids or []:
        if session_id:
            keys.append(_user_session_cache_key(session_id))
    await _redis_client.delete(*keys)


async def _reader_book_access_doc(slug: str, *, admin_preview: bool = False, populate_cache: bool = True) -> Optional[dict]:
    if not admin_preview and not _is_controlled_public_slug(slug):
        return None
    if not admin_preview and _controlled_artifact_is_integrity_quarantined(slug):
        return None
    generation = await _reader_content_cache_generation_value()
    cache_key = f"book-access:{CONTROLLED_PUBLICATION_TRUTH_GATE_VERSION}:{PUBLIC_CATALOG_TRUTH_CACHE_VERSION}:{generation}:{'admin' if admin_preview else 'public'}:{slug}"
    cached = await _redis_cache_get("reader-content", cache_key)
    if cached is not None:
        return cached
    if admin_preview:
        doc = await db.books.find_one({"slug": slug}, READER_ACCESS_PROJECTION)
    else:
        # Controlled publication packets are the public catalog truth. Prefer
        # them over a stale runtime database copy so chapter metadata and the
        # chapter body are always derived from the same approved source.
        doc = _controlled_artifact_doc(slug, include_content=False)
        if not doc:
            doc = await db.books.find_one(
                _controlled_public_book_query({"slug": slug}),
                READER_ACCESS_PROJECTION,
            )
            if doc and not can_expose_reader(doc):
                doc = None
    if doc and populate_cache:
        await _redis_cache_set("reader-content", cache_key, doc, READER_BOOK_CACHE_TTL_SECONDS)
    return doc


async def _reader_chapter_content(slug: str, chapter_id: str, *, admin_preview: bool = False) -> str:
    if not admin_preview and not _is_controlled_public_slug(slug):
        return ""
    generation = await _reader_content_cache_generation_value()
    cache_key = f"chapter-content:{CONTROLLED_PUBLICATION_TRUTH_GATE_VERSION}:{READER_CONTENT_RENDER_VERSION}:{generation}:{'admin' if admin_preview else 'public'}:{slug}:{chapter_id}"
    # A controlled chapter can span both public and protected canonical pages.
    # When v2 is active, its complete rendered body must not live in shared
    # Redis; canonical page records are the only reader delivery source.
    if not READING_PASS_V2_ENABLED:
        cached = await _redis_cache_get("reader-content", cache_key)
        if cached is not None:
            return str(cached or "")
    if not admin_preview:
        book = await _reader_book_access_doc(slug)
        if not book:
            return ""
    if admin_preview:
        content_doc = await db.books.find_one(
            {"slug": slug, "chapters.id": chapter_id},
            {"_id": 0, "chapters.$": 1},
        )
        target = ((content_doc or {}).get("chapters") or [{}])[0]
        content = target.get("content", "")
    else:
        artifact = _controlled_artifact_doc(slug, include_content=True) or {}
        target = next((chapter for chapter in artifact.get("chapters") or [] if chapter.get("id") == chapter_id), {})
        content = target.get("content", "")
        if not content:
            content_doc = await db.books.find_one(
                {**_controlled_public_book_query({"slug": slug}), "chapters.id": chapter_id},
                {"_id": 0, "chapters.$": 1},
            )
            target = ((content_doc or {}).get("chapters") or [{}])[0]
            content = target.get("content", "")
    rendered_content, _ = _manual_content_to_render_html(content)
    if not READING_PASS_V2_ENABLED:
        await _redis_cache_set("reader-content", cache_key, rendered_content, READER_CHAPTER_CACHE_TTL_SECONDS)
    return rendered_content


def _stable_digest(value: Any, length: int = 16) -> str:
    payload = _json.dumps(value, sort_keys=True, ensure_ascii=True, default=str, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:length]


def _reader_chapter_content_version(chapter: dict) -> str:
    content = str(chapter.get("content") or "")
    return _stable_digest({
        "id": chapter.get("id", ""),
        "title": chapter.get("title", ""),
        "order": chapter.get("order", 0),
        "is_preview": bool(chapter.get("is_preview")),
        "updated_at": chapter.get("updated_at", ""),
        "uploaded_at": chapter.get("uploaded_at", ""),
        "word_count": chapter.get("word_count", 0),
        "content_length": len(content),
        "content_hash": hashlib.sha256(content.encode("utf-8")).hexdigest(),
    }, length=20)


def _reader_word_count(text: str) -> int:
    return len(re.findall(r"\b[\w\u0980-\u09FF'-]+\b", text or ""))


def _book_audiobook_doc(book: dict) -> dict:
    value = book.get("audiobook")
    return value if isinstance(value, dict) else {}


def _book_audiobook_provider(book: dict) -> str:
    nested = _book_audiobook_doc(book)
    return str(nested.get("provider") or book.get("audiobook_provider") or "").strip().lower()


def _book_audiobook_url(book: dict) -> str:
    nested = _book_audiobook_doc(book)
    assets = book.get("audiobook_assets") if isinstance(book.get("audiobook_assets"), dict) else {}
    return str(nested.get("url") or assets.get("mp3") or "").strip()


def _book_audiobook_asset_url(book: dict, key: str) -> str:
    nested = _book_audiobook_doc(book)
    nested_assets = nested.get("assets") if isinstance(nested.get("assets"), dict) else {}
    assets = book.get("audiobook_assets") if isinstance(book.get("audiobook_assets"), dict) else {}
    if key == "mp3":
        return str(nested.get("url") or nested_assets.get(key) or assets.get(key) or "").strip()
    return str(nested_assets.get(key) or assets.get(key) or "").strip()


_AUDIOBOOK_PACKAGE_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,119}$")
_SHA256_RE = re.compile(r"^[a-f0-9]{64}$")


def _book_audiobook_package(book: dict) -> dict:
    package = book.get("audiobook_package")
    if isinstance(package, dict):
        return package
    nested = _book_audiobook_doc(book)
    package = nested.get("package")
    return package if isinstance(package, dict) else {}


def _audio_asset_looks_like_b2(url: str) -> bool:
    # Keep legacy controlled-publication manifests proxy-shaped even in test or
    # build environments where storage credentials are intentionally absent.
    # The actual streaming endpoint resolves only exact configured stores.
    parsed = urlparse(url or "")
    return bool(
        _b2_storage_for_url(url) is not None
        or (
            parsed.scheme in {"http", "https"}
            and parsed.netloc.endswith(".backblazeb2.com")
        )
    )


AUDIOBOOK_RELEASE_STATE_FIELD = "audiobook_active_release"
AUDIOBOOK_RELEASE_PACKAGES_FIELD = "audiobook_packages"
AUDIOBOOK_RELEASE_EVIDENCE_FIELD = "audiobook_package_release_evidence"
AUDIOBOOK_RELEASE_PRIMARY_STORE = "prod"
AUDIOBOOK_RELEASE_REPLICA_STORE = "dr"
AUDIOBOOK_ROLLOUT_COOKIE = "earnalism_audiobook_rollout"
AUDIOBOOK_NEW_TITLE_CANARY_SCHEMA = "audiobook_new_title_package_canary.v1"
AUDIOBOOK_HIDDEN_IDENTITY_SCHEMA = "audiobook_hidden_release_identity.v1"
_AUDIOBOOK_ROLLOUT_COOKIE_RE = re.compile(r"^[A-Za-z0-9_-]{24,160}$")


def _book_audiobook_release_state(book: dict) -> dict:
    value = book.get(AUDIOBOOK_RELEASE_STATE_FIELD)
    return value if isinstance(value, dict) else {}


def _book_audiobook_release_packages(book: dict) -> dict[str, dict]:
    value = book.get(AUDIOBOOK_RELEASE_PACKAGES_FIELD)
    if not isinstance(value, dict):
        return {}
    return {
        str(descriptor).strip().lower(): package
        for descriptor, package in value.items()
        if isinstance(package, dict)
    }


def _book_audiobook_release_evidence(book: dict) -> dict[str, dict]:
    value = book.get(AUDIOBOOK_RELEASE_EVIDENCE_FIELD)
    if not isinstance(value, dict):
        return {}
    return {
        str(descriptor).strip().lower(): evidence
        for descriptor, evidence in value.items()
        if isinstance(evidence, dict)
    }


def _has_release_eligible_audiobook_package_evidence(
    book: dict,
    slug: str,
    descriptor: str,
    package: dict,
) -> bool:
    evidence = _book_audiobook_release_evidence(book).get(descriptor)
    if not isinstance(evidence, dict):
        return False
    expected_key = (
        f"v1/prod/sprint1/{slug}/releases/{descriptor}/release-manifest.json"
    )
    sha256_fields = (
        "primary_receipt_sha256",
        "replica_receipt_sha256",
        "release_manifest_sha256",
        "primary_release_manifest_receipt_sha256",
        "replica_release_manifest_receipt_sha256",
    )
    if (
        evidence.get("schema_version")
        != "audiobook_package_release_evidence.v1"
        or evidence.get("slug") != slug
        or evidence.get("release_descriptor_sha256") != descriptor
        or evidence.get("package_version") != package.get("package_version")
        or evidence.get("release_eligible") is not True
        or evidence.get("receipt_roles") != ["primary", "replica"]
        or evidence.get("release_manifest_key") != expected_key
        or any(
            not isinstance(evidence.get(field), str)
            or not _SHA256_RE.fullmatch(evidence[field])
            for field in sha256_fields
        )
    ):
        return False
    try:
        manifest_size = int(evidence.get("release_manifest_size_bytes"))
    except (TypeError, ValueError):
        return False
    primary_version = str(
        evidence.get("primary_release_manifest_version_id") or ""
    ).strip()
    replica_version = str(
        evidence.get("replica_release_manifest_version_id") or ""
    ).strip()
    primary_store = str(
        evidence.get("primary_release_manifest_store") or ""
    ).strip()
    replica_store = str(
        evidence.get("replica_release_manifest_store") or ""
    ).strip()
    identities_valid = bool(
        manifest_size > 0
        and primary_version
        and replica_version
        and primary_version != replica_version
        and primary_store == AUDIOBOOK_RELEASE_PRIMARY_STORE
        and replica_store == AUDIOBOOK_RELEASE_REPLICA_STORE
    )
    if not identities_valid:
        return False
    for track in package.get("tracks") or []:
        for chunk in track.get("chunks") or []:
            for asset in (chunk.get("assets") or {}).values():
                storage = asset.get("storage") if isinstance(asset, dict) else {}
                replicas = asset.get("replicas") if isinstance(asset, dict) else []
                if (
                    not isinstance(storage, dict)
                    or storage.get("store") != primary_store
                    or not isinstance(replicas, list)
                    or not replicas
                    or any(
                        not isinstance(replica, dict)
                        or replica.get("store") != replica_store
                        for replica in replicas
                    )
                ):
                    return False
    return True


def _book_has_audiobook_packages(book: dict) -> bool:
    return bool(_book_audiobook_package(book) or _book_audiobook_release_packages(book))


def _controlled_audiobook_manuscript_sha256(book: dict) -> str:
    nested = _book_audiobook_doc(book)
    return str(
        book.get("audiobook_manuscript_sha256")
        or nested.get("manuscript_sha256")
        or ""
    ).strip().lower()


def _hidden_audiobook_release_descriptor_sha256(book: dict, slug: str) -> str:
    source_hashes = {
        str(book.get(key) or "").strip().lower().removeprefix("sha256:")
        for key in ("content_hash", "source_hash")
        if str(book.get(key) or "").strip()
    }
    source_hashes = {
        value for value in source_hashes if _SHA256_RE.fullmatch(value)
    }
    canary = book.get("audiobook_package_canary")
    candidate_descriptor = (
        str(canary.get("candidate_release_descriptor_sha256") or "")
        if isinstance(canary, dict)
        else ""
    )
    candidate_package = _book_audiobook_release_packages(book).get(
        candidate_descriptor
    )
    candidate_source = (
        str(candidate_package.get("source_sha256") or "").strip().lower()
        if isinstance(candidate_package, dict)
        else ""
    )
    source_sha256 = (
        candidate_source
        if candidate_source in source_hashes
        else next(iter(source_hashes))
        if len(source_hashes) == 1
        else ""
    )
    manuscript_sha256 = _controlled_audiobook_manuscript_sha256(book)
    if not source_sha256 or not _SHA256_RE.fullmatch(manuscript_sha256):
        return ""
    identity = {
        "schema_version": AUDIOBOOK_HIDDEN_IDENTITY_SCHEMA,
        "slug": str(slug or "").strip().lower(),
        "state": "NO_PUBLIC_AUDIO",
        "source_sha256": source_sha256,
        "manuscript_sha256": manuscript_sha256,
    }
    return hashlib.sha256(canonical_json_bytes(identity)).hexdigest()


def _can_expose_audiobook_package_canary(book: dict, slug: str) -> bool:
    normalized_slug = str(slug or "").strip().lower()
    canary = book.get("audiobook_package_canary")
    if not isinstance(canary, dict):
        return False
    state_raw = _book_audiobook_release_state(book)
    packages = _book_audiobook_release_packages(book)
    evidence = book.get(AUDIOBOOK_RELEASE_EVIDENCE_FIELD)
    try:
        state = validate_active_release_state(state_raw)
    except AudiobookReleaseSelectionError:
        return False
    hidden = _hidden_audiobook_release_descriptor_sha256(book, normalized_slug)
    candidate = str(
        state.get("candidate_release_descriptor_sha256") or ""
    ).strip().lower()
    package = packages.get(candidate)
    package_version = (
        str(package.get("package_version") or "")
        if isinstance(package, dict)
        else ""
    )
    evidence_item = (
        evidence.get(candidate)
        if isinstance(evidence, dict)
        else None
    )
    evidence_sha256 = (
        hashlib.sha256(canonical_json_bytes(evidence_item)).hexdigest()
        if isinstance(evidence_item, dict)
        else ""
    )
    receipt_fields = (
        "primary_receipt_sha256",
        "replica_receipt_sha256",
        "primary_release_manifest_receipt_sha256",
        "replica_release_manifest_receipt_sha256",
    )
    return bool(
        canary.get("schema_version") == AUDIOBOOK_NEW_TITLE_CANARY_SCHEMA
        and canary.get("status") == "PUBLIC_AUDIO_PACKAGE_CANARY_APPROVED"
        and canary.get("slug") == normalized_slug
        and canary.get("catalog_audio_enabled") is False
        and canary.get("package_endpoint_enabled") is True
        and canary.get("approval_scope")
        == "transport_canary_only_no_customer_discovery"
        and canary.get("blockers") == []
        and canary.get("post_deploy_proof_required")
        == [
            "PACKAGE_MANIFEST_200_COHORT_AND_404_NON_COHORT",
            "SEGMENT_RANGE_206",
            "TIMESTAMPS_200",
            "BROWSER_PLAYBACK_PASS",
        ]
        and bool(str(canary.get("generated_at") or "").strip())
        and book.get("audio_enabled") is False
        and book.get("audiobook_enabled") is False
        and state.get("status") == "ACTIVE"
        and state.get("slug") == normalized_slug
        and int((state.get("rollout") or {}).get("percentage") or 0) == 5
        and canary.get("rollout_percentage") == 5
        and canary.get("rollout_salt") == (state.get("rollout") or {}).get("salt")
        and hidden
        and canary.get("hidden_release_descriptor_sha256") == hidden
        and canary.get("rollback_descriptor_sha256") == hidden
        and _SHA256_RE.fullmatch(
            str(canary.get("hidden_before_proof_sha256") or "")
        )
        and _SHA256_RE.fullmatch(
            str(
                canary.get(
                    "qa_candidate_release_descriptor_file_sha256"
                )
                or ""
            )
        )
        and book.get("audiobook_hidden_release_descriptor_sha256") == hidden
        and state.get("active_release_descriptor_sha256") == hidden
        and canary.get("candidate_release_descriptor_sha256") == candidate
        and canary.get("candidate_package_version") == package_version
        and evidence_sha256
        and canary.get("package_release_evidence_sha256") == evidence_sha256
        and isinstance(evidence_item, dict)
        and all(
            canary.get(field) == evidence_item.get(field)
            and _SHA256_RE.fullmatch(str(canary.get(field) or ""))
            for field in receipt_fields
        )
        and _validated_audiobook_package(
            book,
            normalized_slug,
            raw_package=package,
            expected_release_descriptor_sha256=candidate,
        )
        is not None
        and _has_release_eligible_audiobook_package_evidence(
            book,
            normalized_slug,
            candidate,
            package,
        )
    )


def _validated_audiobook_package(
    book: dict,
    slug: str,
    *,
    raw_package: Optional[dict] = None,
    expected_release_descriptor_sha256: str = "",
) -> Optional[dict]:
    raw = raw_package if isinstance(raw_package, dict) else _book_audiobook_package(book)
    if raw.get("schema_version") != AUDIOBOOK_PACKAGE_SCHEMA_VERSION:
        return None
    source_sha256 = str(raw.get("source_sha256") or "").strip().lower()
    canonical_source_hashes = {
        str(book.get(key) or "").strip().lower().removeprefix("sha256:")
        for key in ("content_hash", "source_hash")
        if str(book.get(key) or "").strip()
    }
    canonical_source_hashes = {
        value for value in canonical_source_hashes if _SHA256_RE.fullmatch(value)
    }
    manuscript_sha256 = _controlled_audiobook_manuscript_sha256(book)
    release_descriptor_sha256 = (
        str(expected_release_descriptor_sha256 or "").strip().lower()
        or str(book.get("audiobook_release_descriptor_sha256") or "").strip().lower()
    )
    if (
        source_sha256 not in canonical_source_hashes
        or not _SHA256_RE.fullmatch(manuscript_sha256)
        or not _SHA256_RE.fullmatch(release_descriptor_sha256)
    ):
        return None
    try:
        return validate_audiobook_package_contract(
            raw,
            expected_slug=str(slug or "").strip().lower(),
            expected_source_sha256=source_sha256,
            expected_manuscript_sha256=manuscript_sha256,
            expected_release_descriptor_sha256=release_descriptor_sha256,
        )
    except (AudiobookPackageValidationError, TypeError, ValueError):
        return None


def _audiobook_rollout_identity(request: Request, *, create: bool) -> tuple[str, bool]:
    existing = str(request.cookies.get(AUDIOBOOK_ROLLOUT_COOKIE) or "").strip()
    if _AUDIOBOOK_ROLLOUT_COOKIE_RE.fullmatch(existing):
        return existing, False
    if not create:
        return "", False
    return secrets.token_urlsafe(32), True


def _selected_audiobook_package(
    book: dict,
    slug: str,
    request: Optional[Request] = None,
    *,
    create_rollout_identity: bool = False,
) -> tuple[Optional[dict], str, str]:
    # Private replacement selection is server-owned lease state, never a
    # rollout cookie, query argument, client package name or percentage.
    sredni_budget = getattr(getattr(request, 'state', None), 'sredni_initial_review_budget', None) if request is not None else None
    if sredni_budget is not None:
        try:
            selected = sredni_profile.selected_from_verified_budget(book, sredni_budget, country='IN', now=datetime.now(timezone.utc))
            return (selected, selected['release_descriptor_sha256'], '') if selected else (None, '', '')
        except (ReadingPassError, ValueError, KeyError, TypeError):
            return None, '', ''
    native_scope = getattr(getattr(request, "state", None), "native_replacement_scope", None) if request is not None else None
    if native_scope is not None:
        try:
            selected = native_audiobook_profiles.selected_from_verified_scope(book, native_scope)
            return selected, selected["release_descriptor_sha256"], ""
        except (native_audiobook_replacement.ReplacementError, TypeError, KeyError, ValueError):
            return None, "", ""
    state_raw = _book_audiobook_release_state(book)
    packages = _book_audiobook_release_packages(book)
    if state_raw:
        try:
            state = validate_active_release_state(state_raw)
        except AudiobookReleaseSelectionError:
            return None, "", ""
        if state.get("slug") != str(slug or "").strip().lower():
            return None, "", ""
        percentage = int((state.get("rollout") or {}).get("percentage") or 0)
        needs_identity = percentage in {5, 25}
        sticky_key = ""
        created = False
        if request is not None and (needs_identity or create_rollout_identity):
            sticky_key, created = _audiobook_rollout_identity(
                request,
                create=create_rollout_identity,
            )
        if needs_identity and not sticky_key:
            return None, "", ""
        try:
            descriptor = select_release_descriptor_sha256(
                state,
                sticky_key=sticky_key or "deterministic-noncohort",
            )
        except AudiobookReleaseSelectionError:
            return None, "", ""
        raw_package = packages.get(descriptor)
        if not raw_package:
            legacy = str(
                book.get("audiobook_legacy_release_descriptor_sha256") or ""
            ).strip().lower()
            hidden = _hidden_audiobook_release_descriptor_sha256(book, slug)
            bound_hidden = str(
                book.get("audiobook_hidden_release_descriptor_sha256") or ""
            ).strip().lower()
            # Only an exact controlled legacy identity or the deterministic
            # no-audio identity may intentionally omit a package manifest.
            if descriptor not in {legacy, hidden} or (
                descriptor == hidden and bound_hidden != hidden
            ):
                return None, "", sticky_key if created else ""
            return None, descriptor, sticky_key if created else ""
        package = _validated_audiobook_package(
            book,
            slug,
            raw_package=raw_package,
            expected_release_descriptor_sha256=descriptor,
        )
        if not package or not _has_release_eligible_audiobook_package_evidence(
            book,
            slug,
            descriptor,
            package,
        ):
            return None, descriptor, sticky_key if created else ""
        return package, descriptor, sticky_key if created else ""

    package = _validated_audiobook_package(book, slug)
    descriptor = (
        str((package or {}).get("release_descriptor_sha256") or "").strip().lower()
    )
    if package and not _has_release_eligible_audiobook_package_evidence(
        book,
        slug,
        descriptor,
        package,
    ):
        package = None
    return package, descriptor, ""


def _audio_package_storage_url(storage_record: dict) -> str:
    store_name = str(storage_record.get("store") or "").strip()
    bucket = str(storage_record.get("bucket") or "").strip()
    key = str(storage_record.get("key") or "").strip()
    for storage in _b2_storage_configs():
        if storage.get("name") != store_name or storage.get("bucket") != bucket:
            continue
        encoded_key = quote(key, safe="/")
        return f"{storage['endpoint']}/{quote(bucket, safe='')}/{encoded_key}"
    return ""


def _reader_audio_package_manifest_from_package(
    package: Optional[dict],
    slug: str,
) -> Optional[dict]:
    if not package:
        return None
    package_version = package["package_version"]
    tracks: list[dict] = []
    for track in package["tracks"]:
        chunks = []
        for chunk in track["chunks"]:
            segment_path = (
                f"/api/reader/book/{slug}/audiobook/packages/"
                f"{package_version}/segments/{chunk['segment_id']}"
            )
            audio_asset = chunk["assets"]["audio"]
            timestamp_asset = chunk["assets"]["timestamps"]
            chunks.append({
                "segment_id": chunk["segment_id"],
                "order": chunk["order"],
                "start_word": chunk["start_word"],
                "end_word": chunk["end_word"],
                "start_paragraph": chunk["start_paragraph"],
                "end_paragraph": chunk["end_paragraph"],
                "cumulative_start_ms": chunk["cumulative_start_ms"],
                "duration_ms": chunk["duration_ms"],
                "audio_size_bytes": audio_asset["size_bytes"],
                "audio_sha256": audio_asset["sha256"],
                "timestamps_sha256": timestamp_asset["sha256"],
                "audio_url": segment_path,
                "timestamps_url": f"{segment_path}/timestamps",
                "vtt_url": f"{segment_path}/vtt",
                "metadata_url": f"{segment_path}/metadata",
                "mime_type": audio_asset["mime_type"],
                "version": audio_asset["sha256"],
            })
        first = chunks[0]
        tracks.append({
            "id": track["id"],
            "chapter_id": track["chapter_id"],
            "order": track["order"],
            "title": track.get("title", ""),
            "start_word": track["start_word"],
            "end_word": track["end_word"],
            "start_paragraph": track["start_paragraph"],
            "end_paragraph": track["end_paragraph"],
            "cumulative_start_ms": first["cumulative_start_ms"],
            "duration_ms": sum(chunk["duration_ms"] for chunk in chunks),
            "audio_url": first["audio_url"],
            "timestamps_url": first["timestamps_url"],
            "version": first["version"],
            "chunks": chunks,
        })
    return {
        key: package[key]
        for key in (
            "schema_version",
            "slug",
            "package_version",
            "release_descriptor_sha256",
            "duration_ms",
            "segment_count",
            "word_count",
            "paragraph_count",
            "sync_tier",
            "highlight_sync_enabled",
        )
    } | {"version": package_version, "tracks": tracks, "highlight_sync_enabled": False,
         "read_along_enabled": False, "text_linked_navigation_enabled": False}


def _reader_audio_package_manifest(book: dict, slug: str) -> Optional[dict]:
    package, _descriptor, _created = _selected_audiobook_package(book, slug)
    return _reader_audio_package_manifest_from_package(package, slug)


def _audio_package_segment(package: dict, segment_id: str) -> Optional[dict]:
    normalized_segment_id = str(segment_id or "").strip()
    if not _AUDIOBOOK_PACKAGE_ID_RE.fullmatch(normalized_segment_id):
        return None
    for track in package.get("tracks") or []:
        for chunk in track.get("chunks") or []:
            if chunk.get("segment_id") == normalized_segment_id:
                return chunk
    return None


def _reader_audio_asset_url(book: dict, slug: str, key: str, url: str) -> str:
    if _audio_asset_looks_like_b2(url):
        if key == "mp3":
            return f"/api/reader/book/{slug}/audiobook"
        return f"/api/reader/book/{slug}/audiobook/{key}"
    return url


def _reader_manifest_audio(book: dict, slug: str) -> dict:
    if not can_expose_audio({**book, "slug": slug}):
        version = _stable_digest({
            "enabled": False,
            "slug": slug,
            "truth_gate": CONTROLLED_PUBLICATION_TRUTH_GATE_VERSION,
        })
        return {
            "enabled": False,
            "asset_slug": "",
            "provider": "",
            "voice": "",
            "assets": {},
            "url": "",
            "size": 0,
            "duration_ms": 0,
            "release_gate": "",
            "qa_status": "",
            "sync_mode": "",
            "highlight_sync_enabled": False,
            "narration_disclosure": "",
            "package_version": "",
            "version": version,
            "updated_at": "",
        }

    raw_assets = book.get("audiobook_assets") if isinstance(book.get("audiobook_assets"), dict) else {}
    assets = {
        str(key): _reader_audio_asset_url(book, slug, str(key), str(value))
        for key, value in raw_assets.items()
        if value
    }
    package_manifest = _reader_audio_package_manifest(book, slug)
    if package_manifest or _book_has_audiobook_packages(book):
        assets["manifest"] = f"/api/reader/book/{slug}/audiobook/manifest"
    nested = _book_audiobook_doc(book)
    conveyor = book.get("audiobook_release_conveyor") if isinstance(book.get("audiobook_release_conveyor"), dict) else {}
    provider = _book_audiobook_provider(book)
    voice = str(
        book.get("audiobook_voice")
        or conveyor.get("voice")
        or nested.get("voice")
        or ""
    ).strip()
    audio_slug = slugify(book.get("audio_asset_slug") or slug, fallback=slug)
    release_gate = "APPROVED"
    qa_status = audio_release_qa_status({**book, "slug": slug})
    sync_mode = "audio_only"
    narration_disclosure = normalize_text(
        book.get("narration_disclosure")
        or nested.get("narration_disclosure")
        or nested.get("ai_narration_disclosure")
    ).strip()[:160]
    highlight_sync_enabled = False
    enabled = bool(
        book.get("audiobook_enabled")
        or book.get("generate_audiobook")
        or assets
        or _book_audiobook_url(book)
    )
    version = _stable_digest({
        "enabled": enabled,
        "audio_slug": audio_slug,
        "provider": provider,
        "voice": voice,
        "assets": assets,
        "audiobook": nested,
        "release_gate": release_gate,
        "qa_status": qa_status,
        "sync_mode": sync_mode,
        "highlight_sync_enabled": highlight_sync_enabled,
        "read_along_enabled": False,
        "text_linked_navigation_enabled": False,
        "narration_disclosure": narration_disclosure,
        "package_version": package_manifest.get("package_version", "") if package_manifest else "",
        "truth_gate": CONTROLLED_PUBLICATION_TRUTH_GATE_VERSION,
        "updated_at": book.get("audiobook_assets_updated_at", ""),
    })
    return {
        "enabled": enabled,
        "asset_slug": audio_slug,
        "provider": provider,
        "voice": voice,
        # Reader manifests are public metadata. Playback resolves the protected
        # endpoint only after the server has accepted an active audio lease.
        "assets": {},
        "url": "",
        "size": int(nested.get("size", 0) or 0),
        "duration_ms": int(package_manifest.get("duration_ms", 0) if package_manifest else nested.get("duration_ms", nested.get("duration", 0)) or 0),
        "delivery_mode": book.get("audiobook_release_mode", "") if package_manifest else "",
        "release_gate": release_gate,
        "qa_status": qa_status,
        "sync_mode": sync_mode,
        "highlight_sync_enabled": highlight_sync_enabled,
        "read_along_enabled": False,
        "text_linked_navigation_enabled": False,
        "narration_disclosure": narration_disclosure,
        "package_version": package_manifest.get("package_version", "") if package_manifest else "",
        "version": version,
        "updated_at": book.get("audiobook_assets_updated_at", ""),
    }


async def _reader_book_manifest_doc(slug: str, *, admin_preview: bool = False) -> Optional[dict]:
    if not admin_preview and not _is_controlled_public_slug(slug):
        return None
    if not admin_preview and _controlled_artifact_is_integrity_quarantined(slug):
        return None
    generation = await _reader_content_cache_generation_value()
    cache_key = f"book-manifest:{CONTROLLED_PUBLICATION_TRUTH_GATE_VERSION}:{PUBLIC_CATALOG_TRUTH_CACHE_VERSION}:{CHAPTER_INDEX_CONTRACT_VERSION}:{generation}:{'admin' if admin_preview else 'public'}:{slug}"
    cached = await _redis_cache_get("reader-manifest", cache_key)
    if cached is not None:
        return cached

    if admin_preview:
        doc = await db.books.find_one({"slug": slug}, {"_id": 0, "rights_metadata": 0})
    else:
        doc = _controlled_artifact_doc(slug, include_content=True)
        if not doc:
            doc = await db.books.find_one(
                _controlled_public_book_query({"slug": slug}),
                {"_id": 0, "rights_metadata": 0},
            )
            if doc and not can_expose_reader(doc):
                doc = None
    if not doc:
        return None

    chapters = []
    preview_ids = _free_preview_chapter_ids(doc)
    source_chapters = sorted((doc.get("chapters") or []), key=lambda c: (c.get("order", 0), c.get("id", "")))
    total_chapters = len(source_chapters)
    for position, chapter in enumerate(source_chapters, start=1):
        version = _reader_chapter_content_version(chapter)
        chapter_id = chapter.get("id") or ""
        chapters.append(chapter_index_entry({
            "id": chapter_id,
            "title": chapter.get("title", ""),
            "order": chapter.get("order", 0),
            "is_preview": chapter_id in preview_ids,
            "content_version": version,
            "word_count": int(chapter.get("word_count", 0) or _reader_word_count(chapter.get("content", ""))),
            "reading_minutes": int(chapter.get("reading_minutes", 0) or 0),
            "processing_status": chapter.get("processing_status", "ready"),
            "has_images": bool(chapter.get("has_images", False)),
            "content_url": f"/api/reader/chapter/{slug}/{chapter_id}?v={version}" if chapter_id else "",
        }, position=position, total=total_chapters))

    if admin_preview:
        audio_source = doc
    elif can_expose_audio({**doc, "slug": slug}):
        audio_source = doc
    else:
        release_doc = await db.books.find_one(
            _controlled_public_book_query({"slug": slug}),
            _READER_AUDIO_BOOK_PROJECTION,
        )
        audio_source = _reader_audio_truth_doc(release_doc or doc, slug) or {}
    audio = _reader_manifest_audio(audio_source, slug)
    projection_source = audio_source if not admin_preview and audio.get("enabled") is True else doc
    book_public = _safe_live_public_projection(projection_source) or {}
    if not admin_preview and not _public_projection_is_live(book_public):
        return None
    book_public["chapters"] = chapters
    manifest_version = _stable_digest({
        "slug": slug,
        "admin_preview": admin_preview,
        "book": {
            "title": doc.get("title", ""),
            "updated_at": doc.get("updated_at", ""),
            "created_at": doc.get("created_at", ""),
            "is_published": doc.get("is_published", False),
        },
        "chapter_index_contract": CHAPTER_INDEX_CONTRACT_VERSION,
        "chapters": [
            {
                "id": c["id"],
                "title": c["title"],
                "content_version": c["content_version"],
                "index_contract": c["index_contract"],
                "index_title": c["index_title"],
                "index_secondary_label": c["index_secondary_label"],
            }
            for c in chapters
        ],
        "audio": audio.get("version", ""),
    }, length=20)
    result = {
        "book": book_public,
        "chapters": chapters,
        "audio": audio,
        "chapter_index_contract": CHAPTER_INDEX_CONTRACT_VERSION,
        "version": manifest_version,
        "content_generation": generation,
        "generated_at": now_iso(),
    }
    await _redis_cache_set("reader-manifest", cache_key, result, READER_MANIFEST_CACHE_TTL_SECONDS)
    return result


# Recognize Reader HTML and unsafe HTML (which must still be sanitized),
# not arbitrary source notation such as Gutenberg's literal <oe> / <ae>.
# Unrecognized plain-text angle brackets take the existing escaping path.
HTML_TAG_RE = re.compile(
    r"</?(?:p|h[1-6]|blockquote|strong|em|b|i|u|pre|code|sup|sub|"
    r"ul|ol|li|br|hr|img|figure|figcaption|table|thead|tbody|tfoot|tr|th|td|"
    r"span|div|a|script|style|iframe|object|embed|form|input|button|meta|link|"
    r"html|head|body|section|article|header|footer|main|nav|aside|dl|dt|dd|"
    r"small|s|del|ins|mark|q|cite|kbd|samp|var|svg|math|video|audio|source|picture|canvas)"
    r"\b[^>]*>",
    re.IGNORECASE,
)


def _manual_content_to_render_html(content: str) -> tuple[str, List[str]]:
    text = normalize_text(content or "")
    if not text.strip():
        return "", []
    if not HTML_TAG_RE.search(text):
        paragraphs = re.split(r"\n{2,}", text.strip())
        html = "".join(
            f"<p>{_html.escape(p.strip()).replace(chr(10), '<br>')}</p>"
            for p in paragraphs
            if p.strip()
        )
        return html, []
    try:
        from utils.content_processor import sanitize_chapter_html_fragment  # type: ignore
    except Exception:
        return _html.escape(text), ["Content sanitizer unavailable; HTML was escaped."]
    return sanitize_chapter_html_fragment(text)


def _publish_blockers(book: dict) -> List[str]:
    if not normalize_text(book.get("title", "")).strip():
        return ["Title is required."]
    if not book.get("is_published"):
        return []

    blockers: List[str] = []
    slug = str(book.get("slug") or "").strip().lower()
    if slug in CATALOG_TRUTH_EXCLUDED_SLUGS:
        blockers.append("Owner exclusion policy blocks this title from public catalog publication.")
        return blockers
    artifact = load_controlled_artifact_book(slug, include_content=False)
    manifest_approved = bool(
        artifact
        and isinstance(artifact.get("publication_manifest"), dict)
        and artifact["publication_manifest"].get("reader_release", {}).get("status") == "APPROVED"
        and artifact["publication_manifest"].get("reader_release", {}).get("exposed") is True
    )
    if slug not in CONTROLLED_LIVE_BOOK_SLUGS and not manifest_approved:
        blockers.append(
            "Publication safety allowlist requires an approved publication manifest before live publication."
        )
    if not (book.get("cover_image_url") or book.get("cover_url")):
        blockers.append("Front cover is required before publishing.")

    if not manifest_approved:
        for issue in rights_publish_blockers(book):
            blockers.append(f"Rights verification: {issue}")

    for chapter in book.get("chapters") or []:
        status = chapter.get("processing_status") or "ready"
        if status != "ready":
            title = normalize_text(chapter.get("title", "")).strip() or "Untitled chapter"
            blockers.append(f"Chapter '{title}' is {status}.")
    return blockers


def _assert_publishable(book: dict) -> None:
    blockers = _publish_blockers(book)
    if blockers:
        raise HTTPException(status_code=400, detail={"message": "Book is not ready to publish.", "issues": blockers})


def _assert_public_rights_approved(book: dict, asset_label: str) -> None:
    if not book.get("is_published"):
        return
    blockers = rights_publish_blockers(book)
    if blockers:
        raise HTTPException(
            status_code=400,
            detail={
                "message": f"{asset_label} cannot be published without approved rights metadata.",
                "issues": [f"Rights verification: {issue}" for issue in blockers],
            },
        )


BOOK_TEMPLATE_LABELS = {
    "title": "title",
    "booktitle": "title",
    "subtitle": "subtitle",
    "author": "author",
    "category": "category_slug",
    "categoryslug": "category_slug",
    "shortdescription": "short_description",
    "description": "description",
    "estimatedreadingtime": "estimated_reading_time",
    "readingtime": "estimated_reading_time",
    "formats": "formats",
    "format": "formats",
    "benefits": "benefits",
    "whothisisfor": "who_for",
    "whofor": "who_for",
    "whatyouwilllearn": "learnings",
    "learnings": "learnings",
    "aboutauthor": "about_author",
    "abouttheauthor": "about_author",
    "aboutpublisher": "about_author",
    "abouttheauthorpublisher": "about_author",
    "buyurl": "buy_url",
    "paperbackprice": "price_paperback",
    "ebookprice": "price_ebook",
}
BOOK_TEMPLATE_LIST_FIELDS = {"formats", "benefits", "who_for", "learnings"}
BOOK_TEMPLATE_MULTILINE_FIELDS = {"short_description", "description", "about_author"}


def _book_template_label_key(label: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", normalize_text(label).strip().lower())


def _append_book_template_value(target: dict, field: str, value: str) -> None:
    value = normalize_text(value).strip()
    if not value:
        return
    target.setdefault(field, []).append(value)


def _book_template_list(values: List[str]) -> List[str]:
    out: List[str] = []
    for value in values:
        for part in re.split(r"[\n,;]", value):
            item = re.sub(r"^\s*[-*•–—\d.)]+\s*", "", normalize_text(part)).strip()
            if item:
                out.append(item)
    return out


def _parse_book_template_docx(file_bytes: bytes) -> Tuple[dict, List[str], str]:
    try:
        import mammoth  # type: ignore
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"DOCX parser unavailable: {e}")

    result = mammoth.extract_raw_text(io.BytesIO(file_bytes))
    raw_text = normalize_text(result.value or "")
    warnings = [str(m.message) for m in result.messages if getattr(m, "message", None)]
    collected: dict = {}
    current_field: Optional[str] = None

    for raw_line in raw_text.splitlines():
        line = normalize_text(raw_line).strip()
        if not line:
            continue
        match = re.match(r"^([^:：]{2,80})[:：]\s*(.*)$", line)
        if match:
            field = BOOK_TEMPLATE_LABELS.get(_book_template_label_key(match.group(1)))
            if field:
                current_field = field
                _append_book_template_value(collected, field, match.group(2))
                continue
            current_field = None
        elif current_field:
            _append_book_template_value(collected, current_field, line)

    def scalar(field: str, default: str = "") -> str:
        values = collected.get(field) or []
        if field in BOOK_TEMPLATE_MULTILINE_FIELDS:
            return "\n".join(values).strip() or default
        return (values[0].strip() if values else "") or default

    category_value = scalar("category_slug", "business")
    imported = {
        "title": scalar("title"),
        "subtitle": scalar("subtitle"),
        "author": scalar("author", "The Earnalism"),
        "category_slug": canonical_category_slug(category_value, default="business"),
        "short_description": scalar("short_description"),
        "description": scalar("description"),
        "estimated_reading_time": scalar("estimated_reading_time"),
        "price_paperback": scalar("price_paperback"),
        "price_ebook": scalar("price_ebook"),
        "buy_url": scalar("buy_url"),
        "formats": _book_template_list(collected.get("formats") or []) or ["Ebook"],
        "benefits": _book_template_list(collected.get("benefits") or []),
        "who_for": _book_template_list(collected.get("who_for") or []),
        "learnings": _book_template_list(collected.get("learnings") or []),
        "about_author": scalar("about_author"),
        "is_published": False,
    }
    if not imported["title"]:
        warnings.append("No Title field was found in the DOCX template.")
    return imported, warnings, raw_text


DOCX_MIME = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
SECURE_STORAGE_DIR = ROOT_DIR / "secure_storage"
AI_MARKER_PATTERNS = [
    r"\bas an ai language model\b",
    r"\bi cannot (?:provide|assist|help)\b",
    r"\bit is important to note\b",
    r"\bin conclusion\b",
    r"\bdelve into\b",
]
COPYRIGHT_SURFACE_PATTERNS = [
    r"\bit was the best of times\b",
    r"\bcall me ishmael\b",
    r"\ball happy families are alike\b",
]
OFFENSIVE_SURFACE_PATTERNS = [
    r"\bkill all\b",
    r"\bexterminate\b",
    r"\bgenocide\b",
]
BENGALI_TEXT_RE = re.compile(r"[\u0980-\u09FF]")
KEYWORD_STOPWORDS = {
    "about", "after", "again", "also", "because", "before", "being", "between", "chapter",
    "could", "every", "first", "from", "have", "into", "more", "other", "their", "there",
    "these", "this", "through", "under", "were", "when", "where", "which", "with", "would",
    "your", "book", "author", "story", "page", "part", "will",
}


def contains_bengali_text(value: str) -> bool:
    return bool(BENGALI_TEXT_RE.search(value or ""))


def _sanitize_docx_plain(value: str, limit: int = 5000) -> str:
    value = normalize_text(value or "")
    value = re.sub(r"<[^>]+>", "", value)
    value = re.sub(r"[\x00-\x08\x0B\x0C\x0E-\x1F]", "", value)
    return value.strip()[:limit]


def _safe_storage_filename(filename: str) -> str:
    stem = Path(filename or "manuscript.docx").stem
    safe_stem = re.sub(r"[^a-zA-Z0-9._-]+", "-", stem).strip("-")[:80] or "manuscript"
    return f"{safe_stem}.docx"


def _paragraph_text(paragraph) -> str:
    return _sanitize_docx_plain(paragraph.text or "", 10000)


def _paragraph_is_italic(paragraph) -> bool:
    runs = [run for run in paragraph.runs if (run.text or "").strip()]
    return bool(runs) and all(bool(run.italic) for run in runs)


def _derive_docx_metadata(document, raw_text: str, template_data: Optional[dict] = None) -> dict:
    paragraphs = list(document.paragraphs)
    title = ""
    subtitle = ""
    author = ""
    chapter_count = 0

    for index, paragraph in enumerate(paragraphs):
        style = (paragraph.style.name if paragraph.style else "").lower()
        text = _paragraph_text(paragraph)
        if not text:
            continue
        if not title and "heading 1" in style:
            title = text
            for next_para in paragraphs[index + 1:index + 5]:
                next_text = _paragraph_text(next_para)
                if next_text and _paragraph_is_italic(next_para):
                    subtitle = next_text
                    break
        if "heading 2" in style:
            chapter_count += 1
        if not author:
            match = re.match(r"^\s*by\s+(.+)$", text, flags=re.IGNORECASE)
            if match:
                author = _sanitize_docx_plain(match.group(1), 180)

    lines = [_sanitize_docx_plain(line, 300) for line in raw_text.splitlines() if _sanitize_docx_plain(line, 300)]
    if not title and lines:
        title = lines[0]
    if not subtitle:
        for line in lines[1:5]:
            if not re.match(r"^\s*by\s+", line, flags=re.IGNORECASE):
                subtitle = line
                break
    if not author:
        for line in lines[:20]:
            match = re.match(r"^\s*by\s+(.+)$", line, flags=re.IGNORECASE)
            if match:
                author = _sanitize_docx_plain(match.group(1), 180)
                break

    props = getattr(document, "core_properties", None)
    keyword_source = _sanitize_docx_plain(getattr(props, "keywords", "") if props else "", 500)
    if keyword_source:
        keywords = [item.strip() for item in re.split(r"[,;]", keyword_source) if item.strip()][:5]
    else:
        words = re.findall(r"[A-Za-z][A-Za-z'-]{3,}", raw_text.lower())
        counts = defaultdict(int)
        for word in words:
            base = word.strip("'-")
            if base and base not in KEYWORD_STOPWORDS:
                counts[base] += 1
        keywords = [item[0] for item in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:5]]

    word_count = len(re.findall(r"\b[\w\u0980-\u09FF'-]+\b", raw_text or ""))
    template_data = template_data or {}
    return {
        "title": template_data.get("title") or title,
        "subtitle": template_data.get("subtitle") or subtitle,
        "author": template_data.get("author") or author or "The Earnalism",
        "keywords": keywords,
        "chapter_count": chapter_count,
        "word_count": word_count,
    }


def _validate_docx_document(document, raw_text: str) -> Tuple[List[dict], List[str]]:
    checks: List[dict] = []
    warnings: List[str] = []

    def add_check(name: str, passed: bool, severity: str, detail: str, findings: Optional[list] = None):
        checks.append({
            "name": name,
            "status": "PASS" if passed else "FAIL",
            "severity": severity,
            "detail": detail,
            "findings": findings or [],
        })

    text = raw_text or ""
    ai_findings = []
    for idx, paragraph in enumerate(document.paragraphs):
        paragraph_text = _paragraph_text(paragraph)
        for pattern in AI_MARKER_PATTERNS:
            if re.search(pattern, paragraph_text, flags=re.IGNORECASE):
                ai_findings.append({"paragraph_index": idx, "excerpt": paragraph_text[:220]})
    add_check(
        "AI-content marker scan",
        not ai_findings,
        "WARNING",
        "No common AI-authorship markers found." if not ai_findings else "Common AI-authorship markers were found for admin review.",
        ai_findings,
    )
    if ai_findings:
        warnings.append("Potential AI-content markers detected. Review manually before publishing.")

    copyright_findings = []
    for pattern in COPYRIGHT_SURFACE_PATTERNS:
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            copyright_findings.append({"excerpt": text[max(0, match.start() - 80):match.end() + 80]})
    add_check(
        "Plagiarism surface scan",
        not copyright_findings,
        "WARNING",
        "No known common passage matches found." if not copyright_findings else "Known common passage surface matches found.",
        copyright_findings,
    )

    offensive_findings = []
    for pattern in OFFENSIVE_SURFACE_PATTERNS:
        match = re.search(pattern, text, flags=re.IGNORECASE)
        if match:
            offensive_findings.append({"excerpt": text[max(0, match.start() - 80):match.end() + 80]})
    add_check(
        "Offensive text surface scan",
        not offensive_findings,
        "WARNING",
        "No configured offensive text markers found." if not offensive_findings else "Configured offensive text markers were found.",
        offensive_findings,
    )

    heading_names = [(p.style.name if p.style else "") for p in document.paragraphs if _paragraph_text(p)]
    has_heading = any("Heading" in name for name in heading_names)
    if not has_heading:
        warnings.append("No DOCX heading styles were detected. Chapter detection may be incomplete.")
    add_check(
        "Heading hierarchy",
        has_heading,
        "INFO" if has_heading else "WARNING",
        "DOCX heading styles detected." if has_heading else "No heading styles detected.",
    )

    inline_images = len(getattr(document, "inline_shapes", []))
    floating_images = document.element.xml.count("<wp:anchor")
    add_check(
        "Inline image rendering",
        floating_images == 0,
        "INFO" if floating_images == 0 else "WARNING",
        f"{inline_images} inline image(s), {floating_images} floating image layout risk(s).",
        [{"inline_images": inline_images, "floating_images": floating_images}],
    )
    if floating_images:
        warnings.append("Floating images can shift unpredictably in reader preview. Prefer inline images.")

    readable = len(text.strip()) > 0
    add_check(
        "Structural integrity",
        readable,
        "ERROR" if not readable else "INFO",
        "DOCX text was readable." if readable else "No readable text could be extracted.",
    )
    return checks, warnings


def _format_docx_document(document) -> None:
    try:
        from docx.shared import Pt  # type: ignore
    except Exception:
        Pt = None
    for paragraph in document.paragraphs:
        style_name = paragraph.style.name if paragraph.style else ""
        clean_text = _sanitize_docx_plain(paragraph.text, 20000)
        if paragraph.text != clean_text:
            for run in paragraph.runs:
                run.text = ""
            paragraph.add_run(clean_text)
        if Pt:
            paragraph.paragraph_format.space_after = Pt(8)
            paragraph.paragraph_format.line_spacing = 1.15
            for run in paragraph.runs:
                run.font.name = "Noto Serif Bengali" if contains_bengali_text(run.text) else "Georgia"
                if "Heading 1" in style_name:
                    run.font.size = Pt(22)
                    run.bold = True
                elif "Heading 2" in style_name:
                    run.font.size = Pt(18)
                    run.bold = True
                elif "Heading 3" in style_name:
                    run.font.size = Pt(15)
                    run.bold = True
                else:
                    run.font.size = Pt(12)


def _docx_credit_rows(admin_user_id: str, session_id: str, file_name: str, upload_id: str, tasks: List[dict]) -> List[dict]:
    now = now_iso()
    rows = []
    for task in tasks:
        units = float(task.get("units", 0) or 0)
        credits = round(float(task.get("credits_used", 0) or 0), 4)
        rows.append({
            "id": str(uuid.uuid4()),
            "user_id": admin_user_id,
            "session_id": session_id,
            "file_name": file_name,
            "upload_id": upload_id,
            "operation_type": "docx_validation_upload",
            "task": task.get("task", "unknown"),
            "units": units,
            "credits_used": credits,
            "timestamp": now,
        })
    return rows


async def _store_admin_upload_artifact(upload_id: str, safe_filename: str, kind: str, body: bytes, content_type: str) -> str:
    if MULTI_REPLICA_ENABLED:
        file_name = f"{upload_id}/{kind}/{safe_filename}"
        file_id = await admin_upload_files.upload_from_stream(
            file_name,
            body,
            metadata={
                "upload_id": upload_id,
                "kind": kind,
                "filename": safe_filename,
                "content_type": content_type,
                "created_at": now_iso(),
            },
        )
        return f"gridfs://admin_upload_files/{file_id}"

    storage_dir = SECURE_STORAGE_DIR / upload_id
    target_dir = storage_dir / "validated" if kind == "validated" else storage_dir
    target_dir.mkdir(parents=True, exist_ok=True)
    target_path = target_dir / safe_filename
    target_path.write_bytes(body)
    prefix = "secure_storage/{upload_id}/validated" if kind == "validated" else "secure_storage/{upload_id}"
    return f"{prefix.format(upload_id=upload_id)}/{safe_filename}"


async def _process_docx_upload(
    *,
    docx_file: UploadFile,
    request: Request,
    admin: dict,
    front_cover: Optional[UploadFile] = None,
    back_cover: Optional[UploadFile] = None,
) -> dict:
    start = time.perf_counter()
    filename = docx_file.filename or "book-upload.docx"
    content_type = (docx_file.content_type or "").split(";", 1)[0].strip().lower()
    if not filename.lower().endswith(".docx") or content_type != DOCX_MIME:
        raise HTTPException(status_code=400, detail="Upload a valid .DOCX file with the correct Office Open XML MIME type.")
    body = await docx_file.read()
    if len(body) > DOCX_UPLOAD_MAX_BYTES:
        raise HTTPException(status_code=400, detail=f"DOCX upload must be under {DOCX_UPLOAD_MAX_BYTES} bytes.")

    upload_id = str(uuid.uuid4())
    safe_filename = _safe_storage_filename(filename)

    try:
        await _store_admin_upload_artifact(upload_id, safe_filename, "original", body, DOCX_MIME)
        from docx import Document  # type: ignore
        document = Document(io.BytesIO(body))
    except Exception as e:
        await db.admin_upload_audit.insert_one({
            "id": str(uuid.uuid4()),
            "upload_id": upload_id,
            "admin_user_id": admin.get("sub", ""),
            "admin_email": admin.get("email", ""),
            "file_name": filename,
            "status": "failed",
            "error": f"Unreadable DOCX: {e}",
            "created_at": now_iso(),
        })
        raise HTTPException(status_code=400, detail="DOCX could not be read. Please retry with a valid Office Open XML file.")

    raw_text_result = _parse_book_template_docx(body)
    template_data, template_warnings, raw_text = raw_text_result
    metadata = _derive_docx_metadata(document, raw_text, template_data)
    checks, warnings = _validate_docx_document(document, raw_text)
    warnings.extend(template_warnings)
    _format_docx_document(document)
    formatted_buffer = io.BytesIO()
    document.save(formatted_buffer)
    storage_ref = await _store_admin_upload_artifact(upload_id, safe_filename, "validated", formatted_buffer.getvalue(), DOCX_MIME)

    book_data = {
        **template_data,
        "title": metadata["title"],
        "subtitle": metadata["subtitle"],
        "author": metadata["author"],
        "estimated_reading_time": template_data.get("estimated_reading_time") or f"{max(1, round(metadata['word_count'] / 238))} min",
        "is_published": False,
        "audiobook_enabled": False,
        "generate_audiobook": False,
    }
    if metadata["keywords"]:
        book_data["keywords"] = metadata["keywords"]

    import_id = f"docx-{upload_id[:12]}"

    if front_cover or back_cover:
        _require_expensive_job_enabled(
            "admin_cover_uploads",
            enabled=ENABLE_ADMIN_COVER_UPLOADS,
            confirm_expensive_job=True,
        )

    async def process_import_cover(file: Optional[UploadFile], kind: str) -> Optional[dict]:
        if not file:
            return None
        cover_body = await file.read()
        try:
            validate_book_cover(
                cover_body,
                file.content_type or "",
                ADMIN_MEDIA_UPLOAD_MAX_BYTES,
            )
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=f"{kind.title()} cover: {exc}")
        _ensure_cloudinary()
        try:
            from utils.content_processor import process_book_cover  # type: ignore
            return process_book_cover(cover_body, import_id, kind=kind)
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"{kind.title()} cover processing failed: {e}")

    front = await process_import_cover(front_cover, "front")
    back = await process_import_cover(back_cover, "back")
    if front:
        book_data.update({
            "cover_image_url": front["cover_url"],
            "cover_url": front["cover_url"],
            "thumbnail_url": front["thumbnail_url"],
        })
    if back:
        book_data.update({
            "back_cover_image_url": back["cover_url"],
            "back_cover_url": back["cover_url"],
            "back_cover_thumbnail_url": back["thumbnail_url"],
        })

    elapsed_ms = round((time.perf_counter() - start) * 1000, 2)
    ai_tokens = sum(len(finding.get("excerpt", "").split()) for check in checks for finding in check.get("findings", []))
    credit_usage = [
        {"task": "upload_io", "units": round(len(body) / 1024, 2), "unit_label": "KB", "credits_used": round(len(body) / (1024 * 1024) * 0.05, 4)},
        {"task": "docx_parse", "units": metadata["word_count"], "unit_label": "words", "credits_used": round(metadata["word_count"] / 1000 * 0.1, 4)},
        {"task": "validation_rules", "units": len(checks), "unit_label": "checks", "credits_used": round(len(checks) * 0.02, 4)},
        {"task": "formatting", "units": len(document.paragraphs), "unit_label": "paragraphs", "credits_used": round(len(document.paragraphs) * 0.002, 4)},
        {"task": "ai_marker_review", "units": ai_tokens, "unit_label": "tokens", "credits_used": round(ai_tokens / 1000 * 0.2, 4)},
        {"task": "compute_time", "units": elapsed_ms / 1000, "unit_label": "seconds", "credits_used": round(elapsed_ms / 1000 * 0.01, 4)},
    ]
    total_credits = round(sum(item["credits_used"] for item in credit_usage), 4)
    admin_user_id = admin.get("sub", admin.get("email", "admin"))
    session_id = getattr(request.state, "request_id", upload_id)
    credit_rows = _docx_credit_rows(admin_user_id, session_id, filename, upload_id, credit_usage)
    if credit_rows:
        await db.credit_log.insert_many(credit_rows)

    status = "failed" if any(check["severity"] == "ERROR" and check["status"] == "FAIL" for check in checks) else "passed"
    audit = {
        "id": str(uuid.uuid4()),
        "upload_id": upload_id,
        "admin_user_id": admin_user_id,
        "admin_email": admin.get("email", ""),
        "file_name": filename,
        "operation_type": "docx_validation_upload",
        "status": status,
        "word_count": metadata["word_count"],
        "chapter_count": metadata["chapter_count"],
        "credits_used": total_credits,
        "storage_ref": storage_ref,
        "created_at": now_iso(),
    }
    await db.admin_upload_audit.insert_one(audit)

    return {
        "success": status == "passed",
        "upload_id": upload_id,
        "book": book_data,
        "metadata": metadata,
        "validation_summary": {
            "title": "Validation Result – Earnalism Compliance v1.0",
            "status": status.upper(),
            "checks": checks,
            "warnings": sorted(set(warnings)),
            "formatted_file": {
                "file_name": safe_filename,
                "storage_ref": storage_ref,
            },
            "footer_note": "Validated content complies with anti-AI & copyright policies.",
        },
        "warnings": sorted(set(warnings)),
        "credit_usage": credit_usage,
        "credits_used": total_credits,
        "credit_report": {
            "user_id": admin_user_id,
            "session_id": session_id,
            "upload_id": upload_id,
        },
    }


def _validate_private_audiobook_object_key(slug: str, key: str, suffix: str) -> str:
    normalized_slug = slugify(slug, fallback="")
    normalized_key = str(key or "").strip().lstrip("/")
    expected_prefix = f"audiobooks/{normalized_slug}/"
    if (
        not normalized_slug
        or normalized_key != key.strip().lstrip("/")
        or ".." in normalized_key.split("/")
        or not normalized_key.startswith(expected_prefix)
        or not normalized_key.endswith(suffix)
    ):
        raise HTTPException(status_code=400, detail="Object key is not valid for this audiobook title")
    return normalized_key


def _b2_presigned_put_url(key: str, expires_in: int, *, audio_sha256: str = "", audio_md5: str = "") -> str:
    storage = next((store for store in _b2_storage_configs() if store.get("name") == "prod_write"), None)
    client = _b2_client(storage)
    try:
        params = {
            "Bucket": storage["bucket"],
            "Key": key,
            "ContentType": "application/octet-stream",
        }
        if audio_md5:
            params["ContentMD5"] = audio_md5
        if audio_sha256:
            params["Metadata"] = {"sha256": audio_sha256}
        return str(client.generate_presigned_url(
            "put_object",
            Params=params,
            ExpiresIn=expires_in,
            HttpMethod="PUT",
        ))
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"B2 upload signing failed: {exc}") from exc


def _safe_audiobook_assets(value: Optional[Dict[str, Any]]) -> Dict[str, str]:
    assets: Dict[str, str] = {}
    for key, raw_url in (value or {}).items():
        normalized_key = str(key or "").strip().lower()
        if normalized_key not in ALLOWED_AUDIO_ASSET_KEYS:
            continue
        url = str(raw_url or "").strip()
        if not url or len(url) > 2000:
            continue
        if not url.startswith("https://"):
            continue
        assets[normalized_key] = url
    return assets


# API schemas are imported above; this boundary remains a server compatibility shim.

def _user_public(doc: dict) -> dict:
    return {
        "id": doc["id"],
        "name": doc.get("name", ""),
        "email": doc["email"],
        "role": "user",
        "reading_seconds_balance": int(doc.get("reading_seconds_balance", 0)),
        "status": doc.get("status", "active"),
        "auth_provider": doc.get("auth_provider", "email"),
        "created_at": doc.get("created_at", now_iso()),
    }


async def _ledger_balance(user_id: str) -> int:
    rows = await db.wallet_ledger.aggregate([
        {"$match": {"user_id": user_id}},
        {"$group": {"_id": "$user_id", "credit": {"$sum": "$credit"}, "debit": {"$sum": "$debit"}}},
    ]).to_list(1)
    if not rows:
        return 0
    return int(rows[0].get("credit", 0)) - int(rows[0].get("debit", 0))


async def _flag_wallet_divergence(user_id: str, stored_balance: int) -> None:
    computed = await _ledger_balance(user_id)
    if computed == int(stored_balance or 0):
        return
    await db.wallet_integrity_alerts.insert_one({
        "id": str(uuid.uuid4()),
        "user_id": user_id,
        "stored_balance": int(stored_balance or 0),
        "ledger_balance": computed,
        "delta": int(stored_balance or 0) - computed,
        "created_at": now_iso(),
        "status": "open",
    })


async def _record_wallet_ledger(
    *,
    user_id: str,
    session_id: str = "",
    action: str,
    seconds_delta: int,
    reason: str,
    actor: str = "system",
    balance_after: Optional[int] = None,
    source_transaction_id: Optional[str] = None,
    extra: Optional[dict] = None,
    mongo_session=None,
) -> dict:
    session_options = {"session": mongo_session} if mongo_session is not None else {}
    seconds = int(seconds_delta)
    tx_type = "credit" if seconds >= 0 else ("debit" if action == "admin_adjustment" else "consume")
    if action == "admin_adjustment":
        event_type = "ADMIN_ADJUSTMENT"
    elif action in {"refund_adjustment", "refund"}:
        event_type = "REFUND_ADJUSTMENT"
    elif seconds < 0 or action in {"reading_debit", "time_debit"}:
        event_type = "TIME_DEBIT"
    else:
        event_type = "PASS_CREDIT"
    tx = {
        "id": source_transaction_id or str(uuid.uuid4()),
        "user_id": user_id,
        "type": tx_type,
        "seconds": seconds,
        "reason": reason,
        "created_at": now_iso(),
        "actor": actor,
        "session_id": session_id,
    }
    if extra:
        tx.update(extra)
    if not source_transaction_id:
        await db.wallet_transactions.insert_one(tx, **session_options)

    if balance_after is None:
        fresh = await db.users.find_one({"id": user_id}, {"_id": 0, "reading_seconds_balance": 1, "wallet_seconds": 1}, **session_options)
        balance_after = int((fresh or {}).get("reading_seconds_balance", (fresh or {}).get("wallet_seconds", 0)) or 0)

    ledger = {
        "id": str(uuid.uuid4()),
        "user_id": user_id,
        "session_id": session_id,
        "action": action,
        "event_type": event_type,
        "signed_seconds": seconds,
        "debit": max(0, -seconds),
        "credit": max(0, seconds),
        "timestamp": now_iso(),
        "reason": reason,
        "actor": actor,
        "creating_service": "earnalism-api",
        "balance_after": int(balance_after or 0),
        "source_transaction_id": tx["id"],
        "idempotency_key": f"wallet:{tx['id']}",
    }
    if extra:
        ledger["metadata"] = {k: str(v)[:240] for k, v in extra.items()}
    await db.wallet_ledger.update_one(
        {"source_transaction_id": tx["id"]},
        {"$setOnInsert": ledger},
        upsert=True,
        **session_options,
    )
    if mongo_session is None:
        await _flag_wallet_divergence(user_id, int(balance_after or 0))
        await _invalidate_user_cache(user_id)
        await _set_user_wallet_cache(user_id, int(balance_after or 0))
    return tx


async def _migrate_wallet_transactions_to_ledger() -> None:
    rows = await db.wallet_transactions.find({}, {"_id": 0}).sort("created_at", 1).to_list(10000)
    running: Dict[str, int] = {}
    for tx in rows:
        tx_id = tx.get("id")
        if not tx_id:
            continue
        user_id = tx.get("user_id")
        if not user_id:
            continue
        seconds = int(tx.get("seconds", 0) or 0)
        action = str(tx.get("type") or "wallet_adjustment")
        if action == "admin_adjustment":
            event_type = "ADMIN_ADJUSTMENT"
        elif action in {"refund_adjustment", "refund"}:
            event_type = "REFUND_ADJUSTMENT"
        elif seconds < 0 or action in {"reading_debit", "time_debit", "consume"}:
            event_type = "TIME_DEBIT"
        else:
            event_type = "PASS_CREDIT"
        running[user_id] = running.get(user_id, 0) + seconds
        await db.wallet_ledger.update_one(
            {"source_transaction_id": tx_id},
            {
                "$setOnInsert": {
                    "id": str(uuid.uuid4()),
                    "user_id": user_id,
                    "session_id": tx.get("session_id", ""),
                    "action": action,
                    "event_type": event_type,
                    "signed_seconds": seconds,
                    "debit": max(0, -seconds),
                    "credit": max(0, seconds),
                    "timestamp": tx.get("created_at", now_iso()),
                    "reason": tx.get("reason", ""),
                    "actor": tx.get("actor", "system"),
                    "creating_service": "earnalism-api",
                    "balance_after": running[user_id],
                    "source_transaction_id": tx_id,
                    "idempotency_key": f"wallet:{tx_id}",
                    "migrated": True,
                }
            },
            upsert=True,
        )


REFUND_DUPLICATE_PULSE_SECONDS = 10


def _wallet_refund_candidate_id(user_id: str, tx_id: str, issue: str, refundable_seconds: int) -> str:
    raw = f"{user_id}:{tx_id}:{issue}:{int(refundable_seconds)}"
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:24]


def _wallet_refund_candidates(transactions: List[dict], refunded_candidate_ids: Optional[set[str]] = None) -> List[dict]:
    """Find high-confidence reader billing candidates that are safe to refund.

    The rules intentionally stay conservative: a single reader pulse should
    never consume more than HEARTBEAT_TICK_SECONDS, and duplicate pulses from
    the same session within a few seconds are treated as retry/concurrency
    artifacts. Ambiguous activity is left out for manual admin adjustment.
    """
    refunded = refunded_candidate_ids or set()
    rows = sorted(
        (tx for tx in transactions if tx.get("type") == "consume" and int(tx.get("seconds", 0) or 0) < 0),
        key=lambda tx: _as_utc_dt(tx.get("created_at")) or datetime.min.replace(tzinfo=timezone.utc),
    )
    candidates: List[dict] = []
    previous_by_session: Dict[str, dict] = {}
    for tx in rows:
        tx_id = tx.get("id") or ""
        user_id = tx.get("user_id") or ""
        session_id = tx.get("session_id") or ""
        charged = abs(int(tx.get("seconds", 0) or 0))
        if not tx_id or not user_id or charged <= 0:
            continue

        issue = ""
        refundable = 0
        evidence = ""
        confidence = "high"

        if charged > HEARTBEAT_TICK_SECONDS:
            issue = "stale_gap_overcharge"
            refundable = charged - HEARTBEAT_TICK_SECONDS
            evidence = (
                f"Single debit consumed {charged}s. The protected reader policy caps a visible, active pulse "
                f"at {HEARTBEAT_TICK_SECONDS}s, so only one pulse is retained."
            )
        elif session_id:
            current_at = _as_utc_dt(tx.get("created_at"))
            previous = previous_by_session.get(session_id)
            previous_at = _as_utc_dt((previous or {}).get("created_at"))
            if current_at and previous_at:
                gap = max(0, int((current_at - previous_at).total_seconds()))
                if gap <= REFUND_DUPLICATE_PULSE_SECONDS:
                    issue = "duplicate_pulse"
                    refundable = min(charged, HEARTBEAT_TICK_SECONDS)
                    evidence = (
                        f"Two debits in the same reading session landed {gap}s apart. Reader pulses should "
                        f"not settle that close together."
                    )

        if session_id:
            previous_by_session[session_id] = tx

        if refundable <= 0 or not issue:
            continue

        candidate_id = _wallet_refund_candidate_id(user_id, tx_id, issue, refundable)
        if candidate_id in refunded:
            continue
        candidates.append({
            "candidate_id": candidate_id,
            "source_transaction_id": tx_id,
            "session_id": session_id,
            "created_at": tx.get("created_at", ""),
            "charged_seconds": charged,
            "refundable_seconds": refundable,
            "issue": issue,
            "reason": tx.get("reason", ""),
            "evidence": evidence,
            "confidence": confidence,
        })
    return candidates


def _free_preview_chapter_ids(book: dict) -> set[str]:
    """Return legacy preview ids only while canonical page enforcement is active."""
    if not READING_PASS_V2_ENABLED:
        return set()
    return set(explicit_preview_chapter_ids(book))


def _is_free_preview_chapter(book: dict, chapter_id: Optional[str]) -> bool:
    if not chapter_id:
        return False
    return chapter_id in _free_preview_chapter_ids(book)


def _strip_paid_chapter_content(book: dict) -> dict:
    """Return a shallow copy of `book` with non-preview chapter `content`
    blanked. Explicit preview chapters keep content; every other chapter is
    metadata-only. Used for PUBLIC `/api/books/*` endpoints so chapter
    bodies are never leaked to guests via the catalog API.
    """
    if not book:
        return book
    chapters = book.get("chapters") or []
    if not chapters:
        out = dict(book)
        out.pop("rights_metadata", None)
        return out
    preview_ids = _free_preview_chapter_ids(book)
    masked = []
    for c in chapters:
        c2 = dict(c)
        if c.get("id") not in preview_ids:
            c2["content"] = ""
        masked.append(c2)
    out = dict(book)
    out["chapters"] = masked
    out.pop("rights_metadata", None)
    return out


def _strip_all_chapter_content(book: dict) -> dict:
    if not book:
        return book
    chapters = book.get("chapters") or []
    if not chapters:
        out = dict(book)
        out.pop("rights_metadata", None)
        return out
    out = dict(book)
    out["chapters"] = [{**c, "content": ""} for c in chapters]
    out.pop("rights_metadata", None)
    return out


# ---------- App ----------
async def initialize_database_indexes() -> None:
    await db.users.create_index("email", unique=True)
    await db.users.create_index("id", sparse=True)
    await db.users.create_index("mobile", sparse=True)
    await db.users.create_index([("role", 1), ("status", 1), ("created_at", -1)])

    await db.books.create_index("slug", unique=True)
    await db.books.create_index([("slug", 1), ("is_published", 1)])
    await db.books.create_index([("is_published", 1), ("created_at", -1)])
    await db.books.create_index([("category_slug", 1), ("is_published", 1), ("created_at", -1)])
    await db.books.create_index([("rights_metadata.verification_status", 1), ("rights_metadata.rights_tier", 1)])
    await db.books.create_index([("rights_metadata.publication_region", 1), ("is_published", 1)])

    await db.categories.create_index("slug", unique=True)
    await db.categories.create_index([("order", 1), ("slug", 1)])

    await db.blog_posts.create_index("slug", unique=True)
    await db.blog_posts.create_index([("is_published", 1), ("created_at", -1)])

    await db.newsletter.create_index("email", unique=True)
    await db.newsletter.create_index([("created_at", -1)])

    await db.contacts.create_index([("status", 1), ("created_at", -1)])
    await db.contacts.create_index([("created_at", -1)])

    await db.settings.create_index("key", unique=True)

    await db.wallet_transactions.create_index([("user_id", 1), ("created_at", -1)])
    await db.wallet_transactions.create_index([("user_id", 1), ("created_at", -1), ("id", -1)])

    await db.wallet_ledger.create_index([("user_id", 1), ("timestamp", -1)])
    await db.wallet_ledger.create_index([("session_id", 1), ("timestamp", -1)])
    await db.wallet_ledger.create_index(
        "source_transaction_id",
        unique=True,
        partialFilterExpression={"source_transaction_id": {"$type": "string"}},
    )
    await db.wallet_ledger.create_index(
        "idempotency_key",
        unique=True,
        partialFilterExpression={"idempotency_key": {"$type": "string"}},
    )
    await db.wallet_integrity_alerts.create_index([("user_id", 1), ("created_at", -1)])
    await db.wallet_refunds.create_index("candidate_id", unique=True)
    await db.wallet_refunds.create_index([("user_id", 1), ("created_at", -1)])
    await db.wallet_refunds.create_index([("status", 1), ("created_at", -1)])

    await db.credit_log.create_index([("user_id", 1), ("timestamp", -1)])
    await db.credit_log.create_index([("upload_id", 1), ("timestamp", -1)])
    await db.admin_upload_audit.create_index([("admin_user_id", 1), ("created_at", -1)])
    await initialize_evidence_indexes(db)

    await db.user_sessions.create_index("id", unique=True)
    await db.user_sessions.create_index([("user_id", 1), ("status", 1), ("created_at", -1)])
    await db.user_sessions.create_index(
        "refresh_token_hash",
        unique=True,
        partialFilterExpression={"refresh_token_hash": {"$type": "string"}},
    )

    await db.reading_sessions.create_index("id", sparse=True)
    await db.reading_sessions.create_index([("user_id", 1), ("started_at", -1)])
    await db.reading_sessions.create_index([("user_id", 1), ("status", 1), ("started_at", -1)])
    await db.reading_sessions.create_index("status")

    # Reading Pass v2 uses database uniqueness as its cross-instance lock.
    await db.reader_content_segments.create_index(
        [("book_slug", 1), ("page_index", 1), ("segmentation_version", 1)],
        unique=True,
    )
    await db.reader_content_segments.create_index([("book_slug", 1), ("chapter_order", 1), ("page_index", 1)])
    await db.reader_segment_manifests.create_index(
        [("book_slug", 1), ("segmentation_version", 1)], unique=True
    )
    await db.reader_segment_manifests.create_index(
        "book_slug", unique=True, partialFilterExpression={"status": "active"}
    )
    # The active pointer and operation log are the authority for a versioned
    # promotion.  The indexes turn the compare-and-set protocol below into a
    # cross-process invariant rather than a best-effort application lock.
    await db.reader_segment_activation_state.create_index("book_slug", unique=True)
    await db.reader_segment_activation_operations.create_index("operation_id", unique=True)
    await db.reading_pass_text_revocation_operations.create_index("operation_id", unique=True)
    await db.reading_pass_sessions.create_index("id", unique=True)
    await db.reading_pass_sessions.create_index(
        "active_lock",
        unique=True,
        partialFilterExpression={"active_lock": {"$type": "string"}},
    )
    await db.reading_pass_sessions.create_index([("lease_expires_at", 1), ("status", 1)])
    await db.reading_pass_heartbeats.create_index([("session_id", 1), ("idempotency_key", 1)], unique=True)
    await db.reading_pass_heartbeats.create_index([("session_id", 1), ("sequence", 1)], unique=True)
    await db.reading_pass_devices.create_index([("user_id", 1), ("device_id", 1)], unique=True)
    await db.reading_pass_positions.create_index(
        [("user_id", 1), ("content_type", 1), ("content_id", 1)],
        unique=True,
    )
    await db.audiobook_previews.create_index([("book_slug", 1), ("version", 1)], unique=True)
    await db.audiobook_previews.create_index(
        "book_slug", unique=True, partialFilterExpression={"status": "active"}
    )
    await db.reading_pass_audit.create_index([("event", 1), ("created_at", -1)])
    await db.reading_pass_audit.create_index([("user_id", 1), ("created_at", -1)])

    await db.topup_intents.create_index("id", sparse=True)
    await db.topup_intents.create_index(
        "razorpay_order_id",
        unique=True,
        partialFilterExpression={"razorpay_order_id": {"$type": "string"}},
    )
    await db.topup_intents.create_index(
        "razorpay_payment_id",
        unique=True,
        partialFilterExpression={"razorpay_payment_id": {"$type": "string"}},
    )
    await db.topup_intents.create_index([("user_id", 1), ("created_at", -1)])
    await db.topup_intents.create_index([("status", 1), ("created_at", -1)])
    await db.topup_intents.create_index("status")

    await db.payment_webhook_events.create_index("event_id", unique=True, sparse=True)
    await db.payment_webhook_events.create_index([("created_at", -1)])

    await db.analytics_events.create_index([("event", 1), ("created_at", -1)])
    await db.analytics_events.create_index([("route", 1), ("created_at", -1)])
    await db.analytics_events.create_index([("anonymous_session_id", 1), ("created_at", -1)])
    await db.analytics_events.create_index([("event_id", 1)], unique=True, sparse=True)

    await db.reader_security_events.create_index([("event_type", 1), ("created_at", -1)])
    await db.reader_security_events.create_index([("session_id", 1), ("created_at", -1)])
    await db.reader_security_events.create_index([("user_id", 1), ("created_at", -1)])
    await db.credential_rotation_operations.create_index("operation_id", unique=True)
    await db.credential_rotation_operations.create_index([("user_id", 1), ("state", 1), ("created_at", -1)])
    await db.reader_experience_events.create_index([("event", 1), ("created_at", -1)])
    await db.reader_experience_events.create_index([("book_slug", 1), ("chapter_id", 1), ("created_at", -1)])

    await db.reader_completions.create_index([("user_id", 1), ("completed_on", -1)])
    await db.reader_completions.create_index(
        [("user_id", 1), ("book_slug", 1), ("chapter_id", 1), ("completed_on", 1)],
        unique=True,
    )

    await db.reward_claims.create_index([("user_id", 1), ("reward_key", 1)], unique=True)


def _mark_shutdown_draining() -> None:
    _shutdown_state["draining"] = True
    logger.warning(
        "SIGTERM received; marking replica as draining with %s in-flight request(s).",
        _shutdown_state.get("inflight", 0),
    )


def _install_sigterm_drain_marker() -> None:
    previous_handler = signal.getsignal(signal.SIGTERM)

    def _handle_sigterm(signum, frame):
        _mark_shutdown_draining()
        if callable(previous_handler):
            previous_handler(signum, frame)
        elif previous_handler == signal.SIG_DFL:
            raise KeyboardInterrupt

    signal.signal(signal.SIGTERM, _handle_sigterm)


async def _run_startup_database_maintenance_once() -> None:
    await initialize_database_indexes()
    await _migrate_wallet_transactions_to_ledger()

    # admin (seed only if absent; do NOT overwrite password so admin can change it via UI)
    existing = await db.users.find_one({"email": ADMIN_EMAIL.lower()})
    if not existing:
        if not ADMIN_PASSWORD:
            raise RuntimeError("ADMIN_PASSWORD is required to seed the initial admin user")
        await db.users.insert_one({
            "id": str(uuid.uuid4()),
            "email": ADMIN_EMAIL.lower(),
            "password_hash": hash_password(ADMIN_PASSWORD),
            "name": "Admin",
            "role": "admin",
            "created_at": now_iso(),
        })
        logger.info("Seeded admin user")

    # Optional non-production seed reader (idempotent; disabled unless explicitly enabled).
    test_user_email = SEED_TEST_READER_EMAIL.lower()
    if SEED_TEST_READER and not await db.users.find_one({"email": test_user_email}):
        if not SEED_TEST_READER_PASSWORD:
            raise RuntimeError("SEED_TEST_READER_PASSWORD is required when SEED_TEST_READER=true")
        await db.users.insert_one({
            "id": str(uuid.uuid4()),
            "email": test_user_email,
            "password_hash": hash_password(SEED_TEST_READER_PASSWORD),
            "name": "Sample Reader",
            "role": "user",
            "auth_provider": "email",
            "reading_seconds_balance": 0,
            "status": "active",
            "created_at": now_iso(),
        })
        logger.info("Seeded sample reader user")

    # Backfill new fields on legacy user documents (role=user)
    await db.users.update_many(
        {
            "role": "user",
            "reading_seconds_balance": {"$exists": False},
            "wallet_seconds": {"$type": "number"},
        },
        [{
            "$set": {
                "reading_seconds_balance": {
                    "$max": [
                        0,
                        {
                            "$convert": {
                                "input": "$wallet_seconds",
                                "to": "long",
                                "onError": 0,
                                "onNull": 0,
                            }
                        },
                    ]
                }
            }
        }],
    )
    await db.users.update_many(
        {"role": "user", "reading_seconds_balance": {"$exists": False}},
        {"$set": {"reading_seconds_balance": 0}},
    )
    await db.users.update_many(
        {"role": "user", "wallet_seconds": {"$exists": False}},
        [{"$set": {"wallet_seconds": "$reading_seconds_balance"}}],
    )
    await db.users.update_many(
        {"role": "user", "status": {"$exists": False}},
        {"$set": {"status": "active"}},
    )
    await db.users.update_many(
        {"role": "user", "auth_provider": {"$exists": False}},
        {"$set": {"auth_provider": "email"}},
    )

    # Canonical shelf taxonomy. Keep older imported/admin book records attached
    # to their closest current shelf before refreshing category documents.
    for old_slug, new_slug in LEGACY_CATEGORY_SLUG_MAP.items():
        await db.books.update_many(
            {"category_slug": old_slug},
            {"$set": {"category_slug": new_slug}},
        )
    await db.books.update_many(
        {"$or": [
            {"category_slug": {"$exists": False}},
            {"category_slug": ""},
            {"category_slug": {"$nin": list(CANONICAL_CATEGORY_SLUGS)}},
        ]},
        {"$set": {"category_slug": DEFAULT_CATEGORY_SLUG}},
    )
    await db.categories.delete_many({"slug": {"$nin": list(CANONICAL_CATEGORY_SLUGS)}})
    for c in SEED_CATEGORIES:
        await db.categories.update_one(
            {"slug": c["slug"]},
            {"$set": c, "$setOnInsert": {"id": str(uuid.uuid4())}},
            upsert=True,
        )

    # Retired sample books used to be seeded on startup, which made them
    # reappear after admins deleted them. Keep them removed permanently.
    retired_result = await db.books.delete_many({"slug": {"$in": list(RETIRED_SEED_BOOK_SLUGS)}})
    if retired_result.deleted_count:
        logger.info("Removed %s retired seed book(s)", retired_result.deleted_count)
    await db.settings.update_one(
        {"key": "featured_book", "book_slug": {"$in": list(RETIRED_SEED_BOOK_SLUGS)}},
        {"$unset": {"book_slug": ""}},
    )

    # featured setting
    await db.settings.update_one(
        {"key": "featured_book"},
        {"$setOnInsert": {"key": "featured_book"}},
        upsert=True,
    )

    # blog posts
    for p in SEED_POSTS:
        if not await db.blog_posts.find_one({"slug": p["slug"]}):
            post = BlogPost(**p)
            await db.blog_posts.insert_one(post.model_dump())

    # social settings (seed empty config so GET /api/settings/social always works)
    await db.settings.update_one(
        {"key": "social"},
        {"$setOnInsert": {"key": "social", "instagram": "", "facebook": "", "youtube": "", "linkedin": "", "twitter": ""}},
        upsert=True,
    )

    # brand settings (logo + OG image; seeded empty so the public endpoint always works)
    await db.settings.update_one(
        {"key": "brand"},
        {"$setOnInsert": {"key": "brand", "logo_url": "", "og_image_url": ""}},
        upsert=True,
    )

    # backfill contact.status for older entries that didn't have the field
    await db.contacts.update_many({"status": {"$exists": False}}, {"$set": {"status": "new"}})

    # backfill digital-library fields on any pre-existing books
    await db.books.update_many(
        {"author": {"$exists": False}},
        {"$set": {"author": "The Earnalism"}},
    )
    await db.books.update_many(
        {"estimated_reading_time": {"$exists": False}},
        {"$set": {"estimated_reading_time": ""}},
    )
    await db.books.update_many(
        {"chapters": {"$exists": False}},
        {"$set": {"chapters": []}},
    )
    # Draft-safe by default: only explicit controlled-launch slugs inherit
    # legacy live status when older rows are missing is_published.
    await db.books.update_many(
        {
            "is_published": {"$exists": False},
            "slug": {"$in": list(CONTROLLED_LIVE_BOOK_SLUGS)},
        },
        {"$set": {"is_published": True}},
    )
    await db.books.update_many(
        {
            "is_published": {"$exists": False},
            "slug": {"$nin": list(CONTROLLED_LIVE_BOOK_SLUGS)},
        },
        {"$set": {"is_published": False}},
    )

    logger.info("Startup seeding complete")


async def _run_startup_database_maintenance_with_retry() -> None:
    delay = 1.0
    for attempt in range(1, STARTUP_DB_MAINTENANCE_ATTEMPTS + 1):
        try:
            await _run_startup_database_maintenance_once()
            return
        except (AutoReconnect, ServerSelectionTimeoutError) as exc:
            if attempt >= STARTUP_DB_MAINTENANCE_ATTEMPTS:
                logger.exception("Startup database maintenance failed after %s attempt(s).", attempt)
                raise
            logger.warning(
                "Startup database maintenance attempt %s/%s hit a transient Mongo error: %s. Retrying in %.1fs.",
                attempt,
                STARTUP_DB_MAINTENANCE_ATTEMPTS,
                exc,
                delay,
            )
            await asyncio.sleep(delay)
            delay = min(delay * 2, 8.0)


async def _release_startup_maintenance_lock(lock_key: str, token: str) -> None:
    try:
        # Compare and delete atomically: a lock may expire and be acquired by
        # another replica between separate GET/DELETE commands.
        await _redis_client.eval(
            "if redis.call('GET', KEYS[1]) == ARGV[1] then return redis.call('DEL', KEYS[1]) else return 0 end",
            1, lock_key, token,
        )
    except Exception:
        logger.warning("Failed to release startup maintenance lock cleanly.", exc_info=True)


async def _run_startup_database_maintenance() -> None:
    if _acceptance_release_containment():
        return
    if not _redis_state_enabled():
        await _run_startup_database_maintenance_with_retry()
        return

    lock_key = _redis_key("startup-maintenance", STARTUP_MAINTENANCE_VERSION, "lock")
    done_key = _redis_key("startup-maintenance", STARTUP_MAINTENANCE_VERSION, "done")
    if await _redis_client.get(done_key):
        logger.info("Startup database maintenance already completed for %s.", STARTUP_MAINTENANCE_VERSION)
        return

    token = str(uuid.uuid4())
    deadline = time.monotonic() + STARTUP_MAINTENANCE_WAIT_SECONDS
    while True:
        acquired = await _redis_client.set(
            lock_key,
            token,
            ex=STARTUP_MAINTENANCE_LOCK_SECONDS,
            nx=True,
        )
        if acquired:
            logger.info("Acquired startup database maintenance lock.")
            try:
                await _run_startup_database_maintenance_with_retry()
                await _redis_client.setex(done_key, STARTUP_MAINTENANCE_DONE_TTL_SECONDS, now_iso())
            finally:
                await _release_startup_maintenance_lock(lock_key, token)
            return

        if await _redis_client.get(done_key):
            logger.info("Startup database maintenance completed by another replica.")
            return
        if time.monotonic() >= deadline:
            logger.warning(
                "Startup database maintenance lock is still held after %ss; starting replica without rerunning maintenance.",
                STARTUP_MAINTENANCE_WAIT_SECONDS,
            )
            return
        await asyncio.sleep(1)


def _acceptance_release_containment() -> bool:
    try:
        from reader_acceptance_operator import containment_enabled
    except ImportError:
        from backend.reader_acceptance_operator import containment_enabled
    return containment_enabled()


async def _verify_startup_data_before_writes() -> None:
    # Mandatory for this guarded backend: no missing-policy bypass. Configure only
    # after independently verifying the intended dataset and replacement principal.
    try:
        from startup_data_guard import POLICY_ENV, verify_startup_data
    except ImportError:
        from backend.startup_data_guard import POLICY_ENV, verify_startup_data
    try:
        await verify_startup_data(client, db, os.environ.get(POLICY_ENV))
    except BaseException:
        client.close()
        raise


@asynccontextmanager
async def lifespan(_app: FastAPI):
    # ----- startup -----
    await _verify_startup_data_before_writes()
    try:
        _initialize_reading_pass_scoped_admission()
    except BaseException:
        # Initialization is synchronous: no admitted request work exists yet.
        client.close()
        raise
    acceptance_contained = _acceptance_release_containment()
    _install_sigterm_drain_marker()
    _log_cost_control_startup()
    await initialize_replica_state_backends()
    if ENABLE_STARTUP_DB_MAINTENANCE and not acceptance_contained:
        await _run_startup_database_maintenance()
    else:
        logger.info("Startup database maintenance suppressed (acceptance_containment=%s).", acceptance_contained)
    _schedule_home_surface_warmup()
    approved_reader_task = None if acceptance_contained else asyncio.create_task(_initialize_authorized_reader_release())
    invoice_delivery_task = None

    try:
        # Explicit transactional-mail authority is separate from Reader
        # publication/general-maintenance containment. Never lift those gates.
        if PURCHASE_INVOICE_CONFIG is not None:
            await purchase_invoice_email.prepare_outbox(db)
            invoice_delivery_task = asyncio.create_task(purchase_invoice_email.delivery_loop(db, PURCHASE_INVOICE_CONFIG))
        yield
    finally:
        # ----- shutdown -----
        _mark_shutdown_draining()
        if invoice_delivery_task is not None:
            invoice_delivery_task.cancel()
            try:
                await invoice_delivery_task
            except asyncio.CancelledError:
                pass
        if approved_reader_task is not None:
            approved_reader_task.cancel()
            try:
                await approved_reader_task
            except asyncio.CancelledError:
                pass
        drain_deadline = time.monotonic() + 15
        while int(_shutdown_state.get("inflight", 0)) > 0 and time.monotonic() < drain_deadline:
            await asyncio.sleep(0.1)
        # Share the original fifteen-second drain budget; fail closed.
        await _drain_reading_pass_scoped_admission(drain_deadline)
        await close_replica_state_backends()
        client.close()


app = FastAPI(
    title="The Earnalism API",
    lifespan=lifespan,
    default_response_class=UTF8JSONResponse,
    docs_url=None if ENVIRONMENT == "production" else "/docs",
    redoc_url=None if ENVIRONMENT == "production" else "/redoc",
)


try:
    from commerce_territory import COMMERCE_ORDER_PATH, commerce_territory_verdict
except ImportError:
    from backend.commerce_territory import COMMERCE_ORDER_PATH, commerce_territory_verdict


# Earlier registration makes this deny-only guard inner to country/hardening.
@app.middleware("http")
async def enforce_reading_pass_admission_binding(request: Request, call_next):
    if (READING_PASS_SCOPED_ADMISSION_ENABLED and request.method == "POST"
            and request.url.path == "/api/reading-pass/leases/renew"):
        try:
            _reading_pass_renewal_engine()
        except HTTPException as exc:
            return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})
    return await call_next(request)


@app.middleware("http")
async def enforce_public_release_country(request: Request, call_next):
    """Protect production Reader traffic after a public release opens.

    Only the production service requires the Vercel proxy's short-lived HMAC
    assertion.  The isolated UAT environment has no public route or production
    data, so retaining its direct in-process API contract does not broaden the
    production surface. The assertion authenticates the proxy and binds its
    observed country to the title-specific rights decision.
    """
    if ENVIRONMENT == "production" and request.method == "POST" and request.url.path == COMMERCE_ORDER_PATH:
        commerce = commerce_territory_verdict(
            request.headers, method=request.method, path=request.url.path,
            secret=os.getenv("EARNALISM_RELEASE_PROXY_SECRET", ""),
        )
        if not commerce.allowed:
            status = 503 if commerce.code == "RELEASE_PROXY_CONFIGURATION_REQUIRED" else 451
            return JSONResponse(status_code=status, content={"detail": {"code": commerce.code}}, headers={"Cache-Control": "no-store"})
    if (
        ENVIRONMENT == "production"
        and PUBLIC_READER_EXPOSURE_ENABLED
        and (_is_release_proxy_protected_path(request.url.path) or request.url.path in RELEASE_PROXY_FREE_SESSION_PATHS)
    ):
        verdict = _release_proxy_access_verdict(request)
        if not verdict.allowed:
            status = 503 if verdict.code == "RELEASE_PROXY_CONFIGURATION_REQUIRED" else 451
            return JSONResponse(status_code=status, content={"detail": {"code": verdict.code}})
        if request.url.path in RELEASE_PROXY_FREE_SESSION_PATHS and verdict.country != "IN":
            return JSONResponse(status_code=451, content={"detail": {"code": "RELEASE_RIGHTS_DENIED"}})
        rights_verdict = _release_rights_verdict(request, country=verdict.country) if _is_release_proxy_protected_path(request.url.path) else DecisionGateVerdict(True, ())
        if should_deny_runtime_action(rights_verdict, strict_enforcement_enabled=True):
            # Do not disclose title, evidence, or decision-reason details to a
            # public caller. A missing or changed accepted record is a hold.
            return JSONResponse(status_code=451, content={"detail": {"code": "RELEASE_RIGHTS_DENIED"}})
    return await call_next(request)
if os.environ.get("JUDOSCALE_URL", "").strip():
    try:
        from judoscale.asgi.middleware import FastAPIRequestQueueTimeMiddleware  # type: ignore
    except Exception as exc:
        raise RuntimeError("JUDOSCALE_URL is set but Judoscale ASGI middleware is unavailable.") from exc
    app.add_middleware(FastAPIRequestQueueTimeMiddleware)
    logger.info("Judoscale FastAPI request queue middleware enabled.")
api = APIRouter(prefix="/api")


class CatalogueEvidenceResponseIn(BaseModel):
    decision_id: str = Field(min_length=1, max_length=160)
    idempotency_key: str = Field(min_length=1, max_length=160)
    edition_id: str = Field(min_length=1, max_length=200)
    source_sha256: str = Field(min_length=64, max_length=64)
    package_sha256: str = Field(min_length=64, max_length=64)
    authority_id: str = Field(min_length=1, max_length=200)
    authorized_scope: str = Field(min_length=1, max_length=80)
    decision: str = Field(min_length=1, max_length=40)
    evidence: Dict[str, Any]
    supersedes_decision_id: Optional[str] = Field(default=None, max_length=160)


@api.post("/admin/catalogue/evidence-responses")
@_public_metadata_mutation(preserve_existing_control=True, failure_detail="EVIDENCE_STORAGE_UNAVAILABLE")
async def admin_ingest_catalogue_evidence(payload: CatalogueEvidenceResponseIn, admin=Depends(require_admin)):
    try:
        editions = await db.books.find(
            {"$or": [{"edition_id": payload.edition_id}, {"slug": payload.edition_id}, {"id": payload.edition_id}]},
        ).limit(2).to_list(2)
        if len(editions) != 1:
            raise HTTPException(status_code=409, detail="UNKNOWN_OR_MISMATCHED_EDITION")
        edition = editions[0]
        return await ingest_response(db=db, payload=payload.model_dump(exclude_none=True), edition=edition, actor=f"admin:{admin.get('email', '')}")
    except EvidenceResponseError as exc:
        status = 409 if exc.code in {"STALE_OR_MISMATCHED_PACKAGE_HASH", "UNKNOWN_OR_MISMATCHED_EDITION", "IDEMPOTENCY_CONFLICT", "CONFLICTING_DECISION", "INVALID_SUPERSESSION"} else 422
        raise HTTPException(status_code=status, detail=exc.code)
    except PyMongoError:
        raise HTTPException(status_code=503, detail="EVIDENCE_STORAGE_UNAVAILABLE")


# Private ChatGPT/Codex task bridge.  The bridge is deliberately separate from
# admin authentication and exposes only an allow-listed task vocabulary.
class AutomationTaskCreate(BaseModel):
    request_id: str = Field(min_length=8, max_length=160)
    task_type: str = Field(min_length=1, max_length=80)
    brief: str = Field(min_length=1, max_length=4000)
    acceptance: List[str] = Field(default_factory=list, max_length=30)


class AutomationTaskInstruction(BaseModel):
    generation: int = Field(ge=1)
    instruction: str = Field(min_length=1, max_length=4000)


class AutomationTaskResult(BaseModel):
    tested_revision: str = Field(min_length=7, max_length=64)
    generation: int = Field(ge=1)
    attempt: int = Field(ge=1)
    event_id: str = Field(min_length=1, max_length=160)
    decision: str = Field(min_length=1, max_length=80)
    result: Dict[str, Any] = Field(default_factory=dict)


AUTOMATION_ALLOWED_TASKS = {"reader-benchmark", "bridge-fixture", "catalogue-processing", "codex-implementation-fixture", "codex-implementation"}
AUTOMATION_TERMINAL_STATES = {"DONE", "FAILED", "WAITING_DEPENDENCY", "WAITING_OWNER", "PAUSED"}


def _automation_token_from_request(request: Request, *, callback: bool = False) -> str:
    authorization = request.headers.get("authorization", "")
    scheme, _, value = authorization.partition(" ")
    configured = os.environ.get("EARNALISM_AUTOMATION_CALLBACK_TOKEN" if callback else "EARNALISM_AUTOMATION_CLIENT_TOKEN", "")
    if scheme.lower() != "bearer" or not configured or not secrets.compare_digest(value, configured):
        raise HTTPException(status_code=401, detail="Automation authentication required")
    return configured


async def _dispatch_automation_worker(task_id: str, candidate_head: str, attempt: int, generation: int = 1, correction_context: str = "") -> None:
    token = os.environ.get("EARNALISM_AUTOMATION_GITHUB_TOKEN", "")
    repository = os.environ.get("EARNALISM_AUTOMATION_GITHUB_REPOSITORY", "")
    workflow = os.environ.get("EARNALISM_AUTOMATION_WORKFLOW", "earnalism-autonomy-worker.yml")
    if not token or not repository:
        await db.automation_tasks.update_one(
            {"task_id": task_id, "state": "READY"},
            {"$set": {"state": "WAITING_DEPENDENCY", "waiting_reason": "executor credentials are not configured", "updated_at": now_iso()}},
        )
        return
    task = await db.automation_tasks.find_one({"task_id": task_id}, {"_id": 0, "task_type": 1, "brief": 1, "acceptance": 1})
    task_type = (task or {}).get("task_type", "bridge-fixture")
    payload = _json.dumps({"ref": "main", "inputs": {"task_id": task_id, "task_type": task_type, "candidate_sha": candidate_head, "generation": str(generation), "attempt": str(attempt), "correction_context": correction_context[:3000], "brief": (task or {}).get("brief", "")[:4000], "acceptance": _json.dumps((task or {}).get("acceptance", []))[:4000]}}).encode()
    url = f"https://api.github.com/repos/{repository}/actions/workflows/{workflow}/dispatches"
    def send() -> None:
        request = UrlRequest(url, data=payload, method="POST", headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json", "Content-Type": "application/json"})
        with urlopen(request, timeout=15):
            return
    try:
        await asyncio.to_thread(send)
        await db.automation_tasks.update_one({"task_id": task_id, "state": "READY"}, {"$set": {"state": "RUNNING", "updated_at": now_iso(), "executor": "github-actions"}})
    except HTTPError as exc:
        try:
            body = exc.read(2048).decode("utf-8", errors="replace")
        except Exception:
            body = ""
        body = re.sub(r"(?i)(bearer|token|secret|authorization)\s*[:=]\s*[^,\s}]+", r"\1: [redacted]", body)
        details = {"http_status": exc.code, "github_message": body or "[empty response body]", "workflow": workflow, "ref": "main", "endpoint": url}
        logger.warning("Automation worker dispatch failed: %s", details)
        await db.automation_tasks.update_one({"task_id": task_id, "state": "READY"}, {"$set": {"state": "WAITING_DEPENDENCY", "waiting_reason": "executor dispatch failed", "executor_error": details, "updated_at": now_iso()}})
    except Exception as exc:
        logger.warning("Automation worker dispatch failed: %s", type(exc).__name__)
        await db.automation_tasks.update_one({"task_id": task_id, "state": "READY"}, {"$set": {"state": "WAITING_DEPENDENCY", "waiting_reason": "executor dispatch failed", "executor_error": {"error_type": type(exc).__name__, "workflow": workflow, "ref": "main", "endpoint": url}, "updated_at": now_iso()}})


@api.post("/automation/tasks")
async def automation_create_task(payload: AutomationTaskCreate, request: Request):
    _automation_token_from_request(request)
    if payload.task_type not in AUTOMATION_ALLOWED_TASKS:
        raise HTTPException(status_code=400, detail="Task type is not approved for automation")
    now = now_iso()
    existing = await db.automation_tasks.find_one({"request_id": payload.request_id}, {"_id": 0})
    if existing:
        return {"task_id": existing["task_id"], "state": existing["state"], "generation": existing.get("generation", 1), "duplicate": True}
    candidate_head = os.environ.get("EARNALISM_AUTOMATION_CANDIDATE_HEAD", "main")
    if not re.fullmatch(r"[0-9a-f]{40}", candidate_head):
        raise HTTPException(status_code=503, detail="Approved candidate SHA is not configured")
    task = {"task_id": str(uuid.uuid4()), "owner_id": os.environ.get("EARNALISM_AUTOMATION_OWNER_ID", "private-owner"), "request_id": payload.request_id, "task_type": payload.task_type, "brief": payload.brief, "acceptance": payload.acceptance, "candidate_sha": candidate_head, "state": "READY", "generation": 1, "attempt": 1, "created_at": now, "updated_at": now}
    await db.automation_tasks.insert_one(task)
    asyncio.create_task(_dispatch_automation_worker(task["task_id"], candidate_head, 1, 1))
    return {"task_id": task["task_id"], "state": "READY", "generation": 1, "duplicate": False}


@api.get("/automation/tasks/{task_id}")
async def automation_get_task(task_id: str, request: Request):
    _automation_token_from_request(request)
    task = await db.automation_tasks.find_one({"task_id": task_id}, {"_id": 0})
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@api.get("/automation/tasks/{task_id}/result")
async def automation_get_task_result(task_id: str, request: Request):
    _automation_token_from_request(request)
    task = await db.automation_tasks.find_one({"task_id": task_id}, {"_id": 0})
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"task_id": task_id, "state": task.get("state"), "result": task.get("result"), "waiting_reason": task.get("waiting_reason"), "executor_error": task.get("executor_error"), "updated_at": task.get("updated_at")}


@api.post("/automation/tasks/{task_id}/reconcile")
async def automation_reconcile_task(task_id: str, request: Request):
    """Retry only the missing executor dispatch for a dependency-parked task."""
    _automation_token_from_request(request)
    task = await db.automation_tasks.find_one({"task_id": task_id}, {"_id": 0})
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if task.get("state") != "WAITING_DEPENDENCY":
        return {"task_id": task_id, "state": task.get("state"), "attempt": task.get("attempt", 1), "idempotent": True}
    candidate_sha = task.get("candidate_sha", "")
    if not candidate_sha:
        raise HTTPException(status_code=409, detail="Task has no authoritative candidate SHA")
    previous_failure = task.get("executor_error") or task.get("waiting_reason")
    retry_at = now_iso()
    next_attempt = int(task.get("attempt", 1)) + 1
    updated = await db.automation_tasks.update_one(
        {"task_id": task_id, "state": "WAITING_DEPENDENCY", "candidate_sha": candidate_sha},
        {"$set": {"state": "READY", "retry_requested_at": retry_at, "previous_failure_reason": previous_failure, "updated_at": retry_at}, "$inc": {"attempt": 1}},
    )
    if int(getattr(updated, "matched_count", 0) or 0) != 1:
        current = await db.automation_tasks.find_one({"task_id": task_id}, {"_id": 0})
        return {"task_id": task_id, "state": (current or {}).get("state"), "attempt": (current or {}).get("attempt", 1), "idempotent": True}
    asyncio.create_task(_dispatch_automation_worker(task_id, candidate_sha, next_attempt, int(task.get("generation", 1))))
    return {"task_id": task_id, "state": "READY", "attempt": next_attempt, "idempotent": False}


@api.post("/automation/tasks/{task_id}/result")
async def automation_publish_task_result(task_id: str, payload: AutomationTaskResult, request: Request):
    _automation_token_from_request(request, callback=True)
    task = await db.automation_tasks.find_one({"task_id": task_id}, {"_id": 0})
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if (
        payload.generation != task.get("generation", 1)
        or payload.tested_revision != task.get("candidate_sha", "")
        or payload.attempt != task.get("attempt", 1)
    ):
        raise HTTPException(status_code=409, detail="Stale task result")
    if payload.event_id in task.get("consumed_events", []):
        return {"task_id": task_id, "state": task.get("state"), "duplicate": True}
    transitions = {"ACCEPT_WITHIN_SCOPE": "DONE", "ACCEPT": "DONE", "CHANGES_REQUIRED": "CHANGES_REQUIRED", "WAITING_DEPENDENCY": "WAITING_DEPENDENCY", "BLOCKED_SPECIFIC_FACT": "WAITING_OWNER"}
    state = transitions.get(payload.decision)
    if not state:
        raise HTTPException(status_code=400, detail="Unsupported result decision")
    codex_task = task.get("task_type") in {"codex-implementation-fixture", "codex-implementation"}
    correction_attempt = codex_task and payload.decision == "CHANGES_REQUIRED" and payload.attempt < 2
    if codex_task and payload.decision == "CHANGES_REQUIRED" and payload.attempt >= 2:
        state = "FAILED"
    elif correction_attempt:
        state = "READY"
    update_set = {"state": state, "result": payload.result, "updated_at": now_iso()}
    update_ops = {"$set": update_set, "$addToSet": {"consumed_events": payload.event_id}}
    if correction_attempt:
        update_ops["$inc"] = {"attempt": 1}
        update_set["correction_findings"] = payload.result.get("review", {}).get("findings", [])
    updated = await db.automation_tasks.update_one(
        {
            "task_id": task_id,
            "generation": payload.generation,
            "candidate_sha": payload.tested_revision,
            "attempt": payload.attempt,
            "consumed_events": {"$ne": payload.event_id},
        },
        update_ops,
    )
    if int(getattr(updated, "matched_count", 0) or 0) != 1:
        current = await db.automation_tasks.find_one({"task_id": task_id}, {"_id": 0})
        if current and payload.event_id in current.get("consumed_events", []):
            return {"task_id": task_id, "state": current.get("state"), "duplicate": True}
        raise HTTPException(status_code=409, detail="Task result conflict")
    if correction_attempt:
        correction_context = _json.dumps(payload.result.get("review", {}), separators=(",", ":"))
        asyncio.create_task(_dispatch_automation_worker(task_id, payload.tested_revision, payload.attempt + 1, payload.generation, correction_context))
    return {"task_id": task_id, "state": state, "duplicate": False}


@api.post("/automation/tasks/{task_id}/instructions")
async def automation_append_instruction(task_id: str, payload: AutomationTaskInstruction, request: Request):
    _automation_token_from_request(request)
    task = await db.automation_tasks.find_one({"task_id": task_id}, {"_id": 0})
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if payload.generation != task.get("generation", 1):
        raise HTTPException(status_code=409, detail="Stale task generation")
    await db.automation_tasks.update_one({"task_id": task_id, "generation": payload.generation}, {"$push": {"instructions": {"generation": payload.generation, "instruction": payload.instruction, "created_at": now_iso()}}, "$inc": {"generation": 1}, "$set": {"updated_at": now_iso()}})
    return {"task_id": task_id, "state": task.get("state"), "generation": payload.generation + 1}


@api.post("/automation/tasks/{task_id}/pause")
async def automation_pause_task(task_id: str, request: Request):
    _automation_token_from_request(request)
    result = await db.automation_tasks.update_one({"task_id": task_id, "state": {"$nin": list(AUTOMATION_TERMINAL_STATES)}}, {"$set": {"state": "PAUSED", "updated_at": now_iso()}})
    if not result.matched_count:
        task = await db.automation_tasks.find_one({"task_id": task_id}, {"_id": 0})
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        return {"task_id": task_id, "state": task.get("state"), "already_terminal": True}
    return {"task_id": task_id, "state": "PAUSED"}

APPROVED_LAUNCH_ANALYTICS_EVENTS = {
    "page_view",
    "homepage_view",
    "library_view",
    "title_view",
    "reader_preview_started",
    "reader_preview_completed",
    "pricing_view",
    "signup_started",
    "signup_completed",
    "signin_started",
    "signin_completed",
    "reading_pass_offer_viewed",
    "checkout_failed",
    "purchase_completed",
    "listener_view",
    "listener_started",
    "first_time_site_tour_shown",
    "first_time_site_tour_completed",
    "first_time_site_tour_skipped",
    "hero_read_chapter_free_click",
    "dracula_book_page_view",
    "start_dracula_click",
    "reader_opened",
    "reader_locked_state",
    "reader_low_balance_state",
    "pricing_page_view",
    "reading_pack_selected",
    "checkout_started",
    "payment_success_return",
    "payment_failed_or_cancelled",
    "wallet_credited_visible",
    "continue_reading_click",
    "return_resume_reading_click",
    "core_web_vital",
    "hero_primary_cta_click",
    "hero_secondary_cta_click",
    "bengali_card_click",
    "english_card_click",
    "approved_audio_card_click",
    "book_card_read_click",
    "book_card_listen_click",
    "newsletter_submit_attempt",
    "newsletter_submit_success",
    "newsletter_submit_failure",
    "social_link_click",
    "support_complaint_created",
    "reader_upsell_cta_click",
}

LAUNCH_MONITOR_FUNNEL_EVENTS = [
    "page_view",
    "homepage_view",
    "library_view",
    "title_view",
    "reader_preview_started",
    "reader_preview_completed",
    "pricing_view",
    "signup_started",
    "signup_completed",
    "signin_started",
    "signin_completed",
    "reading_pass_offer_viewed",
    "checkout_failed",
    "purchase_completed",
    "listener_view",
    "listener_started",
    "first_time_site_tour_shown",
    "first_time_site_tour_completed",
    "first_time_site_tour_skipped",
    "hero_read_chapter_free_click",
    "dracula_book_page_view",
    "start_dracula_click",
    "reader_opened",
    "reader_locked_state",
    "reader_low_balance_state",
    "pricing_page_view",
    "reading_pack_selected",
    "checkout_started",
    "payment_success_return",
    "payment_failed_or_cancelled",
    "wallet_credited_visible",
    "continue_reading_click",
    "return_resume_reading_click",
    "hero_primary_cta_click",
    "hero_secondary_cta_click",
    "bengali_card_click",
    "english_card_click",
    "approved_audio_card_click",
    "book_card_read_click",
    "book_card_listen_click",
    "newsletter_submit_attempt",
    "newsletter_submit_success",
    "newsletter_submit_failure",
    "social_link_click",
    "support_complaint_created",
    "reader_upsell_cta_click",
]

ANALYTICS_BLOCKED_KEY_RE = re.compile(
    r"(email|phone|customer|payment|order|razorpay|signature|token|secret|password|authorization|invoice|billing|card|upi|bank|address|name)",
    re.IGNORECASE,
)
ANALYTICS_ALLOWED_SAFE_KEYS = {"payment_mode"}
ANALYTICS_UNSAFE_VALUE_PATTERNS = [
    re.compile(r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}", re.IGNORECASE),
    re.compile(r"\b(?:\+?91[-\s]?)?[6-9]\d{9}\b"),
    re.compile(r"\b(?:rzp|pay|order|cust)_[A-Za-z0-9_-]{8,}\b", re.IGNORECASE),
    re.compile(r"\bsk[-_][A-Za-z0-9_-]{12,}\b", re.IGNORECASE),
    re.compile(r"\bBearer\s+[A-Za-z0-9._-]{12,}\b", re.IGNORECASE),
    re.compile(r"\b(?:card|upi|bank|ifsc|account)\b", re.IGNORECASE),
]


def _safe_analytics_event_name(value: str) -> str:
    event = re.sub(r"[^a-zA-Z0-9_.:-]", "_", str(value or "").strip())[:80]
    return event if event in APPROVED_LAUNCH_ANALYTICS_EVENTS else ""


def _analytics_metadata_violations(metadata: Dict[str, Any]) -> list[str]:
    if not isinstance(metadata, dict):
        return ["metadata must be an object"]
    violations: list[str] = []
    for raw_key, raw_value in list(metadata.items())[:50]:
        key = str(raw_key or "")
        if not key or (ANALYTICS_BLOCKED_KEY_RE.search(key) and key.lower() not in ANALYTICS_ALLOWED_SAFE_KEYS):
            violations.append(f"blocked metadata field: {key or '<empty>'}")
            continue
        if isinstance(raw_value, (dict, list, tuple, set)):
            violations.append(f"nested metadata is not allowed: {key}")
            continue
        value = "" if raw_value is None else str(raw_value)
        if len(value) > 500:
            violations.append(f"metadata value too long: {key}")
            continue
        if any(pattern.search(value) for pattern in ANALYTICS_UNSAFE_VALUE_PATTERNS):
            violations.append(f"unsafe metadata value: {key}")
    return violations


def _safe_analytics_metadata(metadata: Dict[str, Any]) -> Dict[str, Any]:
    """Keep conversion analytics useful while avoiding secrets or large payloads."""
    if not isinstance(metadata, dict):
        return {}

    safe: Dict[str, Any] = {}
    for raw_key, raw_value in list(metadata.items())[:20]:
        key = re.sub(r"[^a-zA-Z0-9_.:-]", "_", str(raw_key))[:60]
        if not key:
            continue
        if isinstance(raw_value, bool) or raw_value is None:
            safe[key] = raw_value
        elif isinstance(raw_value, (int, float)):
            safe[key] = raw_value
        elif isinstance(raw_value, str):
            safe[key] = raw_value[:240]
        else:
            safe[key] = str(raw_value)[:240]
    return safe


def _safe_analytics_route(value: str) -> str:
    route = str(value or "").strip()
    if not route:
        return ""
    parsed = urlparse(route)
    # Store path only. Query strings can contain continuation state or other
    # user supplied values and are not needed for page-level reporting.
    route = parsed.path or "/"
    if any(pattern.search(route) for pattern in ANALYTICS_UNSAFE_VALUE_PATTERNS):
        return "/[redacted]"
    return re.sub(r"[^a-zA-Z0-9_./:-]", "_", route)[:180]


def _safe_analytics_session_id(value: str) -> str:
    candidate = re.sub(r"[^a-zA-Z0-9-]", "", str(value or "").strip())[:80]
    return candidate if re.fullmatch(r"[a-zA-Z0-9-]{12,80}", candidate) else ""


def _safe_analytics_environment(value: str) -> str:
    candidate = str(value or "production").strip().lower()
    return candidate if candidate in {"production", "preview", "local", "unknown"} else "unknown"


def _safe_analytics_book_slug(value: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_.:-]", "_", str(value or "").strip())[:80]


def _analytics_event_document(payload: AnalyticsEventIn, request: Request, principal: Optional[dict]) -> dict:
    event = _safe_analytics_event_name(payload.event_name or payload.event)
    if not event:
        raise HTTPException(status_code=400, detail="Unknown launch analytics event")
    if event == "purchase_completed":
        raise HTTPException(status_code=400, detail="Purchase completion is recorded only by verified server-side payment flows")

    metadata = dict(payload.metadata or {})
    route = _safe_analytics_route(payload.route or metadata.get("route") or metadata.get("path") or "")
    if route:
        metadata["route"] = route
    book_slug = _safe_analytics_book_slug(payload.book_slug or metadata.get("book_slug") or metadata.get("book") or "")
    if book_slug:
        metadata["book_slug"] = book_slug
    session_id = _safe_analytics_session_id(payload.anonymous_session_id or metadata.get("anonymous_session_id") or "")

    violations = _analytics_metadata_violations(metadata)
    if violations:
        raise HTTPException(status_code=400, detail={"message": "Unsafe analytics metadata", "violations": violations[:5]})

    return {
        "id": str(uuid.uuid4()),
        "event": event,
        "metadata": _safe_analytics_metadata(metadata),
        "route": route,
        "book_slug": book_slug,
        "anonymous_session_id": session_id,
        "deployment_environment": _safe_analytics_environment(payload.deployment_environment),
        **_safe_analytics_attribution(metadata),
        "created_at": now_iso(),
    }


def _safe_analytics_attribution(metadata: dict) -> dict:
    allowed = {"utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term"}
    attribution = {key: str(metadata.get(key) or "").strip()[:100] for key in allowed}
    for key in allowed:
        if _analytics_metadata_violations({key: attribution[key]}):
            attribution[key] = ""
    category = str(metadata.get("referrer_category") or "unknown")[:24]
    attribution["referrer_category"] = category if category in {"direct", "organic", "social", "referral", "campaign", "unknown"} else "unknown"
    return attribution


async def _record_server_analytics_event(
    event: str,
    *,
    session_id: str = "",
    route: str = "",
    book_slug: str = "",
    metadata: Optional[dict] = None,
    event_id: str = "",
    deployment_environment: str = "production",
) -> None:
    """Best-effort first-party analytics writer for authoritative server events."""
    if event not in APPROVED_LAUNCH_ANALYTICS_EVENTS:
        return
    doc = {
        "id": str(uuid.uuid4()),
        "event": event,
        "metadata": _safe_analytics_metadata(metadata or {}),
        "route": _safe_analytics_route(route),
        "book_slug": _safe_analytics_book_slug(book_slug),
        "anonymous_session_id": _safe_analytics_session_id(session_id),
        "deployment_environment": _safe_analytics_environment(deployment_environment),
        **_safe_analytics_attribution(metadata or {}),
        "created_at": now_iso(),
    }
    if event_id:
        doc["event_id"] = event_id
    try:
        if event_id:
            await db.analytics_events.update_one(
                {"event_id": event_id}, {"$setOnInsert": doc}, upsert=True
            )
        else:
            await db.analytics_events.insert_one(doc)
    except Exception:
        # Analytics storage must never change payment/signup/reading outcomes.
        logger.warning("First-party analytics write failed for %s", event, exc_info=True)


async def _record_purchase_conversion(intent: dict) -> None:
    """Count one purchase only after the verified payment path credited its intent."""
    if not intent or intent.get("status") != "credited":
        return
    intent_id = str(intent.get("id") or "")
    if not intent_id:
        return
    event_id = "verified-purchase:" + hashlib.sha256(intent_id.encode("utf-8")).hexdigest()
    await _record_server_analytics_event(
        "purchase_completed",
        session_id=intent.get("analytics_session_id") or "",
        route="/pricing",
        metadata={
            **(intent.get("analytics_attribution") or {}),
            "pack_id": str(intent.get("pack_id") or "")[:60],
            "minutes": int(intent.get("minutes") or 0),
            "amount_inr": int(intent.get("amount_paise") or 0) // 100,
            "currency": str(intent.get("currency") or "INR")[:8],
            "outcome": "credited",
        },
        event_id=event_id,
        deployment_environment=intent.get("analytics_environment") or "production",
    )


def _launch_monitor_cutoff(hours: int) -> str:
    return (datetime.now(timezone.utc) - timedelta(hours=hours)).isoformat()


def _launch_monitor_today_cutoff() -> str:
    now = datetime.now(timezone.utc)
    return datetime(now.year, now.month, now.day, tzinfo=timezone.utc).isoformat()


async def _count_since(collection_name: str, time_field: str, cutoff: str, extra: Optional[dict] = None) -> int:
    query = dict(extra or {})
    query[time_field] = {"$gte": cutoff}
    try:
        return int(await getattr(db, collection_name).count_documents(query))
    except Exception:
        logger.warning("Launch monitor count failed for %s", collection_name, exc_info=True)
        return 0


async def _group_counts_since(
    collection_name: str,
    field: str,
    time_field: str,
    cutoff: str,
    extra: Optional[dict] = None,
    limit: int = 200,
) -> Dict[str, int]:
    match = dict(extra or {})
    match[time_field] = {"$gte": cutoff}
    if collection_name == "analytics_events":
        match["deployment_environment"] = {"$nin": ["preview", "local"]}
    try:
        rows = await getattr(db, collection_name).aggregate([
            {"$match": match},
            {"$group": {"_id": f"${field}", "count": {"$sum": 1}}},
        ]).to_list(limit)
    except Exception:
        logger.warning("Launch monitor group failed for %s.%s", collection_name, field, exc_info=True)
        return {}
    counts: Dict[str, int] = {}
    for row in rows:
        key = str(row.get("_id") or "unknown")
        counts[key] = int(row.get("count", 0) or 0)
    return counts


def _rate(numerator: int, denominator: int) -> float:
    if denominator <= 0:
        return 0.0
    return round((int(numerator) / int(denominator)) * 100, 2)


def _conversion_rates(counts: Dict[str, int]) -> dict:
    return {
        "homepage_to_library_pct": _rate(counts.get("library_view", 0), counts.get("homepage_view", 0)),
        "library_to_title_pct": _rate(counts.get("title_view", 0), counts.get("library_view", 0)),
        "title_to_reader_pct": _rate(counts.get("reader_preview_started", 0), counts.get("title_view", 0)),
        "signup_completion_pct": _rate(counts.get("signup_completed", 0), counts.get("signup_started", 0)),
        "pricing_to_checkout_pct": _rate(counts.get("checkout_started", 0), counts.get("pricing_view", 0)),
        "checkout_to_purchase_pct": _rate(counts.get("purchase_completed", 0), counts.get("checkout_started", 0)),
    }


async def _launch_monitor_funnel_window(cutoff: str) -> dict:
    counts = await _group_counts_since(
        "analytics_events",
        "event",
        "created_at",
        cutoff,
        {"event": {"$in": LAUNCH_MONITOR_FUNNEL_EVENTS}},
    )
    full_counts = {event: int(counts.get(event, 0)) for event in LAUNCH_MONITOR_FUNNEL_EVENTS}
    return {
        "counts": full_counts,
        "conversion_rates": _conversion_rates(full_counts),
    }


FUNNEL_PATHS = {
    "discovery": ["homepage_view", "library_view"],
    "content_discovery": ["library_view", "title_view"],
    "reader_activation": ["title_view", "reader_preview_started"],
    "signup": ["signup_started", "signup_completed"],
    "commercial": ["pricing_view", "checkout_started", "purchase_completed"],
    "full_customer_journey": [
        "homepage_view", "library_view", "title_view", "reader_preview_started",
        "signup_completed", "pricing_view", "checkout_started", "purchase_completed",
    ],
}


async def _ordered_funnel_session_counts(cutoff: str) -> dict[str, list[int]]:
    """Count ordered session progression in Mongo without truncating session rows."""
    events = sorted({event for path in FUNNEL_PATHS.values() for event in path})
    index_by_event = {event: index for index, event in enumerate(events)}
    sentinel = "\uffff"
    grouped = {"_id": "$anonymous_session_id"}
    projected = {"_id": 0}
    summed = {"_id": None}
    for event, index in index_by_event.items():
        time_field = f"time_{index}"
        grouped[time_field] = {"$min": {"$cond": [{"$eq": ["$event", event]}, "$created_at", sentinel]}}
        projected[time_field] = 1
    for name, path in FUNNEL_PATHS.items():
        for index in range(len(path)):
            field = f"{name}_{index}"
            conditions = []
            for prior in range(index + 1):
                current_time = f"$time_{index_by_event[path[prior]]}"
                conditions.append({"$ne": [current_time, sentinel]})
                if prior < index:
                    next_time = f"$time_{index_by_event[path[prior + 1]]}"
                    conditions.append({"$gte": [next_time, current_time]})
            projected[field] = {"$and": conditions}
            summed[field] = {"$sum": {"$cond": [f"${field}", 1, 0]}}
    try:
        rows = await db.analytics_events.aggregate([
            {"$match": {"created_at": {"$gte": cutoff}, "event": {"$in": events}, "anonymous_session_id": {"$exists": True, "$nin": ["", None]}, "deployment_environment": {"$nin": ["preview", "local"]}}},
            {"$group": grouped},
            {"$project": projected},
            {"$group": summed},
        ]).to_list(1)
        row = rows[0] if rows else {}
        return {name: [int(row.get(f"{name}_{index}", 0) or 0) for index in range(len(path))] for name, path in FUNNEL_PATHS.items()}
    except Exception:
        logger.warning("Ordered analytics funnel aggregation failed", exc_info=True)
        return {name: [0] * len(path) for name, path in FUNNEL_PATHS.items()}


def _funnel_report_from_progress_counts(event_counts: Dict[str, int], progress_counts: dict[str, list[int]]) -> dict:
    result = {}
    for name, path in FUNNEL_PATHS.items():
        progressed = progress_counts.get(name) or [0] * len(path)
        rows = []
        for index, event in enumerate(path):
            count = int(progressed[index]) if index < len(progressed) else 0
            next_count = int(progressed[index + 1]) if index + 1 < len(progressed) else None
            dropoff = max(0, count - next_count) if next_count is not None else 0
            rows.append({
                "stage": event,
                "unique_sessions": count,
                "event_count": int(event_counts.get(event, 0)),
                "conversion_to_next_pct": _rate(next_count, count) if next_count is not None else None,
                "dropoff_count": dropoff,
                "dropoff_pct": _rate(dropoff, count) if next_count is not None else None,
            })
        result[name] = rows
    return result


async def _unique_analytics_sessions(cutoff: str) -> int:
    try:
        rows = await db.analytics_events.aggregate([
            {"$match": {"created_at": {"$gte": cutoff}, "event": "page_view", "anonymous_session_id": {"$exists": True, "$nin": ["", None]}, "deployment_environment": {"$nin": ["preview", "local"]}}},
            {"$group": {"_id": "$anonymous_session_id"}},
            {"$count": "sessions"},
        ]).to_list(1)
        return int(rows[0].get("sessions", 0)) if rows else 0
    except Exception:
        logger.warning("Analytics unique session aggregation failed", exc_info=True)
        return 0


async def _analytics_event_sessions(cutoff: str) -> dict[str, int]:
    try:
        rows = await db.analytics_events.aggregate([
            {"$match": {"created_at": {"$gte": cutoff}, "anonymous_session_id": {"$exists": True, "$nin": ["", None]}, "deployment_environment": {"$nin": ["preview", "local"]}}},
            {"$group": {"_id": {"event": "$event", "session": "$anonymous_session_id"}}},
            {"$group": {"_id": "$_id.event", "sessions": {"$sum": 1}}},
        ]).to_list(1000)
        return {str(row.get("_id")): int(row.get("sessions", 0)) for row in rows}
    except Exception:
        logger.warning("Analytics event/session aggregation failed", exc_info=True)
        return {}


async def _analytics_traffic_window(cutoff: str) -> dict:
    page_events = ("homepage_view", "library_view", "title_view", "pricing_view", "listener_view")
    page_counts = await _group_counts_since("analytics_events", "route", "created_at", cutoff, {"event": "page_view"})
    referrers = await _group_counts_since("analytics_events", "referrer_category", "created_at", cutoff)
    campaigns = await _group_counts_since("analytics_events", "utm_campaign", "created_at", cutoff)
    sources = await _group_counts_since("analytics_events", "utm_source", "created_at", cutoff)
    event_counts = await _group_counts_since("analytics_events", "event", "created_at", cutoff, {"event": {"$in": LAUNCH_MONITOR_FUNNEL_EVENTS}})
    progress_counts = await _ordered_funnel_session_counts(cutoff)
    return {
        "unique_sessions": await _unique_analytics_sessions(cutoff),
        "page_views": int(event_counts.get("page_view", 0)),
        "page_view_events": {event: int(event_counts.get(event, 0)) for event in page_events},
        "sessions_by_event": await _analytics_event_sessions(cutoff),
        "top_pages": sorted(page_counts.items(), key=lambda item: item[1], reverse=True)[:10],
        "referrer_categories": sorted(referrers.items(), key=lambda item: item[1], reverse=True)[:10],
        "top_campaigns": [(key, value) for key, value in sorted(campaigns.items(), key=lambda item: item[1], reverse=True) if key != "unknown"][:10],
        "top_sources": [(key, value) for key, value in sorted(sources.items(), key=lambda item: item[1], reverse=True) if key != "unknown"][:10],
        "funnels": _funnel_report_from_progress_counts(event_counts, progress_counts),
    }


async def _launch_monitor_payment_window(cutoff: str) -> dict:
    status_counts = await _group_counts_since("topup_intents", "status", "created_at", cutoff)
    webhook_status_counts = await _group_counts_since("payment_webhook_events", "status", "created_at", cutoff)
    support_counts = await _group_counts_since("contacts", "status", "created_at", cutoff)
    refund_counts = await _group_counts_since("wallet_refunds", "status", "created_at", cutoff)
    return {
        "payment_intents_created": await _count_since("topup_intents", "created_at", cutoff),
        "payment_success_count": int(status_counts.get("credited", 0)),
        "payment_failed_count": int(status_counts.get("failed", 0)),
        "wallet_credit_count": await _count_since("wallet_ledger", "timestamp", cutoff, {"action": "topup_credit"}),
        "webhook_received_count": await _count_since("payment_webhook_events", "created_at", cutoff),
        "webhook_duplicate_replay_blocked_count": int(webhook_status_counts.get("duplicate_replay_blocked", 0)),
        "topup_status_counts": status_counts,
        "webhook_status_counts": webhook_status_counts,
        "support_queue": support_counts,
        "refund_queue": refund_counts,
    }


async def _launch_monitor_core_web_vitals(cutoff: str) -> dict:
    try:
        rows = await db.analytics_events.find(
            {"event": "core_web_vital", "created_at": {"$gte": cutoff}},
            {"_id": 0, "metadata": 1, "route": 1, "created_at": 1},
        ).sort("created_at", -1).to_list(500)
    except Exception:
        logger.warning("Launch monitor Core Web Vitals query failed", exc_info=True)
        rows = []

    metrics: Dict[str, dict] = {}
    for row in rows:
        metadata = row.get("metadata") if isinstance(row.get("metadata"), dict) else {}
        name = str(metadata.get("metric") or "unknown")
        rating = str(metadata.get("rating") or "info")
        try:
            value = float(metadata.get("value"))
        except (TypeError, ValueError):
            continue
        item = metrics.setdefault(name, {"count": 0, "sum": 0.0, "good": 0, "needs-improvement": 0, "poor": 0, "info": 0})
        item["count"] += 1
        item["sum"] += value
        item[rating if rating in item else "info"] += 1

    return {
        "status": "COLLECTING" if rows else "NO_CORE_WEB_VITALS_EVENTS_YET",
        "metrics": {
            name: {
                "count": data["count"],
                "average_value": round(data["sum"] / data["count"], 2) if data["count"] else 0,
                "ratings": {
                    "good": data.get("good", 0),
                    "needs_improvement": data.get("needs-improvement", 0),
                    "poor": data.get("poor", 0),
                    "info": data.get("info", 0),
                },
            }
            for name, data in metrics.items()
        },
    }


def _public_audio_leak_status() -> dict:
    audio_exts = {".mp3", ".wav", ".m4a", ".ogg", ".aac"}
    repo_root = ROOT_DIR.parent
    public_dirs = [repo_root / "frontend" / "public", repo_root / "frontend" / "build"]
    files: list[str] = []
    for public_dir in public_dirs:
        if not public_dir.exists():
            continue
        for path in public_dir.rglob("*"):
            if path.is_file() and path.suffix.lower() in audio_exts:
                files.append(str(path.relative_to(repo_root)))
    return {
        "status": "PASS_NO_PUBLIC_AUDIO_FILES" if not files else "BLOCKED_PUBLIC_AUDIO_FILES_DETECTED",
        "public_audio_release": "PUBLIC_AUDIO_RELEASE_BLOCKED",
        "audiobook_production_status": "PRODUCTION_BLOCKED",
        "files": files[:20],
    }


def _post_deploy_canary_status() -> dict:
    repo_root = ROOT_DIR.parent
    candidates = [
        repo_root / "POST_DEPLOY_READING_ONLY_CANARY_REPORT.md",
        repo_root / "output" / "launch" / "post_deploy_reading_canary.json",
    ]
    for path in candidates:
        if not path.exists():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except Exception:
            continue
        if "PASS" in text and "PUBLIC_AUDIO_RELEASE_BLOCKED" in text:
            return {"status": "PASS_RECORDED", "source": str(path.relative_to(repo_root))}
    return {"status": "NOT_RECORDED_IN_REPO", "source": ""}


async def build_launch_monitor_summary() -> dict:
    windows = {
        "today": _launch_monitor_today_cutoff(),
        "last_24h": _launch_monitor_cutoff(24),
        "last_7d": _launch_monitor_cutoff(24 * 7),
        "last_30d": _launch_monitor_cutoff(24 * 30),
    }
    funnel = {}
    payment = {}
    traffic = {}
    for label, cutoff in windows.items():
        funnel[label] = await _launch_monitor_funnel_window(cutoff)
        payment[label] = await _launch_monitor_payment_window(cutoff)
        traffic[label] = await _analytics_traffic_window(cutoff)

    return {
        "launch_status": "LIVE_VERIFIED",
        "public_audio_status": "PUBLIC_AUDIO_RELEASE_BLOCKED",
        "audiobook_production_status": "PRODUCTION_BLOCKED",
        "dashboard_status": "OWNER_ADMIN_ONLY",
        "windows": list(windows.keys()),
        "funnel": funnel,
        "traffic": traffic,
        "payment": payment,
        "core_web_vitals": await _launch_monitor_core_web_vitals(windows["last_24h"]),
        "ops_health": {
            "backend_errors": {"status": "NOT_PERSISTED", "count": 0},
            "post_deploy_canary": _post_deploy_canary_status(),
            "public_audio_leak_check": _public_audio_leak_status(),
        },
        "action_checklist": [
            "Monitor Razorpay dashboard for live checkout anomalies.",
            "Confirm wallet credits match successful payments.",
            "Check support and refund queues twice daily during the first 48 hours.",
            "Run post-deploy canary after every production change.",
            "Keep audiobook release blocked until separate sync, accessibility, and release gates pass.",
        ],
        "privacy": {
            "new_events_include_direct_pii": False,
            "payment_identifiers_collected": False,
            "third_party_pixels": False,
            "analytics_mode": "first_party_pseudonymous_session_events_plus_vercel_aggregate_page_views",
            "historical_events_may_contain_request_metadata": True,
            "measurement_unit": "anonymous browser-tab sessions; not individual people",
        },
    }


def _safe_counter_map(counts: Dict[str, int]) -> Dict[str, int]:
    if not isinstance(counts, dict):
        return {}
    safe: Dict[str, int] = {}
    for raw_key, raw_value in list(counts.items())[:20]:
        key = re.sub(r"[^a-zA-Z0-9_.:-]", "_", str(raw_key))[:60]
        if not key:
            continue
        try:
            safe[key] = max(0, min(10000, int(raw_value)))
        except (TypeError, ValueError):
            safe[key] = 0
    return safe


def _safe_metric_name(value: str, fallback: str = "reader_metric") -> str:
    name = re.sub(r"[^a-zA-Z0-9_.:-]", "_", str(value or "").strip())[:80]
    return name or fallback


def _safe_numeric_map(values: Dict[str, Any], *, limit: int = 40, maximum: float = 10_000_000) -> Dict[str, float]:
    if not isinstance(values, dict):
        return {}
    safe: Dict[str, float] = {}
    for raw_key, raw_value in list(values.items())[:limit]:
        key = _safe_metric_name(raw_key, fallback="")
        if not key:
            continue
        try:
            number = float(raw_value)
        except (TypeError, ValueError):
            continue
        if not (number == number) or number < 0:
            continue
        safe[key] = min(maximum, number)
    return safe


def _safe_tag_map(values: Dict[str, Any], *, limit: int = 30) -> Dict[str, str]:
    if not isinstance(values, dict):
        return {}
    safe: Dict[str, str] = {}
    for raw_key, raw_value in list(values.items())[:limit]:
        key = _safe_metric_name(raw_key, fallback="")
        if not key:
            continue
        safe[key] = normalize_text(str(raw_value or ""))[:180]
    return safe


async def _aggregate_reader_metric(event: str, timings: Dict[str, float], metrics: Dict[str, float]) -> None:
    if not _redis_cache_enabled():
        return
    day = datetime.utcnow().date().isoformat()
    redis_key = _redis_key("reader-rum", day, event)
    try:
        pipe = _redis_client.pipeline()
        pipe.hincrby(redis_key, "count", 1)
        for key, value in timings.items():
            pipe.hincrbyfloat(redis_key, f"timing:{key}:sum", float(value))
            pipe.hincrby(redis_key, f"timing:{key}:count", 1)
        for key, value in metrics.items():
            pipe.hincrbyfloat(redis_key, f"metric:{key}:sum", float(value))
            pipe.hincrby(redis_key, f"metric:{key}:count", 1)
        pipe.expire(redis_key, READER_RUM_AGGREGATE_TTL_SECONDS)
        await pipe.execute()
    except Exception:
        logger.warning("Reader RUM aggregate failed", exc_info=True)


def _should_persist_reader_metric(timings: Dict[str, float]) -> bool:
    slowest = max(timings.values(), default=0)
    if slowest >= READER_RUM_SLOW_MS:
        return True
    if READER_RUM_SAMPLE_RATE <= 0:
        return False
    return secrets.randbelow(1_000_000) < int(READER_RUM_SAMPLE_RATE * 1_000_000)


SECURE_READER_RECORDED_EVENTS = {
    "right_click",
    "copy",
    "cut",
    "print",
    "print_screen",
    "drag",
    "drop",
    "blocked_shortcut",
}


def _utc_day() -> str:
    return datetime.utcnow().date().isoformat()


async def _reader_completion_streak(user_id: str) -> int:
    rows = await db.reader_completions.find(
        {"user_id": user_id},
        {"_id": 0, "completed_on": 1},
    ).sort("completed_on", -1).to_list(90)
    completed_days = {row.get("completed_on") for row in rows if row.get("completed_on")}
    today = datetime.utcnow().date()
    streak = 0
    while (today - timedelta(days=streak)).isoformat() in completed_days:
        streak += 1
    return streak


async def _reader_reward_state(user_id: str) -> dict:
    streak = await _reader_completion_streak(user_id)
    claim = await db.reward_claims.find_one(
        {"user_id": user_id, "reward_key": READER_STREAK_REWARD_KEY},
        {"_id": 0},
    )
    claimed = bool(claim)
    return {
        "streak_days": streak,
        "required_days": READER_STREAK_REQUIRED_DAYS,
        "eligible": streak >= READER_STREAK_REQUIRED_DAYS and not claimed,
        "claimed": claimed,
        "credit_seconds": READER_STREAK_REWARD_SECONDS,
        "credit_minutes": READER_STREAK_REWARD_SECONDS // 60,
        "target_pack_id": "10h",
        "target_pack_label": "The Reader’s Reserve",
    }


def _client_ip(request: Request) -> str:
    for header in ("cf-connecting-ip", "x-real-ip"):
        value = request.headers.get(header)
        if value:
            return value.split(",", 1)[0].strip()[:64]
    forwarded_for = request.headers.get("x-forwarded-for")
    if forwarded_for:
        return forwarded_for.split(",", 1)[0].strip()[:64]
    if request.client and request.client.host:
        return request.client.host[:64]
    return "unknown"


def _rate_limit_scope(path: str) -> Tuple[str, int]:
    if _is_public_cache_path(path):
        return "public", RATE_LIMIT_PUBLIC_PER_MINUTE
    if path.startswith("/api/reading-pass/"):
        return "reading-pass", RATE_LIMIT_READING_PASS_PER_MINUTE
    if path.startswith(("/api/reader/chapter/", "/api/reader/book/", "/api/reader/metrics")):
        return "reader", RATE_LIMIT_READER_PER_MINUTE
    if path.startswith("/api/auth/"):
        return "auth", RATE_LIMIT_AUTH_PER_MINUTE
    if path == "/api/payments/webhook":
        return "webhook", RATE_LIMIT_WEBHOOK_PER_MINUTE
    if path.startswith("/api/payments/"):
        return "payments", RATE_LIMIT_PAYMENT_PER_MINUTE
    if path.startswith("/api/analytics/"):
        return "analytics", RATE_LIMIT_ANALYTICS_PER_MINUTE
    if "upload" in path:
        return "upload", RATE_LIMIT_UPLOAD_PER_MINUTE
    return "api", RATE_LIMIT_DEFAULT_PER_MINUTE


def _rate_limit_identity(request: Request) -> str:
    auth = request.headers.get("authorization", "")
    if auth.lower().startswith("bearer "):
        token = auth.split(" ", 1)[1].strip()
        if token:
            try:
                payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALG])
                subject = str(payload.get("sub") or "")[:80]
                role = str(payload.get("role") or "user")[:20]
                if subject:
                    return f"token:{role}:{subject}"
            except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
                pass
    return f"ip:{_client_ip(request)}"


def _sweep_rate_limit_buckets(now: float) -> None:
    global _rate_limit_next_sweep
    if now < _rate_limit_next_sweep:
        return
    _rate_limit_next_sweep = now + RATE_LIMIT_WINDOW_SECONDS
    cutoff = now - RATE_LIMIT_WINDOW_SECONDS
    for key, bucket in list(_rate_limit_hits.items()):
        while bucket and bucket[0] <= cutoff:
            bucket.popleft()
        if not bucket:
            _rate_limit_hits.pop(key, None)


_REDIS_RATE_LIMIT_ATOMIC_SCRIPT = "-- A transport retry reuses this invocation's internally generated UUID.\n-- Return the original admission without changing its score/TTL or consuming\n-- another slot. Never accept a caller-supplied admission UUID.\nif redis.call('ZSCORE', KEYS[1], ARGV[3]) then return 0 end\n-- Keep legacy monotonic-clock state intact; never reinterpret its scores.\nif redis.call('EXISTS', KEYS[2]) == 1 then\n    local ttl = redis.call('PTTL', KEYS[2])\n    if ttl <= 0 then return -1 end\n    return math.max(1, math.ceil(ttl / 1000))\nend\nlocal window = tonumber(ARGV[1])\nlocal limit = tonumber(ARGV[2])\nif window <= 0 or limit <= 0 then return math.max(1, window) end\nlocal clock = redis.call('TIME')\nlocal now = tonumber(clock[1]) + tonumber(clock[2]) / 1000000\nredis.call('ZREMRANGEBYSCORE', KEYS[1], 0, now - window)\nlocal count = redis.call('ZCARD', KEYS[1])\nif count >= limit then\n    local oldest = redis.call('ZRANGE', KEYS[1], 0, 0, 'WITHSCORES')\n    if #oldest >= 2 then\n        return math.max(1, math.floor(window - (now - tonumber(oldest[2]))))\n    end\n    return window\nend\nredis.call('ZADD', KEYS[1], now, ARGV[3])\nredis.call('EXPIRE', KEYS[1], window * 2)\nreturn 0"


async def _redis_rate_limit_retry_after(key: str, limit: int, now: float) -> Optional[int]:
    # Keep the caller API; host-monotonic `now` is only for the local fallback.
    # Redis TIME is the shared clock, and admission/count/expiry are atomic.
    # The shared client retains its existing transport retry policy; retries
    # reuse this UUID and the script preserves one admission effect.
    # Activation requires no mixed old/new shared-limiter writers. Retained
    # legacy counters block admission rather than being reset or reinterpreted.
    digest = hashlib.sha256(key.encode("utf-8")).hexdigest()
    if globals().get("MULTI_REPLICA_ENABLED", False):
        try:
            from backend.bounded_redis_limiter import retry_after
        except ModuleNotFoundError:
            from bounded_redis_limiter import retry_after
        return await retry_after(_redis_client, REDIS_KEY_PREFIX, _bounded_redis_policy(),
                                 key.split(":", 1)[0], digest)
    redis_key = _redis_key("rate-limit-v2-server-time", digest)
    legacy_key = _redis_key("rate-limit", digest)
    retry_after = int(await _redis_client.eval(
        _REDIS_RATE_LIMIT_ATOMIC_SCRIPT, 2, redis_key, legacy_key,
        RATE_LIMIT_WINDOW_SECONDS, limit, str(uuid.uuid4()),
    ))
    if retry_after < 0:
        raise RuntimeError("Retained legacy rate-limit state requires rollout reconciliation")
    return retry_after or None


async def _rate_limit_retry_after(request: Request) -> Optional[int]:
    if not RATE_LIMIT_ENABLED or request.method == "OPTIONS":
        return None
    path = request.url.path
    if path in {"/health", "/healthz", "/api/health", "/api/healthz", "/docs", "/redoc", "/openapi.json", "/favicon.ico"}:
        return None
    scope, limit = _rate_limit_scope(path)
    now = time.monotonic()
    key = f"{scope}:{_rate_limit_identity(request)}"
    if _redis_state_enabled():
        return await _redis_rate_limit_retry_after(key, limit, now)
    _sweep_rate_limit_buckets(now)
    bucket = _rate_limit_hits[key]
    cutoff = now - RATE_LIMIT_WINDOW_SECONDS
    while bucket and bucket[0] <= cutoff:
        bucket.popleft()
    if len(bucket) >= limit:
        return max(1, int(RATE_LIMIT_WINDOW_SECONDS - (now - bucket[0])))
    bucket.append(now)
    return None


def _error_payload(request: Request, status_code: int, message: str, detail=None) -> dict:
    request_id = getattr(request.state, "request_id", None)
    return {
        "ok": False,
        "detail": detail if detail is not None else message,
        "error": {
            "code": status_code,
            "message": message,
        },
        "request_id": request_id,
    }


def _security_headers(response: Response) -> None:
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("X-Frame-Options", "DENY")
    response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
    response.headers.setdefault("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
    response.headers.setdefault("Content-Security-Policy", "frame-ancestors 'none'; object-src 'none'; base-uri 'none'")
    if ENVIRONMENT == "production":
        response.headers.setdefault("Strict-Transport-Security", "max-age=63072000; includeSubDomains; preload")


def _json_error_response(
    request: Request,
    status_code: int,
    message: str,
    detail=None,
    headers: Optional[dict] = None,
) -> JSONResponse:
    response = UTF8JSONResponse(
        status_code=status_code,
        content=_error_payload(request, status_code, message, detail),
        headers=headers,
    )
    if request_id := getattr(request.state, "request_id", None):
        response.headers["X-Request-ID"] = request_id
    _security_headers(response)
    return response


def _sanitize_validation_errors(errors: list) -> list:
    sanitized = []
    for error in errors:
        sanitized.append({
            "loc": error.get("loc", ()),
            "msg": error.get("msg", "Invalid input"),
            "type": error.get("type", "value_error"),
        })
    return sanitized


@app.middleware("http")
async def production_hardening_middleware(request: Request, call_next):
    request_id = request.headers.get("x-request-id") or str(uuid.uuid4())
    request.state.request_id = request_id
    started = time.perf_counter()
    status_code = 500
    path = request.url.path

    if request.method in {"POST", "PUT", "PATCH"}:
        raw_content_length = request.headers.get("content-length")
        if raw_content_length:
            try:
                content_length = int(raw_content_length)
            except ValueError:
                content_length = 0
            body_limit = _request_body_limit_for_path(path)
            if content_length > body_limit:
                response = _json_error_response(
                    request,
                    status_code=413,
                    message="Request body too large for production cost-control limits",
                    detail={"limit_bytes": body_limit, "content_length": content_length},
                )
                response.headers["X-Request-ID"] = request_id
                return response

    if _shutdown_state.get("draining") and path not in {"/health", "/healthz", "/api/health", "/api/healthz"}:
        response = _json_error_response(
            request,
            status_code=503,
            message="Server is draining before shutdown",
            headers={"Connection": "close", "Retry-After": "15"},
        )
        response.headers["X-Request-ID"] = request_id
        return response

    try:
        retry_after = await _rate_limit_retry_after(request)
        if retry_after is not None:
            status_code = 429
            response = _json_error_response(
                request,
                status_code=429,
                message="Too many requests",
                detail={"code": "RATE_LIMITED"} if path.startswith("/api/reading-pass/") else None,
                headers={"Retry-After": str(retry_after)},
            )
        else:
            response = await call_next(request)
            status_code = response.status_code
    except Exception:
        logger.exception("Unhandled request failure")
        raise

    response.headers["X-Request-ID"] = request_id
    _security_headers(response)
    duration_ms = round((time.perf_counter() - started) * 1000, 2)
    response.headers["Server-Timing"] = f"app;dur={duration_ms}"
    response.headers["X-Response-Time-ms"] = str(duration_ms)
    if _is_public_anonymous_cacheable_response(
        request.method,
        path,
        response.status_code,
        request.headers.get("authorization", ""),
    ):
        response.headers.setdefault(
            "Cache-Control",
            f"public, max-age={min(PUBLIC_CACHE_TTL_SECONDS, 60)}, stale-while-revalidate=120",
        )
        if path in {"/api/home/curated", "/api/home/hero"}:
            edge_cache = "public, s-maxage=600, stale-while-revalidate=86400"
            response.headers.setdefault("CDN-Cache-Control", edge_cache)
            response.headers.setdefault("Vercel-CDN-Cache-Control", edge_cache)
        elif path == "/api/home/listening":
            edge_cache = "public, s-maxage=300, stale-while-revalidate=60"
            response.headers.setdefault("CDN-Cache-Control", edge_cache)
            response.headers.setdefault("Vercel-CDN-Cache-Control", edge_cache)
    elif path in {"/health", "/healthz", "/api/health", "/api/healthz"}:
        response.headers.setdefault("Cache-Control", "no-store")
    elif path.startswith(("/api/admin", "/api/users", "/api/reader", "/api/reading", "/api/payments")):
        response.headers.setdefault("Cache-Control", "no-store")
    if request.method in {"POST", "PUT", "PATCH", "DELETE"} and response.status_code < 400 and path.startswith("/api/admin"):
        # Legacy shared mode retains its old contract. Public-only mode uses
        # authenticated positive handler fences, never financial dependencies.
        if _redis_state_enabled():
            await _public_cache_clear()
            _schedule_home_surface_warmup()
        else:
            _clear_local_public_metadata()
            if not REDIS_PUBLIC_METADATA_ENABLED:
                _schedule_home_surface_warmup()
    logger.info(_json.dumps({
        "event": "http_request",
        "request_id": request_id,
        "method": request.method,
        "path": path,
        "status": status_code,
        "duration_ms": duration_ms,
        "client_ip": _client_ip(request),
        "user_agent": request.headers.get("user-agent", "")[:160],
    }, ensure_ascii=True))
    return response


@app.exception_handler(HTTPException)
async def structured_http_exception_handler(request: Request, exc: HTTPException):
    message = exc.detail if isinstance(exc.detail, str) else "Request failed"
    return _json_error_response(
        request,
        status_code=exc.status_code,
        message=message,
        detail=exc.detail,
        headers=exc.headers,
    )


@app.exception_handler(RequestValidationError)
async def structured_validation_exception_handler(request: Request, exc: RequestValidationError):
    return _json_error_response(
        request,
        status_code=422,
        message="Invalid request",
        detail=_sanitize_validation_errors(exc.errors()),
    )


@app.exception_handler(Exception)
async def structured_unhandled_exception_handler(request: Request, exc: Exception):
    logger.exception("Unhandled application error")
    return _json_error_response(
        request,
        status_code=500,
        message="Internal server error",
    )


# ---------- Auth ----------
@api.post("/auth/login", response_model=TokenOut)
async def login(payload: LoginIn):
    email = payload.email.lower().strip()
    user = await db.users.find_one({"email": email}, {"_id": 0})
    if not user or not verify_password(payload.password, user.get("password_hash")):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    if (
        user.get("role") != "admin"
        or user.get("status") in {"blocked", "disabled", "inactive", "revoked"}
        or user.get("is_active") is False
        or user.get("admin_active") is False
    ):
        raise HTTPException(status_code=403, detail="Admin access required")
    token = create_token(user["id"], user["email"])
    return TokenOut(token=token, email=user["email"], role=user.get("role", "admin"))

@api.get("/auth/me")
async def me(user=Depends(require_admin)):
    return {"email": user["email"], "role": user["role"]}


@api.post("/auth/change-password")
async def change_password(payload: ChangePasswordIn, user=Depends(require_admin)):
    if len(payload.new_password) < 8:
        raise HTTPException(status_code=400, detail="New password must be at least 8 characters")
    existing = await db.users.find_one({"email": user["email"]}, {"_id": 0})
    if not existing or not verify_password(payload.current_password, existing.get("password_hash")):
        raise HTTPException(status_code=400, detail="Current password is incorrect")
    await db.users.update_one(
        {"email": user["email"]},
        {"$set": {"password_hash": hash_password(payload.new_password)}},
    )
    return {"ok": True, "message": "Password updated. Please sign in again."}


# ---------- Public: Categories ----------
@api.get("/health")
async def health_check():
    """Liveness + DB ping for load balancers and Docker healthchecks."""
    now = time.monotonic()
    if _health_cache["payload"] and _health_cache["expires_at"] > now:
        return _health_cache["payload"]
    db_ok = True
    try:
        await db.command("ping")
    except Exception:
        db_ok = False
    payload = {
        "ok": db_ok,
        "service": "the-earnalism-api",
        "mode": RAZORPAY_MODE,
        "razorpay_configured": razorpay_keys_configured(),
        "time": now_iso(),
    }
    _health_cache["payload"] = payload
    _health_cache["expires_at"] = now + HEALTH_CACHE_TTL_SECONDS
    return payload


@app.get("/health")
async def root_health_check():
    return await health_check()


@app.get("/healthz")
async def root_healthz_check(response: Response = None):
    try:
        from utils.deployment_attestation import deployment_attestation
        from utils.runtime_source_attestation import runtime_source_attestation
    except ModuleNotFoundError:
        from backend.utils.deployment_attestation import deployment_attestation
        from backend.utils.runtime_source_attestation import runtime_source_attestation
    if response is not None:
        response.headers["Cache-Control"] = "no-store"
    return {
        "status": "ok",
        "replica": "single" if not MULTI_REPLICA_ENABLED else os.environ.get("RAILWAY_REPLICA_ID", "multi"),
        "deployment": deployment_attestation(),
        "runtime_source": runtime_source_attestation(),
    }


@api.get("/healthz")
async def api_healthz_check(response: Response = None):
    return await root_healthz_check(response)


@api.get("/controlled-launch/status")
async def controlled_launch_status():
    dracula_doc, dracula_source = await _find_public_book_candidate(
        "dracula",
        BOOK_METADATA_PROJECTION,
        include_artifact_content=False,
    )
    manifest = await _reader_book_manifest_doc("dracula")
    dracula_book_available = bool(_safe_live_public_projection(dracula_doc))
    dracula_manifest_available = bool(manifest and len(manifest.get("chapters") or []) == 27)
    catalog_truth_status = "PASS" if dracula_book_available and dracula_manifest_available else "HOLD"
    return {
        "backend_healthy": True,
        "live_approved_slugs": list(CONTROLLED_LIVE_BOOK_SLUGS),
        "pipeline_slugs": list(CONTROLLED_PIPELINE_SLUGS),
        "audio_enabled_slugs": list(CONTROLLED_AUDIO_ENABLED_SLUGS),
        "dracula_book_available": dracula_book_available,
        "dracula_manifest_available": dracula_manifest_available,
        "dracula_source": dracula_source,
        "catalog_truth_status": catalog_truth_status,
    }


@api.get("/home")
async def get_home_payload(books_limit: Optional[int] = None, books_offset: int = 0):
    """Cached landing-page payload.

    The home page needs categories, live books and a featured book immediately.
    Returning them together cuts the first-load API fanout from three database
    reads to one cached request while keeping the older public endpoints intact.
    """
    normalized_limit = _home_book_page_limit(books_limit, default=HOME_BOOK_LIMIT, maximum=HOME_BOOK_LIMIT)
    normalized_offset = max(0, int(books_offset or 0))
    cache_key = _public_cache_key("home_payload", books_limit=normalized_limit, books_offset=normalized_offset)
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        return cached

    categories = await db.categories.find({}, {"_id": 0}).sort("order", 1).to_list(200)
    books_page = await _home_books_page(normalized_limit, normalized_offset, maximum=HOME_BOOK_LIMIT)

    featured_book = None
    setting = await db.settings.find_one({"key": "featured_book"}, {"_id": 0})
    featured_slug = (setting or {}).get("book_slug")
    featured_book = None
    if CONTROLLED_LIVE_BOOK_SLUGS:
        featured_candidate = featured_slug if featured_slug in CONTROLLED_LIVE_BOOK_SLUGS else CONTROLLED_LIVE_BOOK_SLUGS[0]
        doc = await db.books.find_one(
            _controlled_public_book_query({"slug": featured_candidate}),
            BOOK_METADATA_PROJECTION,
        )
        featured_book = _safe_live_public_projection(doc)
        if not featured_book:
            featured_book = _safe_live_public_projection(_controlled_artifact_doc(featured_candidate, include_content=False))

    result = {
        "categories": categories,
        "books": books_page["books"],
        "books_page": books_page["pagination"],
        "featured": {"book": featured_book},
    }
    await _public_cache_set(cache_key, result)
    return result


def _home_book_page_limit(value: Optional[int], *, default: int, maximum: int = HOME_BOOK_PAGE_MAX_LIMIT) -> int:
    try:
        parsed = int(value if value is not None else default)
    except (TypeError, ValueError):
        parsed = default
    return max(1, min(parsed, maximum))


async def _home_books_page(limit: int, offset: int = 0, *, maximum: int = HOME_BOOK_PAGE_MAX_LIMIT) -> dict:
    normalized_limit = _home_book_page_limit(limit, default=HOME_BOOK_PAGE_DEFAULT_LIMIT, maximum=maximum)
    normalized_offset = max(0, int(offset or 0))
    cache_key = _public_cache_key("home_books_page", limit=normalized_limit, offset=normalized_offset)
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        return cached

    query = _controlled_public_book_query()
    cursor = (
        db.books.find(query, BOOK_SUMMARY_PROJECTION)
        .sort("created_at", -1)
        .skip(normalized_offset)
        .limit(normalized_limit)
    )
    docs = await cursor.to_list(normalized_limit)
    total = await db.books.count_documents(query)
    books = []
    for doc in docs:
        projected = _safe_live_public_projection(doc)
        if projected:
            books.append(projected)
    if normalized_offset == 0:
        books = _append_controlled_artifact_projections(books)
    total = max(total, len(books))
    next_offset = normalized_offset + len(books)
    result = {
        "books": books,
        "pagination": {
            "offset": normalized_offset,
            "limit": normalized_limit,
            "count": len(books),
            "total": total,
            "next_offset": next_offset if next_offset < total else None,
            "has_more": next_offset < total,
        },
    }
    await _public_cache_set(cache_key, result)
    return result


@api.get("/home/books")
async def get_home_books_page(limit: int = HOME_BOOK_PAGE_DEFAULT_LIMIT, offset: int = 0):
    return await _home_books_page(limit, offset)


@api.post("/analytics/event")
async def record_analytics_event(
    payload: AnalyticsEventIn,
    request: Request,
    principal: Optional[dict] = Depends(optional_principal),
):
    await db.analytics_events.insert_one(_analytics_event_document(payload, request, principal))
    return {"ok": True}


@api.post("/analytics/events")
async def record_analytics_events_alias(
    payload: AnalyticsEventIn,
    request: Request,
    principal: Optional[dict] = Depends(optional_principal),
):
    return await record_analytics_event(payload, request, principal)


@api.post("/secure-reader/events")
async def record_secure_reader_event(
    payload: SecureReaderEventIn,
    request: Request,
    principal: Optional[dict] = Depends(optional_principal),
):
    event_type = re.sub(r"[^a-zA-Z0-9_.:-]", "_", payload.event_type.strip())[:80]
    if not event_type:
        raise HTTPException(status_code=400, detail="Event type is required")
    if event_type not in SECURE_READER_RECORDED_EVENTS:
        return {"ok": True, "stored": False}

    # Never store raw auth tokens. The frontend may send only a short fingerprint.
    await db.reader_security_events.insert_one({
        "id": str(uuid.uuid4()),
        "session_id": payload.session_id.strip()[:120],
        "event_type": event_type,
        "book_slug": payload.book_slug.strip()[:120],
        "chapter_id": payload.chapter_id.strip()[:120],
        "access_token_fingerprint": payload.access_token_fingerprint.strip()[:32],
        "counts": _safe_counter_map(payload.counts),
        "metadata": _safe_analytics_metadata(payload.metadata),
        "principal_role": principal.get("role") if principal else "guest",
        "user_id": principal.get("id") if principal and principal.get("role") == "user" else "",
        "user_email": principal.get("email") if principal and principal.get("role") == "user" else "",
        "ip": _client_ip(request),
        "user_agent": str(request.headers.get("user-agent", ""))[:180],
        "created_at": now_iso(),
    })
    return {"ok": True, "stored": True}


@api.get("/categories")
async def list_categories():
    cache_key = _public_cache_key("categories")
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        return cached
    docs = await db.categories.find({}, {"_id": 0}).sort("order", 1).to_list(200)
    await _public_cache_set(cache_key, docs)
    return docs


@api.get("/home/curated")
async def get_home_curated(compact: bool = False):
    """Return one canonical, release-safe Home curation contract."""
    cache_key = _public_cache_key("home_curated_v4_controlled_truth_v3")
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        return compact_home_curated_payload(cached) if compact else cached

    payload = await _build_home_curated_source_payload()
    await _public_cache_set(cache_key, payload)
    return compact_home_curated_payload(payload) if compact else payload


_home_surface_locks: dict[tuple[int, str], asyncio.Lock] = {}
_home_surface_warmup_tasks: set[asyncio.Task] = set()


def _home_surface_lock(name: str) -> asyncio.Lock:
    loop = asyncio.get_running_loop()
    key = (id(loop), name)
    lock = _home_surface_locks.get(key)
    if lock is None:
        lock = asyncio.Lock()
        _home_surface_locks[key] = lock
    return lock


async def _home_catalog_docs() -> list[dict]:
    cache_key = _public_cache_key("home_surface_catalog_docs_v1")
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        return cached

    async with _home_surface_lock("catalog"):
        cached = await _public_cache_get(cache_key)
        if cached is not None:
            return cached
        docs = await db.books.find(
            _controlled_public_book_query(),
            BOOK_SUMMARY_PROJECTION,
        ).sort("created_at", -1).to_list(500)
        resolved = _home_curation_controlled_truth_docs(docs)
        await _public_cache_set(cache_key, resolved)
        return resolved


async def _home_audio_contract(slug: str) -> tuple[str, dict[str, Any]]:
    disabled = {
        "enabled": False,
        "release_gate": "",
        "qa_status": "",
        "duration_ms": 0,
        "package_valid": False,
    }
    try:
        manifest = await _reader_book_manifest_doc(slug)
    except Exception:
        logger.exception("Home listening manifest resolution failed closed for %s", slug)
        return slug, disabled
    audio = (manifest or {}).get("audio") or {}
    package_version = str(audio.get("package_version") or "")
    return slug, {
        "enabled": audio.get("enabled") is True,
        "release_gate": audio.get("release_gate") or "",
        "qa_status": audio.get("qa_status") or "",
        "duration_ms": audio.get("duration_ms") or 0,
        # A public Home rail needs the release decision, not a protected
        # manifest or media endpoint. Keep the immutable package binding
        # private and carry only its validated boolean into curation.
        "package_valid": bool(
            audio.get("enabled") is True
            and re.fullmatch(r"sha256-[0-9a-f]{64}", package_version) is not None
        ),
    }


async def _home_audio_contracts(docs: list[dict]) -> dict[str, dict[str, Any]]:
    cache_key = _public_cache_key("home_surface_audio_contracts_v1")
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        return cached

    async with _home_surface_lock("audio-contracts"):
        cached = await _public_cache_get(cache_key)
        if cached is not None:
            return cached
        slugs = [
            str(doc.get("slug") or "").strip().lower()
            for doc in docs
            if doc.get("slug") and can_expose_audio(doc)
        ]
        rows = await asyncio.gather(*(_home_audio_contract(slug) for slug in slugs))
        contracts = dict(rows)
        await _public_cache_set(cache_key, contracts)
        return contracts


async def _build_home_curated_source_payload(*, include_audio_manifests: bool = True) -> dict:
    docs = await _home_catalog_docs()
    audio_contracts = await _home_audio_contracts(docs) if include_audio_manifests else {}
    return build_home_curated_payload_v4(
        docs,
        config=home_curation_config(),
        audio_contracts=audio_contracts,
    )


def _home_surface_response(request: Request, payload: dict, *, browser_cache: str, edge_cache: str) -> Response:
    etag = f'"{payload["revision"]}"'
    headers = {
        "ETag": etag,
        "Cache-Control": browser_cache,
        "CDN-Cache-Control": edge_cache,
        "Vercel-CDN-Cache-Control": edge_cache,
        "X-Content-Contract": str(payload.get("schema_version") or ""),
    }
    if _client_etag_matches(request, etag):
        return Response(status_code=304, headers=headers)
    return UTF8JSONResponse(content=payload, headers=headers)


@api.get("/home/hero")
async def get_home_hero(request: Request):
    cache_key = _public_cache_key("home_hero_contract_v1")
    payload = await _public_cache_get(cache_key)
    if payload is None:
        source = await _build_home_curated_source_payload(include_audio_manifests=False)
        payload = build_home_hero_contract(source)
        await _public_cache_set(cache_key, payload)
    return _home_surface_response(
        request,
        payload,
        browser_cache="public, max-age=300, stale-while-revalidate=3600",
        edge_cache="public, s-maxage=3600, stale-while-revalidate=86400",
    )


@api.get("/home/listening")
async def get_home_listening(request: Request, limit: int = 3):
    bounded_limit = min(6, max(1, int(limit)))
    cache_key = _public_cache_key("home_listening_contract_v1", limit=bounded_limit)
    payload = await _public_cache_get(cache_key)
    if payload is None:
        try:
            source = await _build_home_curated_source_payload(include_audio_manifests=True)
            payload = build_home_listening_contract(source, limit=bounded_limit)
            await _public_cache_set(cache_key, payload)
        except Exception:
            # This rail is deferred and non-critical. If a cold cache, catalog
            # read, or manifest build is temporarily unavailable, keep the
            # public contract healthy and fail closed instead of returning a
            # gateway error or exposing unverified audio metadata.
            logger.exception("Home listening contract unavailable; returning an empty safe contract")
            payload = build_home_listening_contract(
                {
                    "source": {
                        "truth_source": "canonical_public_catalog_fail_closed",
                        "catalog_version": LISTENING_SCHEMA_VERSION,
                    },
                    "listening_rooms": {"items": []},
                },
                limit=bounded_limit,
            )
    return _home_surface_response(
        request,
        payload,
        browser_cache="public, max-age=60, stale-while-revalidate=60",
        edge_cache="public, s-maxage=300, stale-while-revalidate=60",
    )


async def _warm_home_surface_snapshots() -> None:
    try:
        await _public_cache_get(_public_cache_key("home_hero_contract_v1"))
        for limit in (3, 6):
            await _public_cache_get(_public_cache_key("home_listening_contract_v1", limit=limit))
        docs = await _home_catalog_docs()
        hero_source = build_home_curated_payload_v4(
            docs,
            config=home_curation_config(),
            audio_contracts={},
        )
        hero = build_home_hero_contract(hero_source)
        await _public_cache_set(_public_cache_key("home_hero_contract_v1"), hero)
        listening_source = build_home_curated_payload_v4(
            docs,
            config=home_curation_config(),
            audio_contracts=await _home_audio_contracts(docs),
        )
        for limit in (3, 6):
            listening = build_home_listening_contract(listening_source, limit=limit)
            await _public_cache_set(_public_cache_key("home_listening_contract_v1", limit=limit), listening)
    except Exception:
        logger.exception("Home surface cache warmup failed; requests will retry through fail-closed builders")


def _schedule_home_surface_warmup() -> None:
    try:
        task = asyncio.create_task(_warm_home_surface_snapshots())
    except RuntimeError:
        return
    _home_surface_warmup_tasks.add(task)
    task.add_done_callback(_home_surface_warmup_tasks.discard)


# ---------- Public: Books ----------
@api.get("/books")
async def list_books(category: Optional[str] = None, q: Optional[str] = None):
    with _catalogue_request('53625353a1377486ece8731ffbf92f97b3761d38ced767ac632315bb5a0d3a2e'):
        category_filter = None
        if category and category != "all":
            category_filter = normalize_category_slug(category) or category
        cache_key = _public_cache_key("books", category=category_filter or "all", q=normalize_text(q).strip() if q else "")
        with _catalogue_phase('cache_lookup'):
            cached = await _public_cache_get(cache_key)
        if cached is not None:
            return cached
        extra_query: dict = {}
        if category_filter:
            extra_query["category_slug"] = category_filter
        q_norm = normalize_text(q).strip() if q else ""
        if q_norm:
            pattern = re.escape(q_norm)
            extra_query["$or"] = [
                {"title": {"$regex": pattern, "$options": "i"}},
                {"subtitle": {"$regex": pattern, "$options": "i"}},
                {"author": {"$regex": pattern, "$options": "i"}},
                {"short_description": {"$regex": pattern, "$options": "i"}},
                {"description": {"$regex": pattern, "$options": "i"}},
                {"category_slug": {"$regex": pattern, "$options": "i"}},
                {"chapters.title": {"$regex": pattern, "$options": "i"}},
            ]
        query = _controlled_public_book_query(extra_query)
        with _catalogue_phase('database'):
            docs = await db.books.find(query, BOOK_SUMMARY_PROJECTION).sort("created_at", -1).to_list(500)
        # Public list is shelf metadata-only so library browsing never ships chapter bodies.
        with _catalogue_phase('projection'):
            result = []
            for doc in docs:
                projected = _safe_live_public_projection(doc)
                if projected:
                    result.append(projected)
            result = _append_controlled_artifact_projections(result, category_filter=category_filter, q=q_norm)
        with _catalogue_phase('cache_store'):
            await _public_cache_set(cache_key, result)
        return result

@api.get("/books/{slug}", response_model=PublicBookOut)
async def get_book(slug: str):
    cache_key = _public_cache_key("book_detail", slug=slug)
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        return cached
    doc, _source = await _find_public_book_candidate(slug, BOOK_METADATA_PROJECTION, include_artifact_content=False)
    if not doc:
        raise HTTPException(status_code=404, detail="Book not found")
    # Public detail returns metadata + ToC only. Reader content is fetched through
    # the gated chapter endpoint so detail pages stay light for large books.
    result = _safe_live_public_projection(doc)
    if not result:
        raise HTTPException(status_code=404, detail="Book not found")
    await _public_cache_set(cache_key, result)
    return result


@api.get("/books/{slug}/chapters")
async def get_book_chapters(slug: str):
    cache_key = _public_cache_key("book_chapters", slug=slug, index_contract=CHAPTER_INDEX_CONTRACT_VERSION)
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        return cached
    doc, _source = await _find_public_book_candidate(slug, BOOK_METADATA_PROJECTION, include_artifact_content=False)
    if not doc:
        raise HTTPException(status_code=404, detail="Book not found")
    if not can_expose_reader(doc):
        raise HTTPException(status_code=404, detail="Book not found")
    chapters = _strip_all_chapter_content(doc).get("chapters") or []
    if not chapters:
        return []
    result = build_chapter_index_entries(chapters)
    await _public_cache_set(cache_key, result)
    return result


@api.get("/books/{slug}/chapters/{chapter_id}")
async def get_book_chapter(slug: str, chapter_id: str):
    cache_key = _public_cache_key("book_chapter", slug=slug, chapter_id=chapter_id)
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        # Retained pre-fix preview caches must never restore chapter bodies.
        return {**cached, "content": ""}
    if not _is_controlled_public_slug(slug):
        raise HTTPException(status_code=404, detail="Book not found")
    book_meta, _source = await _find_public_book_candidate(slug, READER_ACCESS_PROJECTION, include_artifact_content=False)
    if not book_meta:
        raise HTTPException(status_code=404, detail="Book not found")
    if not can_expose_reader(book_meta):
        raise HTTPException(status_code=404, detail="Book not found")
    chapters = sorted((book_meta.get("chapters") or []), key=lambda c: c.get("order", 0))
    target_meta = next((c for c in chapters if c.get("id") == chapter_id), None)
    if not target_meta:
        raise HTTPException(status_code=404, detail="Chapter not found")

    # Catalog endpoints are metadata only. Explicit legacy preview flags do
    # not authorize a whole chapter; all text uses the bounded page endpoint.
    chapter = dict(target_meta)
    chapter["content"] = ""
    if not chapter:
        raise HTTPException(status_code=404, detail="Chapter not found")
    await _public_cache_set(cache_key, chapter)
    return chapter


try:
    from backend.journal_policy import sanitize_journal_html
except ImportError:
    from journal_policy import sanitize_journal_html

class JournalCommentIn(BaseModel):
    text: str = Field(min_length=1, max_length=2000)

async def _published_journal(slug):
    if slug in RETIRED_PUBLIC_BLOG_SLUGS or not await db.blog_posts.find_one({"slug": slug, "is_published": True}):
        raise HTTPException(status_code=404, detail="Article not found")

@api.get("/blog/{slug}/discussion")
async def journal_discussion(slug: str, response: Response):
    response.headers["Cache-Control"] = "no-store"
    await _published_journal(slug)
    comments = await db.journal_comments.find({"slug": slug}, {"_id": 0, "user_id": 0}).sort("created_at", -1).to_list(100)
    return {"likes": await db.journal_likes.count_documents({"slug": slug}), "comments": comments}

@api.get("/blog/{slug}/my-like")
async def journal_my_like(slug: str, response: Response, user=Depends(require_user)):
    response.headers["Cache-Control"] = "private, no-store"
    await _published_journal(slug)
    return {"liked": bool(await db.journal_likes.find_one({"_id": slug + ":" + str(user["id"])}))}

@api.put("/blog/{slug}/like")
async def journal_like(slug: str, user=Depends(require_user)):
    await _published_journal(slug)
    await db.journal_likes.update_one({"_id": slug + ":" + str(user["id"])}, {"$setOnInsert": {"slug": slug, "user_id": str(user["id"])}}, upsert=True)
    return {"liked": True, "likes": await db.journal_likes.count_documents({"slug": slug})}

@api.delete("/blog/{slug}/like")
async def journal_unlike(slug: str, user=Depends(require_user)):
    await _published_journal(slug)
    await db.journal_likes.delete_one({"_id": slug + ":" + str(user["id"])})
    return {"liked": False, "likes": await db.journal_likes.count_documents({"slug": slug})}

@api.post("/blog/{slug}/comments", status_code=201)
async def journal_comment(slug: str, payload: JournalCommentIn, user=Depends(require_user)):
    await _published_journal(slug)
    text = payload.text.strip()
    if not text:
        raise HTTPException(status_code=422, detail="Write a comment before posting.")
    recent = (datetime.now(timezone.utc) - timedelta(minutes=1)).isoformat()
    if await db.journal_comments.count_documents({"user_id": str(user["id"]), "created_at": {"$gte": recent}}) >= 3:
        raise HTTPException(status_code=429, detail="Please wait a minute before posting another comment.")
    # Plain text only; React escapes output. Never expose email or account IDs.
    comment = {"id": str(uuid.uuid4()), "slug": slug, "text": text, "author": user.get("name") or "Reader", "created_at": now_iso(), "user_id": str(user["id"])}
    await db.journal_comments.insert_one(dict(comment))
    return {k: v for k, v in comment.items() if k != "user_id"}

@api.delete("/blog/{slug}/comments/{comment_id}")
async def journal_delete_own_comment(slug: str, comment_id: str, user=Depends(require_user)):
    result = await db.journal_comments.delete_one({"slug": slug, "id": comment_id, "user_id": str(user["id"])})
    if result.deleted_count != 1:
        raise HTTPException(status_code=404, detail="Comment not found")
    return {"deleted": 1}

@api.delete("/admin/blog/{slug}/comments/{comment_id}")
async def journal_moderate_comment(slug: str, comment_id: str, _=Depends(require_admin)):
    result = await db.journal_comments.delete_one({"slug": slug, "id": comment_id})
    return {"deleted": result.deleted_count}

# ---------- Public: Blog ----------
@api.get("/blog", response_model=List[BlogPost])
async def list_blog(category: Optional[str] = None):
    cache_key = _public_cache_key("blog", category=category or "all")
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        return cached
    query: dict = {
        "is_published": True,
        "slug": {"$nin": sorted(RETIRED_PUBLIC_BLOG_SLUGS)},
    }
    if category and category != "all":
        query["category"] = category
    docs = await db.blog_posts.find(query, {"_id": 0}).sort("created_at", -1).to_list(200)
    await _public_cache_set(cache_key, docs)
    return docs

@api.get("/blog/{slug}", response_model=BlogPost)
async def get_blog(slug: str):
    if slug in RETIRED_PUBLIC_BLOG_SLUGS:
        raise HTTPException(
            status_code=410,
            detail="Article removed",
            headers={"X-Robots-Tag": "noindex, nofollow, noarchive"},
        )
    cache_key = _public_cache_key("blog_detail", slug=slug)
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        cached["content_html"] = sanitize_journal_html(cached.get("content_html", ""))
        return cached
    doc = await db.blog_posts.find_one({"slug": slug, "is_published": True}, {"_id": 0})
    if not doc:
        raise HTTPException(status_code=404, detail="Article not found")
    doc["content_html"] = sanitize_journal_html(doc.get("content_html", ""))
    await _public_cache_set(cache_key, doc)
    return doc


# ---------- Public: Featured ----------
@api.get("/featured")
async def get_featured():
    cache_key = _public_cache_key("featured")
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        return cached
    s = await db.settings.find_one({"key": "featured_book"}, {"_id": 0})
    featured_book = None
    if CONTROLLED_LIVE_BOOK_SLUGS:
        featured_candidate = (
            s.get("book_slug")
            if s and s.get("book_slug") in CONTROLLED_LIVE_BOOK_SLUGS
            else CONTROLLED_LIVE_BOOK_SLUGS[0]
        )
        book = await db.books.find_one(_controlled_public_book_query({"slug": featured_candidate}), BOOK_METADATA_PROJECTION)
        featured_book = _safe_live_public_projection(book)
        if not featured_book:
            featured_book = _safe_live_public_projection(_controlled_artifact_doc(featured_candidate, include_content=False))
    result = {"book": featured_book}
    await _public_cache_set(cache_key, result)
    return result


# ---------- Public: Submissions ----------
@api.post("/newsletter")
async def subscribe(payload: NewsletterIn):
    existing = await db.newsletter.find_one({"email": payload.email.lower()}, {"_id": 0})
    if existing:
        return {"ok": True, "message": "You're already part of the Reading Circle."}
    await db.newsletter.insert_one({
        "id": str(uuid.uuid4()),
        "name": payload.name.strip(),
        "email": payload.email.lower().strip(),
        "created_at": now_iso(),
    })
    return {"ok": True, "message": "Welcome to the Earnalism Reading Circle."}

@api.post("/contact")
async def contact(payload: ContactIn):
    await db.contacts.insert_one({
        "id": str(uuid.uuid4()),
        "name": payload.name.strip(),
        "email": payload.email.lower().strip(),
        "subject": payload.subject.strip(),
        "message": payload.message.strip(),
        "status": "new",
        "created_at": now_iso(),
    })
    return {"ok": True, "message": "Thank you. We'll respond with care."}


# ---------- Public: Social settings ----------
@api.get("/settings/social")
async def get_social():
    cache_key = _public_cache_key("settings_social")
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        return cached
    doc = await db.settings.find_one({"key": "social"}, {"_id": 0}) or {}
    result = {
        "instagram": doc.get("instagram", ""),
        "facebook": doc.get("facebook", ""),
        "youtube": doc.get("youtube", ""),
        "linkedin": doc.get("linkedin", ""),
        "twitter": doc.get("twitter", ""),
    }
    await _public_cache_set(cache_key, result)
    return result


@api.get("/settings/brand")
async def get_brand():
    """Brand identity: logo URL + social-share OG image. Both optional.
    Empty strings are returned if not configured so the frontend can fall back
    to the existing premium text logo and hero image."""
    cache_key = _public_cache_key("settings_brand")
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        return cached
    doc = await db.settings.find_one({"key": "brand"}, {"_id": 0}) or {}
    result = {
        "logo_url": doc.get("logo_url", ""),
        "og_image_url": doc.get("og_image_url", ""),
    }
    await _public_cache_set(cache_key, result)
    return result


@api.get("/settings/public")
async def get_public_settings():
    cache_key = _public_cache_key("settings_public")
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        return cached
    result = {
        "social": await get_social(),
        "brand": await get_brand(),
    }
    await _public_cache_set(cache_key, result)
    return result


# ---------- Admin: Books ----------
@api.post("/admin/books", response_model=Book)
@_public_metadata_mutation
async def admin_create_book(payload: BookIn, _=Depends(require_admin)):
    data = payload.model_dump()
    rights_metadata = data.pop("rights_metadata", {}) or {}
    book_id = str(uuid.uuid4())
    data["title"] = normalize_text(data.get("title", "")).strip()
    if not data["title"]:
        raise HTTPException(status_code=400, detail="Title is required")
    data["author"] = normalize_text(data.get("author", "")).strip() or "The Earnalism"
    data["category_slug"] = canonical_category_slug(data.get("category_slug", ""))
    slug = slugify(data.pop("slug", None) or data["title"], fallback=f"book-{book_id[:8]}")
    if await db.books.find_one({"slug": slug}):
        raise HTTPException(status_code=400, detail="Slug already exists")
    book = Book(id=book_id, slug=slug, **data)
    doc = book.model_dump()
    doc["rights_metadata"] = rights_metadata
    doc["publication_workflow"] = canonical_update(doc)
    _assert_publishable(doc)
    await db.books.insert_one(doc)
    return doc

@api.put("/admin/books/{slug}", response_model=Book)
@_public_metadata_mutation
async def admin_update_book(slug: str, payload: BookIn, _=Depends(require_admin)):
    existing = await db.books.find_one({"slug": slug}, {"_id": 0})
    if not existing:
        raise HTTPException(status_code=404, detail="Book not found")
    update = payload.model_dump()
    rights_metadata = update.pop("rights_metadata", None)
    update["title"] = normalize_text(update.get("title", "")).strip()
    if not update["title"]:
        raise HTTPException(status_code=400, detail="Title is required")
    update["author"] = normalize_text(update.get("author", "")).strip() or "The Earnalism"
    update["category_slug"] = canonical_category_slug(update.get("category_slug", ""))
    requested_slug = update.get("slug")
    if requested_slug:
        new_slug = slugify(requested_slug, fallback=slug)
    elif update["title"] != normalize_text(existing.get("title", "")):
        new_slug = slugify(update["title"], fallback=slug)
    else:
        new_slug = slug
    if new_slug != slug and await db.books.find_one({"slug": new_slug}, {"_id": 0}):
        raise HTTPException(status_code=400, detail="Slug already exists")
    update["slug"] = new_slug
    candidate = {**existing, **update}
    if rights_metadata:
        candidate["rights_metadata"] = rights_metadata
    _assert_publishable(candidate)
    if rights_metadata:
        update["rights_metadata"] = rights_metadata
    update["publication_workflow"] = canonical_update(candidate)
    await db.books.update_one({"slug": slug}, {"$set": update})
    refreshed = await db.books.find_one({"slug": new_slug}, {"_id": 0})
    return refreshed


@api.patch("/admin/books/{slug}/audiobook", response_model=Book)
@_public_metadata_mutation
async def admin_update_book_audiobook(slug: str, payload: BookAudiobookIn, _=Depends(require_admin)):
    existing = await db.books.find_one({"slug": slug}, {"_id": 0})
    if not existing:
        raise HTTPException(status_code=404, detail="Book not found")

    provider = normalize_text(payload.audiobook_provider).strip()[:80].lower()
    assets = _safe_audiobook_assets(payload.audiobook_assets)
    if payload.audiobook_enabled or payload.generate_audiobook or assets:
        _assert_public_rights_approved(existing, "Audiobook")
    audiobook_doc = {
        **(_book_audiobook_doc(existing)),
        "url": assets.get("mp3", ""),
        "provider": provider,
        "size": max(0, int(payload.audiobook_size or 0)),
        "duration_ms": max(0, int(payload.audiobook_duration_ms or 0)),
        "assets": assets,
        "updated_at": now_iso(),
    }
    update = {
        "audiobook_enabled": bool(payload.audiobook_enabled),
        "generate_audiobook": bool(payload.generate_audiobook),
        "audiobook_provider": provider,
        "audiobook_voice": normalize_text(payload.audiobook_voice).strip()[:120],
        "audio_asset_slug": slugify(payload.audio_asset_slug or slug, fallback=slug),
        "audiobook_assets": assets,
        "audiobook": audiobook_doc,
        "audiobook_assets_updated_at": now_iso(),
    }
    workflow = canonical_update({**existing, **update})
    workflow["publication"] = {
        **(workflow.get("publication") or {}),
        "state": "LIVE_APPROVED",
        "reader_exposed": True,
        "audio_exposed": True,
    }
    workflow["audio"] = {
        **(workflow.get("audio") or {}),
        "status": "AVAILABLE",
        "release_status": "LIVE",
        "qa_status": "QA_PASSED",
    }
    workflow["release"] = {
        **(workflow.get("release") or {}),
        "rights_status": "APPROVED",
        "content_status": "READY",
        "reader_release": "LIVE",
        "audio_release": "LIVE",
    }
    update["publication_workflow"] = workflow
    await db.books.update_one({"slug": slug}, {"$set": update})
    refreshed = await db.books.find_one({"slug": slug}, {"_id": 0})
    return refreshed


@api.post("/admin/books/{slug}/audiobook/presign")
async def admin_presign_audiobook_upload(slug: str, payload: AudiobookPresignIn, admin=Depends(require_admin)):
    """Issue short-lived private B2 PUT URLs without exposing B2 credentials.

    This transport endpoint does not upload, activate, or publish audio. The
    controlled release conveyor must verify the remote receipts before any
    audiobook metadata is changed.
    """
    book = await db.books.find_one({"slug": slug}, {"_id": 0, "slug": 1, "title": 1})
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    audio_key = _validate_private_audiobook_object_key(slug, payload.audio_object_key, ".mp3")
    audio_sha256 = _release_sha256(payload.audio_sha256)
    if audio_sha256 and not _SHA256_RE.fullmatch(audio_sha256):
        raise HTTPException(status_code=422, detail="audio_sha256 must be a SHA-256 digest")
    evidence_key = (
        _validate_private_audiobook_object_key(slug, payload.evidence_object_key, ".zip")
        if payload.evidence_object_key
        else ""
    )
    audio_url = _b2_presigned_put_url(
        audio_key,
        payload.expires_in,
        audio_sha256=audio_sha256,
        audio_md5=payload.audio_md5.strip(),
    )
    evidence_url = _b2_presigned_put_url(evidence_key, payload.expires_in) if evidence_key else ""
    await db.admin_upload_audit.insert_one({
        "admin_user_id": str(admin.get("sub") or admin.get("email") or ""),
        "kind": "AUDIOBOOK_PRIVATE_B2_PRESIGN",
        "slug": slug,
        "object_keys": [key for key in (audio_key, evidence_key) if key],
        "expires_in": payload.expires_in,
        "created_at": now_iso(),
        "public_release_mutated": False,
    })
    return {
        "slug": slug,
        "title": book.get("title", ""),
        "expires_in": payload.expires_in,
        "objects": {
            "audio": {"key": audio_key, "method": "PUT", "url": audio_url},
            **(
                {"evidence": {"key": evidence_key, "method": "PUT", "url": evidence_url}}
                if evidence_key
                else {}
            ),
        },
        "public_release_mutated": False,
    }


@api.post("/admin/books/{slug}/audiobook/release")
@_public_metadata_mutation
async def admin_release_audiobook(slug: str, payload: AudiobookReleaseIn, admin=Depends(require_admin)):
    """Verify one uploaded MP3 and atomically activate its public proxy route.

    The release receipt replaces the manual evidence-ZIP/database handoff. It
    intentionally accepts no permanent storage credentials and never relaxes
    reader, rights, manuscript, or listening-quality gates.
    """

    existing = await db.books.find_one({"slug": slug}, {"_id": 0})
    if not existing:
        raise HTTPException(status_code=404, detail="Book not found")
    reader_truth = _audiobook_release_reader_truth(existing, slug)

    audio_key = _validate_private_audiobook_object_key(slug, payload.audio_object_key, ".mp3")
    audio_sha256 = _release_sha256(payload.audio_sha256)
    manuscript_sha256 = _release_sha256(payload.manuscript_sha256)
    attempt_fingerprint = _release_sha256(payload.attempt_fingerprint)
    if not _SHA256_RE.fullmatch(audio_sha256) or not _SHA256_RE.fullmatch(manuscript_sha256):
        raise HTTPException(status_code=422, detail="Audio and manuscript checksums must be SHA-256 digests")
    if attempt_fingerprint and not _SHA256_RE.fullmatch(attempt_fingerprint):
        raise HTTPException(status_code=422, detail="attempt_fingerprint must be a SHA-256 digest")
    if not payload.owner_public_release_intent:
        raise HTTPException(status_code=409, detail="Explicit public release intent is required")

    workflow = reader_truth.get("publication_workflow") if isinstance(reader_truth.get("publication_workflow"), dict) else {}
    publication = workflow.get("publication") if isinstance(workflow.get("publication"), dict) else {}
    reader_ready = bool(
        reader_truth.get("is_published") is True
        and (
            publication.get("reader_exposed") is True
            or (
                reader_truth.get("approved_to_publish") is True
                and str(reader_truth.get("publication_status") or "").upper() == "LIVE_APPROVED"
            )
        )
    )
    reader_blockers: list[str] = []
    if not reader_ready:
        reader_blockers.append("The reader release must already be approved before audio activation.")
    if not (reader_truth.get("cover_image_url") or reader_truth.get("cover_url")):
        reader_blockers.append("A front cover is required.")
    if str(reader_truth.get("qa_status") or "").upper() not in {"QA_PASSED", "PASS", "PASSED", "APPROVED"}:
        reader_blockers.append("Reader QA must already be passed.")
    if any((chapter.get("processing_status") or "ready") != "ready" for chapter in reader_truth.get("chapters") or [] if isinstance(chapter, dict)):
        reader_blockers.append("All reader chapters must be ready.")
    reader_blockers.extend(f"Rights verification: {issue}" for issue in rights_publish_blockers(reader_truth))
    if reader_blockers:
        raise HTTPException(status_code=409, detail={"message": "Reader release is not ready for audio.", "issues": sorted(set(reader_blockers))})

    expected_manuscript_hashes = {
        _release_sha256(reader_truth.get("audiobook_manuscript_sha256")),
        _release_sha256(reader_truth.get("content_hash")),
        _release_sha256(reader_truth.get("source_hash")),
    }
    expected_manuscript_hashes.discard("")
    if manuscript_sha256 not in expected_manuscript_hashes:
        raise HTTPException(status_code=409, detail="Audio manuscript checksum does not match the approved book record")

    qa_summary = _audiobook_release_qa_summary(payload.qa)
    qa_blockers = _audiobook_release_qa_blockers(
        qa_summary,
        title_slug=slug,
        audio_sha256=audio_sha256,
        attempt_fingerprint=attempt_fingerprint,
        manuscript_sha256=manuscript_sha256,
    )
    if qa_blockers:
        raise HTTPException(status_code=422, detail={"message": "Audiobook QA is not release-ready.", "issues": qa_blockers})

    fingerprint = _audiobook_release_fingerprint(payload)
    previous = existing.get("audiobook_release_conveyor") if isinstance(existing.get("audiobook_release_conveyor"), dict) else {}
    if previous:
        if previous.get("release_fingerprint") == fingerprint:
            refreshed = await db.books.find_one({"slug": slug}, {"_id": 0})
            return {
                "slug": slug,
                "idempotent": True,
                "go_live": True,
                "evidence_zip_required": False,
                "public": public_book_projection(_strip_all_chapter_content(refreshed)),
            }
        if previous.get("audio_release_approved") is True:
            raise HTTPException(status_code=409, detail="An audiobook release is already active for this title")

    storage = next((store for store in _b2_storage_configs() if store.get("name") == AUDIOBOOK_RELEASE_PRIMARY_STORE), None)
    if not storage:
        raise HTTPException(status_code=503, detail="Production audiobook storage is not configured")
    try:
        head = await _b2_head_object(_b2_client(storage), bucket=storage["bucket"], key=audio_key)
    except Exception as exc:
        logger.warning("Audiobook release object verification failed for %s/%s: %s", slug, audio_key, exc)
        raise HTTPException(status_code=422, detail="Uploaded production MP3 could not be verified") from exc
    remote_size = int(head.get("ContentLength") or 0)
    remote_metadata = {str(key).lower(): str(value) for key, value in (head.get("Metadata") or {}).items()}
    remote_sha256 = _release_sha256(remote_metadata.get("sha256") or remote_metadata.get("x-amz-meta-sha256"))
    if remote_size != payload.audio_size_bytes or remote_sha256 != audio_sha256:
        raise HTTPException(
            status_code=422,
            detail={
                "message": "Production MP3 checksum receipt does not match the uploaded object.",
                "expected_size": payload.audio_size_bytes,
                "actual_size": remote_size,
                "checksum_verified": remote_sha256 == audio_sha256,
            },
        )

    asset_url = _audio_package_storage_url({"store": storage["name"], "bucket": storage["bucket"], "key": audio_key})
    if not asset_url:
        raise HTTPException(status_code=503, detail="Production audiobook storage URL could not be resolved")
    request_id = payload.release_request_id.strip() or f"{slug}-{fingerprint[:16]}"
    release_record = {
        "schema_version": AUDIOBOOK_RELEASE_CONVEYOR_SCHEMA,
        "release_request_id": request_id,
        "release_fingerprint": fingerprint,
        "reader_release_approved": True,
        "audio_release_approved": True,
        "audio_public_release": "APPROVED",
        "audio_qa_status": "QA_PASSED",
        "audio_object_key": audio_key,
        "audio_sha256": audio_sha256,
        "audio_size_bytes": payload.audio_size_bytes,
        "duration_seconds": payload.duration_seconds,
        "manuscript_sha256": manuscript_sha256,
        "provider": payload.provider.strip().lower(),
        "model": payload.model.strip(),
        "voice": payload.voice.strip(),
        "attempt_fingerprint": attempt_fingerprint,
        "qa": qa_summary,
        "storage": {"store": storage["name"], "bucket": storage["bucket"], "key": audio_key, "version_id": str(head.get("VersionId") or "")},
        "activated_at": now_iso(),
    }
    audiobook_doc = {
        **_book_audiobook_doc(existing),
        "url": asset_url,
        "provider": payload.provider.strip().lower(),
        "model": payload.model.strip(),
        "voice": payload.voice.strip(),
        "size": payload.audio_size_bytes,
        "duration_ms": round(payload.duration_seconds * 1000),
        "release_gate": "APPROVED",
        "qa_status": "QA_PASSED",
        "assets": {"mp3": asset_url},
        "updated_at": now_iso(),
    }
    update = {
        "audio_enabled": True,
        "audiobook_enabled": True,
        "generate_audiobook": True,
        "audiobook_provider": payload.provider.strip().lower(),
        "audiobook_voice": payload.voice.strip(),
        "audio_asset_slug": slug,
        "audiobook_assets": {"mp3": asset_url},
        "audiobook": audiobook_doc,
        "audiobook_manuscript_sha256": manuscript_sha256,
        "audiobook_release_conveyor": release_record,
        "audiobook_assets_updated_at": now_iso(),
        "audio_status": "AVAILABLE",
        "audiobook_release_gate": "APPROVED",
        "audio_qa_status": "QA_PASSED",
    }
    update["publication_workflow"] = canonical_update({**existing, **update})
    result = await db.books.update_one(
        {"slug": slug, "$or": [{"audiobook_release_conveyor": {"$exists": False}}, {"audiobook_release_conveyor.release_fingerprint": fingerprint}]},
        {"$set": update},
    )
    if not result.modified_count and not previous:
        raise HTTPException(status_code=409, detail="Audiobook release changed concurrently; retry with the same receipt")
    await db.admin_upload_audit.insert_one({
        "admin_user_id": str(admin.get("sub") or admin.get("email") or ""),
        "kind": "AUDIOBOOK_RELEASE_ACTIVATED",
        "slug": slug,
        "object_key": audio_key,
        "audio_sha256": audio_sha256,
        "release_fingerprint": fingerprint,
        "evidence_zip_required": False,
        "public_release_mutated": True,
        "created_at": now_iso(),
    })
    refreshed = await db.books.find_one({"slug": slug}, {"_id": 0})
    return {
        "slug": slug,
        "idempotent": False,
        "go_live": True,
        "evidence_zip_required": False,
        "release": release_record,
        "public": public_book_projection(_strip_all_chapter_content(refreshed)),
    }


@api.patch("/admin/books/{slug}/home-curation")
@_public_metadata_mutation
async def admin_update_home_curation(slug: str, payload: HomeCurationIn, _=Depends(require_admin)):
    """Update editorial placement only; audio and reader release truth stay untouched."""
    existing = await db.books.find_one({"slug": slug}, {"_id": 0, "slug": 1})
    if not existing:
        raise HTTPException(status_code=404, detail="Book not found")
    allowed_shelves = {
        "bengali-life-and-legacy",
        "gothic-and-the-uncanny",
        "love-society-and-human-nature",
        "adventure-nature-and-wonder",
        "short-masterpieces",
    }
    update: dict[str, Any] = {}
    if payload.editorial_shelf_ids is not None:
        update["editorial_shelf_ids"] = [item for item in payload.editorial_shelf_ids if item in allowed_shelves]
    if payload.home_shelf_ids is not None:
        update["home_shelf_ids"] = [item for item in payload.home_shelf_ids if item in allowed_shelves]
    for key in ("home_feature_eligible", "home_shelf_rank", "admin_pinned", "do_not_feature", "popularity_score"):
        value = getattr(payload, key)
        if value is not None:
            update[key] = value
    if not update:
        raise HTTPException(status_code=400, detail="At least one curation field is required")
    await db.books.update_one({"slug": slug}, {"$set": update})
    await _sync_canonical_book_workflow(slug)
    global _public_cache_generation
    _public_cache_generation += 1
    return {"slug": slug, "updated": sorted(update), "reader_audio_release_truth_unchanged": True}


@api.delete("/admin/books/{slug}")
@_public_metadata_mutation
async def admin_delete_book(slug: str, _=Depends(require_admin)):
    res = await db.books.delete_one({"slug": slug})
    return {"deleted": res.deleted_count}

@api.get("/admin/books", response_model=List[Book])
async def admin_list_books(_=Depends(require_admin)):
    return await db.books.find({}, {"_id": 0}).sort("created_at", -1).to_list(1000)


def _admin_book_reporting_summary(book: dict) -> dict:
    # This is a read adapter, not canonical_update: missing evidence must not
    # acquire a synthesized approval, and GET must never persist workflow state.
    try:
        from publication_workflow_adapter import canonical_workflow
        from publication_workflow_schema import validate_publication_workflow
    except ImportError:
        from backend.publication_workflow_adapter import canonical_workflow
        from backend.publication_workflow_schema import validate_publication_workflow
    stored = book.get("publication_workflow")
    valid = isinstance(stored, dict) and not validate_publication_workflow(stored)
    workflow = canonical_workflow(book) if valid else None
    slug = str(book.get("slug") or "")
    truth = _reader_audio_truth_doc(book, slug)
    projection = _safe_live_public_projection(truth)
    def state(status, source):
        return {"status": status, "source": source, "customer_acceptance": "UNVERIFIED"}
    return {
        **book,
        "publication_workflow": workflow,
        "admin_reporting": {
            "editorial": state("PUBLISHED" if book.get("is_published") is True else "DRAFT", "stored is_published"),
            "workflow": state("RECORDED" if valid else "UNAVAILABLE", "validated stored publication_workflow"),
            "preview": state("CONFIGURED_AVAILABLE" if projection and projection.get("preview_enabled") is True else "NOT_ADVERTISED", "existing runtime public projection; not a browser/API observation"),
            "protected_text": state("UNVERIFIED", "active authority/admission not inspected by this list"),
            "audio": state("CONFIGURED_AVAILABLE" if projection and projection.get("audio_enabled") is True else "NOT_ADVERTISED", "existing runtime audio release projection; not playback acceptance"),
            "acceptance": state("UNVERIFIED", "no end-to-end acceptance receipt joined by this list"),
        },
    }


@api.get("/admin/books/summary", response_model=List[AdminBookSummaryOut])
async def admin_list_books_summary(_=Depends(require_admin)):
    books = await db.books.find({}, {"_id": 0, "chapters.content": 0}).sort("created_at", -1).to_list(1000)
    return [_admin_book_reporting_summary(book) for book in books]


def _cover_side_admin_status(
    canonical_url: str,
    admin_url: str,
    *,
    semantic_mismatch: bool,
) -> str:
    if semantic_mismatch and admin_url and admin_url != canonical_url:
        return "UPLOADED_PENDING_CANONICAL_REVIEW"
    if semantic_mismatch:
        return "MISMATCH_REVIEW_REQUIRED"
    if canonical_url:
        return "CANONICAL_READY"
    if admin_url:
        return "UPLOADED_PENDING_CANONICAL_REVIEW"
    return "MISSING"


def _normalized_cover_slug(slug: str) -> str:
    return str(slug or "").strip().lower()


def _canonical_cover_promotion_runtime_ready(slug: str) -> bool:
    normalized = _normalized_cover_slug(slug)
    return bool(
        normalized
        and EARNALISM_CANONICAL_REPO_ROOT is not None
        and (EARNALISM_CANONICAL_REPO_ROOT / ".git").exists()
        and all(
            (
                EARNALISM_CANONICAL_REPO_ROOT
                / relative
                / "controlled_publications"
                / normalized
            ).is_dir()
            for relative in (Path("data"), Path("backend/data"))
        )
    )


def _controlled_cover_upload_eligible(slug: str, artifact: dict[str, Any]) -> bool:
    """Allow intake only for the exact approved controlled reader artifact."""
    normalized = _normalized_cover_slug(slug)
    return bool(
        normalized
        and artifact
        and _normalized_cover_slug(artifact.get("slug")) == normalized
        and can_expose_reader(artifact)
    )


def _mongo_cover_upload_eligible(book: dict[str, Any]) -> bool:
    """Preserve draft intake while enforcing rights for published Mongo books."""
    if not book:
        return False
    if not book.get("is_published"):
        return True
    return not rights_publish_blockers(book)


async def _load_cover_upload_source_or_404(slug: str) -> tuple[dict[str, Any], str]:
    """Resolve an eligible Mongo row, then authoritative controlled truth."""
    normalized = _normalized_cover_slug(slug)
    if not normalized:
        raise HTTPException(status_code=404, detail="Book not found")

    mongo_book = await db.books.find_one({"slug": normalized}, {"_id": 0})
    if mongo_book and _mongo_cover_upload_eligible(mongo_book):
        return mongo_book, "mongo"

    artifact = load_controlled_artifact_book(normalized, include_content=False)
    if artifact and _controlled_cover_upload_eligible(normalized, artifact):
        return artifact, "controlled_publication"

    if mongo_book:
        _assert_public_rights_approved(mongo_book, "Visual asset")
    if not artifact:
        raise HTTPException(status_code=404, detail="Book not found")
    raise HTTPException(
        status_code=400,
        detail={
            "message": "Visual asset cannot be uploaded without an approved controlled publication.",
            "issues": ["Canonical reader and rights approval is incomplete."],
        },
    )


@api.get("/admin/books/cover-status")
async def admin_list_book_cover_status(_=Depends(require_admin)):
    """Return the canonical Sprint 1 cover queue plus private admin candidates."""
    config = home_curation_config()
    slugs = [
        str(slug or "").strip().lower()
        for slug in config.get("sprint1_active_slugs", [])
        if str(slug or "").strip()
    ]
    admin_docs = await db.books.find(
        {"slug": {"$in": slugs}},
        {
            "_id": 0,
            "slug": 1,
            "title": 1,
            "author": 1,
            "language": 1,
            "language_code": 1,
            "is_published": 1,
            "rights_metadata": 1,
        },
    ).to_list(max(1, len(slugs)))
    candidate_docs = await db.book_cover_candidates.find(
        {"slug": {"$in": slugs}},
        {
            "_id": 0,
            "slug": 1,
            "kind": 1,
            "candidate_url": 1,
            "candidate_thumbnail_url": 1,
            "sha256": 1,
            "cloudinary_public_id": 1,
            "cloudinary_version": 1,
            "cloudinary_version_id": 1,
            "cloudinary_resource_type": 1,
            "cloudinary_format": 1,
            "audit_status": 1,
            "updated_at": 1,
            "updated_by": 1,
        },
    ).to_list(max(1, len(slugs) * 2))
    admin_by_slug = {
        str(book.get("slug") or "").strip().lower(): book
        for book in admin_docs
        if str(book.get("slug") or "").strip()
    }
    candidate_by_side = {
        (
            str(candidate.get("slug") or "").strip().lower(),
            str(candidate.get("kind") or "").strip().lower(),
        ): candidate
        for candidate in candidate_docs
        if str(candidate.get("slug") or "").strip()
        and str(candidate.get("kind") or "").strip().lower() in {"front", "back"}
    }
    curation_books = config.get("books") if isinstance(config.get("books"), dict) else {}
    rows: list[dict[str, Any]] = []

    for slug in slugs:
        artifact = load_controlled_artifact_book(slug, include_content=False) or {}
        admin_book = admin_by_slug.get(slug) or {}
        mongo_upload_eligible = _mongo_cover_upload_eligible(admin_book)
        controlled_upload_eligible = (
            not admin_book
            and _controlled_cover_upload_eligible(slug, artifact)
        )
        upload_eligibility_source = (
            "mongo"
            if mongo_upload_eligible
            else "controlled_publication"
            if controlled_upload_eligible
            else ""
        )
        front_candidate = candidate_by_side.get((slug, "front")) or {}
        back_candidate = candidate_by_side.get((slug, "back")) or {}
        curation = curation_books.get(slug) if isinstance(curation_books.get(slug), dict) else {}
        canonical_front = str(
            artifact.get("front_cover_url")
            or artifact.get("cover_url")
            or artifact.get("cover_image_url")
            or artifact.get("thumbnail_url")
            or ""
        ).strip()
        canonical_back = str(
            artifact.get("back_cover_url")
            or artifact.get("back_cover_image_url")
            or artifact.get("back_cover_thumbnail_url")
            or ""
        ).strip()
        admin_front = str(front_candidate.get("candidate_url") or "").strip()
        admin_back = str(back_candidate.get("candidate_url") or "").strip()
        exclusion_reason = str(curation.get("feature_exclusion_reason") or "").strip()
        semantic_mismatch = bool(
            curation.get("do_not_feature") is True
            and "cover" in exclusion_reason.lower()
            and "mismatch" in exclusion_reason.lower()
        )
        front_status = _cover_side_admin_status(
            canonical_front,
            admin_front,
            semantic_mismatch=semantic_mismatch,
        )
        back_status = _cover_side_admin_status(
            canonical_back,
            admin_back,
            semantic_mismatch=semantic_mismatch,
        )
        promotion_runtime_ready = _canonical_cover_promotion_runtime_ready(slug)
        rows.append(
            {
                "slug": slug,
                "title": str(artifact.get("title") or admin_book.get("title") or slug),
                "author": str(artifact.get("author") or admin_book.get("author") or ""),
                "language": str(
                    artifact.get("language")
                    or artifact.get("language_code")
                    or admin_book.get("language")
                    or admin_book.get("language_code")
                    or ""
                ),
                "canonical_front_cover_url": canonical_front,
                "canonical_back_cover_url": canonical_back,
                "admin_front_cover_url": admin_front,
                "admin_back_cover_url": admin_back,
                "admin_front_candidate_sha256": str(
                    front_candidate.get("sha256") or ""
                ),
                "admin_back_candidate_sha256": str(
                    back_candidate.get("sha256") or ""
                ),
                "front_display_url": (
                    admin_front
                    if front_status == "UPLOADED_PENDING_CANONICAL_REVIEW"
                    else canonical_front or admin_front
                ),
                "back_display_url": (
                    admin_back
                    if back_status == "UPLOADED_PENDING_CANONICAL_REVIEW"
                    else canonical_back or admin_back
                ),
                "front_status": front_status,
                "back_status": back_status,
                "cover_status": "COMPLETE"
                if front_status == back_status == "CANONICAL_READY"
                else "NEEDS_ATTENTION",
                "canonical_exclusion_reason": exclusion_reason,
                "admin_book_exists": bool(admin_book),
                "upload_eligibility_source": upload_eligibility_source,
                "can_upload": bool(upload_eligibility_source)
                and ENABLE_ADMIN_COVER_UPLOADS,
                "can_promote_front": bool(
                    ENABLE_ADMIN_COVER_PROMOTIONS
                    and promotion_runtime_ready
                    and front_candidate.get("audit_status")
                    == "ADMIN_UPLOADED_PENDING_CANONICAL_REVIEW"
                    and front_candidate.get("sha256")
                    and front_candidate.get("cloudinary_public_id")
                    and front_candidate.get("cloudinary_version")
                    and front_candidate.get("cloudinary_version_id")
                    and front_candidate.get("cloudinary_resource_type") == "image"
                    and front_candidate.get("cloudinary_format")
                ),
                "can_promote_back": bool(
                    ENABLE_ADMIN_COVER_PROMOTIONS
                    and promotion_runtime_ready
                    and back_candidate.get("audit_status")
                    == "ADMIN_UPLOADED_PENDING_CANONICAL_REVIEW"
                    and back_candidate.get("sha256")
                    and back_candidate.get("cloudinary_public_id")
                    and back_candidate.get("cloudinary_version")
                    and back_candidate.get("cloudinary_version_id")
                    and back_candidate.get("cloudinary_resource_type") == "image"
                    and back_candidate.get("cloudinary_format")
                ),
                "upload_endpoint": f"/api/admin/books/{slug}/cover",
                "promotion_endpoint": f"/api/admin/books/{slug}/cover/promote",
                "promotion_runtime_ready": promotion_runtime_ready,
                "reader_audio_release_truth_unchanged": True,
            }
        )

    rows.sort(
        key=lambda item: (
            item["cover_status"] == "COMPLETE",
            normalize_text(item["title"]).lower(),
            item["slug"],
        )
    )
    status_counts = Counter(
        status
        for row in rows
        for status in (row["front_status"], row["back_status"])
    )
    return {
        "source": {
            "truth_source": "controlled_publications",
            "scope": "sprint1",
            "active_count": len(slugs),
            "admin_cover_uploads_enabled": ENABLE_ADMIN_COVER_UPLOADS,
            "admin_cover_promotions_enabled": ENABLE_ADMIN_COVER_PROMOTIONS,
            "cloudinary_configured": _cloudinary_config_detected(),
        },
        "summary": {
            "books_total": len(rows),
            "books_complete": sum(row["cover_status"] == "COMPLETE" for row in rows),
            "books_needing_attention": sum(
                row["cover_status"] != "COMPLETE" for row in rows
            ),
            "side_status_counts": dict(status_counts),
        },
        "books": rows,
    }


@api.get("/admin/books/{slug}", response_model=Book)
async def admin_get_book(slug: str, _=Depends(require_admin)):
    return await _load_book_or_404(slug)


@api.get("/admin/rights/reports/{filename}")
async def admin_rights_report(filename: str, _=Depends(require_admin)):
    report_kind = next((kind for kind, expected in RIGHTS_REPORT_FILENAMES.items() if expected == filename), "")
    if not report_kind:
        raise HTTPException(status_code=404, detail="Unknown rights report")
    books = await db.books.find({}, {"_id": 0, "chapters.content": 0}).sort("created_at", -1).to_list(5000)
    rows = rights_report_rows(books, report_kind)
    return Response(
        rights_report_csv(rows),
        media_type="text/csv",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@api.post("/upload_docx")
async def admin_upload_docx_validator(
    request: Request,
    docx_file: UploadFile = File(...),
    front_cover: Optional[UploadFile] = File(default=None),
    back_cover: Optional[UploadFile] = File(default=None),
    confirm_expensive_job: bool = False,
    admin=Depends(require_admin),
):
    _require_expensive_job_enabled(
        "book_rendering_jobs",
        enabled=ENABLE_BOOK_RENDERING_JOBS,
        confirm_expensive_job=confirm_expensive_job,
    )
    if front_cover or back_cover:
        _require_expensive_job_enabled(
            "cover_generation",
            enabled=ENABLE_COVER_GENERATION,
            confirm_expensive_job=confirm_expensive_job,
        )
    async with _expensive_job_slot("book_rendering_jobs"):
        return await _process_docx_upload(
            docx_file=docx_file,
            request=request,
            admin=admin,
            front_cover=front_cover,
            back_cover=back_cover,
        )


@api.post("/admin/books/import-template")
@_public_metadata_mutation
async def admin_import_book_template(
    request: Request,
    docx_file: UploadFile = File(...),
    front_cover: Optional[UploadFile] = File(default=None),
    back_cover: Optional[UploadFile] = File(default=None),
    confirm_expensive_job: bool = False,
    admin=Depends(require_admin),
):
    _require_expensive_job_enabled(
        "book_rendering_jobs",
        enabled=ENABLE_BOOK_RENDERING_JOBS,
        confirm_expensive_job=confirm_expensive_job,
    )
    if front_cover or back_cover:
        _require_expensive_job_enabled(
            "cover_generation",
            enabled=ENABLE_COVER_GENERATION,
            confirm_expensive_job=confirm_expensive_job,
        )
    async with _expensive_job_slot("book_rendering_jobs"):
        return await _process_docx_upload(
            docx_file=docx_file,
            request=request,
            admin=admin,
            front_cover=front_cover,
            back_cover=back_cover,
        )


@api.get("/credits/report")
async def credits_report(user_id: str, format: str = "json", _=Depends(require_admin)):
    requested_user = _sanitize_docx_plain(user_id, 160)
    if not requested_user:
        raise HTTPException(status_code=400, detail="user_id is required")
    rows = await db.credit_log.find({"user_id": requested_user}, {"_id": 0}).sort("timestamp", -1).to_list(1000)
    total = round(sum(float(row.get("credits_used", 0) or 0) for row in rows), 4)
    if format.lower() == "csv":
        headers = ["timestamp", "user_id", "session_id", "file_name", "operation_type", "task", "units", "credits_used", "upload_id"]
        lines = [",".join(headers)]
        for row in rows:
            line = []
            for header in headers:
                value = str(row.get(header, "")).replace('"', '""')
                line.append(f'"{value}"')
            lines.append(",".join(line))
        return Response(
            "\n".join(lines),
            media_type="text/csv",
            headers={"Content-Disposition": f'attachment; filename="earnalism-credit-report-{requested_user}.csv"'},
        )
    return {
        "user_id": requested_user,
        "total_credits_used": total,
        "records": rows,
        "generated_at": now_iso(),
    }


# ---------- Admin: Chapters (manual paste only for Phase 1) ----------
async def _load_book_or_404(slug: str) -> dict:
    doc = await db.books.find_one({"slug": slug}, {"_id": 0})
    if not doc:
        raise HTTPException(status_code=404, detail="Book not found")
    return doc


async def _sync_canonical_book_workflow(slug: str) -> None:
    """Rebuild canonical publication truth after a book document mutation."""
    current = await db.books.find_one({"slug": slug}, {"_id": 0})
    if not current:
        return
    await db.books.update_one(
        {"slug": slug},
        {"$set": {"publication_workflow": canonical_update(current)}},
    )

@api.post("/admin/books/{slug}/chapters", response_model=Book)
@_public_metadata_mutation
async def admin_add_chapter(slug: str, payload: ChapterIn, _=Depends(require_admin)):
    book = await _load_book_or_404(slug)
    _assert_public_rights_approved(book, "Source text")
    existing = book.get("chapters", []) or []
    next_order = max([c.get("order", 0) for c in existing], default=-1) + 1
    title = normalize_text(payload.title).strip()
    if not title:
        raise HTTPException(status_code=400, detail="Chapter title is required")
    content, warnings = _manual_content_to_render_html(payload.content)
    chapter = Chapter(
        title=title,
        content=content,
        order=next_order,
        is_preview=payload.is_preview,
        processing_status="ready",
        processing_warnings=warnings,
        updated_at=now_iso(),
    ).model_dump()
    await db.books.update_one({"slug": slug}, {"$push": {"chapters": chapter}})
    await _sync_canonical_book_workflow(slug)
    return await _load_book_or_404(slug)

@api.put("/admin/books/{slug}/chapters/reorder", response_model=Book)
@_public_metadata_mutation
async def admin_reorder_chapters(slug: str, payload: ChapterReorderIn, _=Depends(require_admin)):
    book = await _load_book_or_404(slug)
    existing = {c["id"]: c for c in (book.get("chapters") or [])}
    if set(payload.ids) != set(existing.keys()):
        raise HTTPException(status_code=400, detail="Reorder ids must match existing chapter ids exactly")
    reordered = []
    for i, cid in enumerate(payload.ids):
        c = dict(existing[cid])
        c["order"] = i
        reordered.append(c)
    await db.books.update_one({"slug": slug}, {"$set": {"chapters": reordered}})
    await _sync_canonical_book_workflow(slug)
    return await _load_book_or_404(slug)

@api.put("/admin/books/{slug}/chapters/{cid}", response_model=Book)
@_public_metadata_mutation
async def admin_update_chapter(slug: str, cid: str, payload: ChapterIn, _=Depends(require_admin)):
    book = await _load_book_or_404(slug)
    _assert_public_rights_approved(book, "Source text")
    title = normalize_text(payload.title).strip()
    if not title:
        raise HTTPException(status_code=400, detail="Chapter title is required")
    content, warnings = _manual_content_to_render_html(payload.content)
    res = await db.books.update_one(
        {"slug": slug, "chapters.id": cid},
        {"$set": {
            "chapters.$.title": title,
            "chapters.$.content": content,
            "chapters.$.is_preview": payload.is_preview,
            "chapters.$.processing_status": "ready",
            "chapters.$.processing_error": "",
            "chapters.$.processing_warnings": warnings,
            "chapters.$.updated_at": now_iso(),
        }},
    )
    if res.matched_count == 0:
        raise HTTPException(status_code=404, detail="Chapter not found")
    await _sync_canonical_book_workflow(slug)
    return await _load_book_or_404(slug)

@api.delete("/admin/books/{slug}/chapters/{cid}", response_model=Book)
@_public_metadata_mutation
async def admin_delete_chapter(slug: str, cid: str, _=Depends(require_admin)):
    await _load_book_or_404(slug)
    res = await db.books.update_one({"slug": slug}, {"$pull": {"chapters": {"id": cid}}})
    if res.modified_count == 0:
        raise HTTPException(status_code=404, detail="Chapter not found")
    await _sync_canonical_book_workflow(slug)
    return await _load_book_or_404(slug)


# ---------- Admin: Cloudinary uploads ----------
# Cloudinary setup is lazy — failed imports are surfaced at request time
# rather than blocking app boot when the optional deps aren't installed yet.
_CLOUDINARY_INITIALIZED = False

def _ensure_cloudinary():
    global _CLOUDINARY_INITIALIZED
    if _CLOUDINARY_INITIALIZED:
        return
    try:
        from config.cloudinary import init_cloudinary  # type: ignore
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Image pipeline unavailable: {e}")
    init_cloudinary()
    _CLOUDINARY_INITIALIZED = True


def _process_book_cover_candidate(body: bytes, asset_id: str, *, kind: str) -> dict:
    """Upload a uniquely namespaced review candidate without replacing canonical art."""
    try:
        from utils.content_processor import process_book_cover  # type: ignore
    except ImportError:  # pragma: no cover - supports package-style test imports
        from backend.utils.content_processor import process_book_cover  # type: ignore
    return process_book_cover(body, asset_id, kind=kind)


def _fetch_immutable_cover_bytes(url: str, max_bytes: int) -> bytes:
    """Fetch one already-validated immutable Cloudinary object within a hard cap."""
    request = UrlRequest(
        url,
        headers={
            "Accept": "image/avif,image/webp,image/png,image/jpeg",
            "User-Agent": "EarnalismCoverPromotion/1.0",
        },
        method="GET",
    )
    with urlopen(request, timeout=20) as response:
        final_url = str(response.geturl() or "")
        if final_url != url:
            raise CoverPromotionError("Immutable cover download redirected unexpectedly.")
        declared_size = response.headers.get("Content-Length")
        if declared_size:
            try:
                if int(declared_size) > max_bytes:
                    raise CoverPromotionError("Remote cover exceeds the upload size limit.")
            except ValueError as exc:
                raise CoverPromotionError("Remote cover size metadata is invalid.") from exc
        body = response.read(max_bytes + 1)
    if len(body) > max_bytes:
        raise CoverPromotionError("Remote cover exceeds the upload size limit.")
    if not body:
        raise CoverPromotionError("Remote cover is empty.")
    return body


async def _revert_cover_promotion_claim(
    *,
    candidate_id: str,
    candidate_sha256: str,
    event_id: str,
) -> bool:
    reverted = await db.book_cover_candidates.update_one(
        {
            "_id": candidate_id,
            "sha256": candidate_sha256,
            "audit_status": "CANONICAL_PROMOTION_IN_PROGRESS",
            "promotion_claim.event_id": event_id,
        },
        {
            "$set": {
                "audit_status": "ADMIN_UPLOADED_PENDING_CANONICAL_REVIEW",
            },
            "$unset": {"promotion_claim": ""},
        },
    )
    return int(getattr(reverted, "matched_count", 0) or 0) == 1


async def _update_cover_promotion_audit(
    *,
    event_id: str,
    status: str,
    expected_status: str = "canonical_promotion_in_progress",
    fields: Optional[dict[str, Any]] = None,
) -> bool:
    """Best-effort transition for an audit intent that already exists."""
    update_fields = {
        "status": status,
        **dict(fields or {}),
    }
    try:
        updated = await db.admin_upload_audit.update_one(
            {
                "id": event_id,
                "status": expected_status,
            },
            {"$set": update_fields},
        )
    except Exception:
        logger.exception(
            "Cover promotion audit transition failed event=%s status=%s",
            event_id,
            status,
        )
        return False
    return int(getattr(updated, "matched_count", 0) or 0) == 1


async def _invalidate_cover_promotion_caches(
    *,
    slug: str,
    kind: str,
    event_id: str,
) -> bool:
    """Attempt both canonical and public cache invalidations after a commit."""
    failures: list[str] = []
    try:
        clear_controlled_artifact_caches()
    except Exception as exc:
        failures.append(f"controlled:{type(exc).__name__}")
        logger.exception(
            "Controlled artifact cache invalidation failed for %s/%s event=%s",
            slug,
            kind,
            event_id,
        )
    try:
        await _public_cache_clear()
    except Exception as exc:
        failures.append(f"public:{type(exc).__name__}")
        logger.exception(
            "Public cache invalidation failed for %s/%s event=%s",
            slug,
            kind,
            event_id,
        )
    return not failures


_ALLOWED_COVER_TYPES = {"image/jpeg", "image/png", "image/webp"}
_ALLOWED_CHAPTER_EXTS = {"docx", "md", "markdown", "html", "txt"}


@api.post("/admin/books/{slug}/cover")
async def admin_upload_cover(
    slug: str,
    kind: str = "front",
    confirm_expensive_job: bool = False,
    file: UploadFile = File(...),
    admin=Depends(require_admin),
):
    _require_expensive_job_enabled(
        "admin_cover_uploads",
        enabled=ENABLE_ADMIN_COVER_UPLOADS,
        confirm_expensive_job=confirm_expensive_job,
    )
    async with _expensive_job_slot("admin_cover_uploads"):
        try:
            cover_kind = canonical_cover_kind(kind)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))
        body = await file.read()
        try:
            validation = validate_book_cover(
                body,
                file.content_type or "",
                ADMIN_MEDIA_UPLOAD_MAX_BYTES,
            )
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))
        book, upload_eligibility_source = await _load_cover_upload_source_or_404(slug)
        resolved_slug = _normalized_cover_slug(book.get("slug") or slug)
        _ensure_cloudinary()
        try:
            candidate_asset_id = content_addressed_cover_candidate_asset_id(
                resolved_slug,
                validation["sha256"],
            )
            result = _process_book_cover_candidate(
                body,
                candidate_asset_id,
                kind=cover_kind,
            )
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Cover processing failed: {e}")

        updated_at = now_iso()
        updated_by = str(admin.get("email") or admin.get("sub") or "admin")[:180]
        candidate = build_private_cover_candidate(
            resolved_slug,
            cover_kind,
            result,
            validation,
            updated_at=updated_at,
            updated_by=updated_by,
        )
        try:
            await db.book_cover_candidates.update_one(
                {
                    "_id": f"{resolved_slug}:{cover_kind}",
                    "audit_status": {
                        "$ne": "CANONICAL_PROMOTION_IN_PROGRESS",
                    },
                },
                {"$set": candidate},
                upsert=True,
            )
        except DuplicateKeyError:
            raise HTTPException(
                status_code=409,
                detail="Cover candidate is currently being promoted.",
            )
        await db.admin_upload_audit.insert_one(
            {
                "id": str(uuid.uuid4()),
                "operation_type": "book_cover_upload",
                "admin_user_id": str(admin.get("sub") or ""),
                "admin_email": str(admin.get("email") or ""),
                "slug": resolved_slug,
                "kind": cover_kind,
                "upload_eligibility_source": upload_eligibility_source,
                "file_name": _safe_storage_filename(file.filename or f"{cover_kind}-cover"),
                "content_type": str(file.content_type or ""),
                "size_bytes": validation["bytes"],
                "sha256": validation["sha256"],
                "width": validation["width"],
                "height": validation["height"],
                "cover_url": result["cover_url"],
                "cloudinary_public_id": result.get("cloudinary_public_id"),
                "cloudinary_version": result.get("cloudinary_version"),
                "cloudinary_version_id": result.get("cloudinary_version_id"),
                "cloudinary_format": result.get("cloudinary_format"),
                "status": "uploaded_pending_canonical_review",
                "reader_audio_release_truth_unchanged": True,
                "created_at": updated_at,
            }
        )
        return {
            "success": True,
            "kind": cover_kind,
            "upload_eligibility_source": upload_eligibility_source,
            **result,
            "validation": validation,
            "cover_audit_status": "ADMIN_UPLOADED_PENDING_CANONICAL_REVIEW",
            "reader_audio_release_truth_unchanged": True,
        }


@api.post("/admin/books/{slug}/cover/promote")
@_public_metadata_mutation
async def admin_promote_cover(
    slug: str,
    payload: CoverPromotionIn,
    admin=Depends(require_admin),
):
    if not ENABLE_ADMIN_COVER_PROMOTIONS:
        raise HTTPException(
            status_code=503,
            detail="Canonical cover promotion is disabled.",
        )
    try:
        cover_kind = canonical_cover_kind(payload.kind)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    if (
        payload.approval_decision != COVER_APPROVAL_DECISION
        or payload.editorial_approved is not True
        or payload.rights_cleared is not True
    ):
        raise HTTPException(
            status_code=400,
            detail=(
                "Explicit editorial approval, cover-rights clearance, and "
                "canonical-cover approval are required."
            ),
        )

    book, upload_eligibility_source = await _load_cover_upload_source_or_404(slug)
    resolved_slug = _normalized_cover_slug(book.get("slug") or slug)
    candidate_id = f"{resolved_slug}:{cover_kind}"
    expected_candidate_sha256 = payload.candidate_sha256.lower()
    if not _canonical_cover_promotion_runtime_ready(resolved_slug):
        raise HTTPException(
            status_code=503,
            detail="Canonical cover promotion requires both controlled publication mirrors.",
        )
    candidate = await db.book_cover_candidates.find_one(
        {"_id": candidate_id}
    )
    if not candidate:
        raise HTTPException(status_code=404, detail="Cover candidate not found.")
    approved_at = now_iso()
    approved_by = str(admin.get("email") or admin.get("sub") or "admin")[:180]
    event_id = str(uuid.uuid4())
    try:
        identity = validate_immutable_candidate(candidate)
    except CoverPromotionError as exc:
        raise HTTPException(status_code=409, detail=str(exc))

    claim_result = await db.book_cover_candidates.update_one(
        {
            "_id": candidate_id,
            "sha256": expected_candidate_sha256,
            "audit_status": "ADMIN_UPLOADED_PENDING_CANONICAL_REVIEW",
        },
        {
            "$set": {
                "audit_status": "CANONICAL_PROMOTION_IN_PROGRESS",
                "promotion_claim": {
                    "event_id": event_id,
                    "candidate_sha256": expected_candidate_sha256,
                    "claimed_at": approved_at,
                    "claimed_by": approved_by,
                },
            }
        },
    )
    if int(getattr(claim_result, "matched_count", 0) or 0) != 1:
        raise HTTPException(
            status_code=409,
            detail="Cover candidate changed or is already being promoted.",
        )

    audit_intent = {
        "id": event_id,
        "operation_type": "book_cover_canonical_promotion",
        "admin_user_id": str(admin.get("sub") or ""),
        "admin_email": str(admin.get("email") or ""),
        "slug": resolved_slug,
        "kind": cover_kind,
        "upload_eligibility_source": upload_eligibility_source,
        "candidate_sha256": expected_candidate_sha256,
        "cloudinary_public_id": identity["public_id"],
        "cloudinary_version": identity["version"],
        "cloudinary_version_id": identity["version_id"],
        "approval_decision": COVER_APPROVAL_DECISION,
        "approval_note": payload.approval_note,
        "rights_basis": payload.rights_basis,
        "status": "canonical_promotion_in_progress",
        "reader_audio_release_truth_unchanged": True,
        "created_at": approved_at,
    }
    try:
        await db.admin_upload_audit.insert_one(audit_intent)
    except Exception as exc:
        claim_reverted = await _revert_cover_promotion_claim(
            candidate_id=candidate_id,
            candidate_sha256=expected_candidate_sha256,
            event_id=event_id,
        )
        if not claim_reverted:
            logger.error(
                "Cover promotion audit-intent failure also lost claim rollback "
                "for %s/%s event=%s",
                resolved_slug,
                cover_kind,
                event_id,
            )
            raise HTTPException(
                status_code=409,
                detail=(
                    "Canonical mutation was not attempted, but the audit intent "
                    "and Mongo claim could not both be reconciled; operator "
                    "review is required."
                ),
            )
        logger.exception(
            "Cover promotion audit intent failed for %s/%s",
            resolved_slug,
            cover_kind,
        )
        raise HTTPException(
            status_code=502,
            detail=(
                "Canonical mutation was not attempted because its durable audit "
                f"intent failed: {type(exc).__name__}"
            ),
        )

    try:
        remote_bytes = await asyncio.to_thread(
            _fetch_immutable_cover_bytes,
            identity["url"],
            ADMIN_MEDIA_UPLOAD_MAX_BYTES,
        )
        promotion = await asyncio.to_thread(
            promote_cover_candidate,
            repo_root=EARNALISM_CANONICAL_REPO_ROOT,
            slug=resolved_slug,
            kind=cover_kind,
            candidate=candidate,
            remote_bytes=remote_bytes,
            expected_candidate_sha256=payload.candidate_sha256,
            approval_decision=payload.approval_decision,
            editorial_approved=payload.editorial_approved,
            rights_cleared=payload.rights_cleared,
            approval_note=payload.approval_note,
            rights_basis=payload.rights_basis,
            event_id=event_id,
            approved_at=approved_at,
            approved_by=approved_by,
            max_bytes=ADMIN_MEDIA_UPLOAD_MAX_BYTES,
        )
    except CoverPromotionError as exc:
        claim_reverted = await _revert_cover_promotion_claim(
            candidate_id=candidate_id,
            candidate_sha256=expected_candidate_sha256,
            event_id=event_id,
        )
        failure_status = (
            "canonical_promotion_failed"
            if claim_reverted
            else "canonical_promotion_failed_claim_revert_conflict"
        )
        await _update_cover_promotion_audit(
            event_id=event_id,
            status=failure_status,
            fields={
                "failure_type": type(exc).__name__,
                "failure_detail": str(exc)[:1000],
                "failed_at": now_iso(),
            },
        )
        if not claim_reverted:
            logger.error(
                "Cover promotion claim rollback CAS failed for %s/%s event=%s",
                resolved_slug,
                cover_kind,
                event_id,
            )
            raise HTTPException(
                status_code=409,
                detail=(
                    "Cover promotion failed and its Mongo claim could not be "
                    "reverted; operator review is required."
                ),
            )
        raise HTTPException(status_code=409, detail=str(exc))
    except Exception as exc:
        claim_reverted = await _revert_cover_promotion_claim(
            candidate_id=candidate_id,
            candidate_sha256=expected_candidate_sha256,
            event_id=event_id,
        )
        failure_status = (
            "canonical_promotion_failed"
            if claim_reverted
            else "canonical_promotion_failed_claim_revert_conflict"
        )
        await _update_cover_promotion_audit(
            event_id=event_id,
            status=failure_status,
            fields={
                "failure_type": type(exc).__name__,
                "failed_at": now_iso(),
            },
        )
        if not claim_reverted:
            logger.error(
                "Cover promotion claim rollback CAS failed for %s/%s event=%s",
                resolved_slug,
                cover_kind,
                event_id,
            )
            raise HTTPException(
                status_code=409,
                detail=(
                    "Cover promotion failed and its Mongo claim could not be "
                    "reverted; operator review is required."
                ),
            )
        logger.exception("Canonical cover promotion failed for %s/%s", resolved_slug, cover_kind)
        raise HTTPException(
            status_code=502,
            detail=f"Canonical cover promotion failed: {type(exc).__name__}",
        )

    finalized = await db.book_cover_candidates.update_one(
        {
            "_id": candidate_id,
            "sha256": expected_candidate_sha256,
            "audit_status": "CANONICAL_PROMOTION_IN_PROGRESS",
            "promotion_claim.event_id": event_id,
        },
        {
            "$set": {
                "audit_status": "CANONICAL_PROMOTED",
                "canonical_url": promotion["canonical_cover_url"],
                "promotion_event_id": promotion["event_id"],
                "promoted_at": approved_at,
                "promoted_by": approved_by,
            },
            "$unset": {"promotion_claim": ""},
        },
    )
    if int(getattr(finalized, "matched_count", 0) or 0) != 1:
        caches_invalidated = await _invalidate_cover_promotion_caches(
            slug=resolved_slug,
            kind=cover_kind,
            event_id=event_id,
        )
        await _update_cover_promotion_audit(
            event_id=event_id,
            status="canonical_mutation_committed_candidate_finalize_conflict",
            fields={
                "canonical_cover_url": promotion["canonical_cover_url"],
                "candidate_sha256": promotion["candidate_sha256"],
                "remote_sha256": promotion["remote_sha256"],
                "cache_invalidation_succeeded": caches_invalidated,
                "operator_review_required": True,
                "completed_at": now_iso(),
            },
        )
        raise HTTPException(
            status_code=409,
            detail=(
                "Cover promotion completed but candidate finalization lost its "
                "compare-and-swap claim; operator review is required."
            ),
        )
    caches_invalidated = await _invalidate_cover_promotion_caches(
        slug=resolved_slug,
        kind=cover_kind,
        event_id=event_id,
    )
    if not caches_invalidated:
        await _update_cover_promotion_audit(
            event_id=event_id,
            status="canonical_promoted_cache_invalidation_failed",
            fields={
                "canonical_cover_url": promotion["canonical_cover_url"],
                "candidate_sha256": promotion["candidate_sha256"],
                "remote_sha256": promotion["remote_sha256"],
                "operator_review_required": True,
                "completed_at": now_iso(),
            },
        )
        raise HTTPException(
            status_code=409,
            detail=(
                "Cover promotion completed, but cache invalidation failed; "
                "do not retry automatically and request operator review."
            ),
        )
    audit_finalized = await _update_cover_promotion_audit(
        event_id=event_id,
        status="canonical_promoted",
        fields={
            "canonical_cover_url": promotion["canonical_cover_url"],
            "candidate_sha256": promotion["candidate_sha256"],
            "remote_sha256": promotion["remote_sha256"],
            "cache_invalidation_succeeded": True,
            "completed_at": now_iso(),
        },
    )
    if not audit_finalized:
        raise HTTPException(
            status_code=409,
            detail=(
                "Cover promotion completed and caches were invalidated, but "
                "durable audit finalization failed; do not retry automatically "
                "and request operator review."
            ),
        )
    return {
        "success": True,
        **promotion,
        "cover_audit_status": "CANONICAL_PROMOTED",
    }


@api.post("/admin/books/{slug}/chapters/{chapter_id}/upload")
@_public_metadata_mutation
async def admin_upload_chapter_file(
    slug: str,
    chapter_id: str,
    confirm_expensive_job: bool = False,
    file: UploadFile = File(...),
    _=Depends(require_admin),
):
    _require_expensive_job_enabled(
        "book_rendering_jobs",
        enabled=ENABLE_BOOK_RENDERING_JOBS,
        confirm_expensive_job=confirm_expensive_job,
    )
    async with _expensive_job_slot("book_rendering_jobs"):
        ext = (file.filename or "").rsplit(".", 1)[-1].lower()
        if ext not in _ALLOWED_CHAPTER_EXTS:
            raise HTTPException(status_code=400, detail="Unsupported chapter format")
        body = await file.read()
        if len(body) > CHAPTER_UPLOAD_MAX_BYTES:
            raise HTTPException(status_code=400, detail=f"Chapter file must be under {CHAPTER_UPLOAD_MAX_BYTES} bytes")
        book = await _load_book_or_404(slug)
        _assert_public_rights_approved(book, "Source text")
        chapters = book.get("chapters") or []
        target = next((c for c in chapters if c.get("id") == chapter_id), None)
        if not target:
            raise HTTPException(status_code=404, detail="Chapter not found")
        _ensure_cloudinary()
        try:
            from utils.content_processor import process_chapter_content  # type: ignore
        except Exception as e:
            raise HTTPException(status_code=503, detail=f"Content pipeline unavailable: {e}")
        started_at = now_iso()
        await db.books.update_one(
            {"slug": slug, "chapters.id": chapter_id},
            {"$set": {
                "chapters.$.processing_status": "processing",
                "chapters.$.processing_error": "",
                "chapters.$.processing_warnings": [],
                "chapters.$.source_filename": file.filename or "chapter",
                "chapters.$.uploaded_at": started_at,
                "chapters.$.updated_at": started_at,
            }},
        )
        try:
            result = process_chapter_content(body, file.filename or "chapter", book.get("id") or slug)
        except Exception as e:
            await db.books.update_one(
                {"slug": slug, "chapters.id": chapter_id},
                {"$set": {
                    "chapters.$.processing_status": "failed",
                    "chapters.$.processing_error": str(e),
                    "chapters.$.updated_at": now_iso(),
                }},
            )
            raise HTTPException(status_code=400, detail=f"Chapter processing failed: {e}")

        warnings = result.get("warnings", [])
        new_chapters = []
        for c in chapters:
            if c.get("id") == chapter_id:
                c = dict(c)
                c["content"] = result["content_html"]
                c["has_images"] = result["has_images"]
                c["image_count"] = result["image_count"]
                c["word_count"] = result["word_count"]
                c["reading_minutes"] = result["reading_minutes"]
                c["language_hint"] = result.get("language_hint", "")
                c["processing_status"] = "ready"
                c["processing_error"] = ""
                c["processing_warnings"] = warnings
                c["source_filename"] = file.filename or "chapter"
                c["uploaded_at"] = started_at
                c["updated_at"] = now_iso()
            new_chapters.append(c)
        await db.books.update_one({"slug": slug}, {"$set": {"chapters": new_chapters}})
        await _sync_canonical_book_workflow(slug)
        return {
            "success": True,
            "processing_status": "ready",
            "word_count": result["word_count"],
            "reading_minutes": result["reading_minutes"],
            "has_images": result["has_images"],
            "image_count": result["image_count"],
            "language_hint": result.get("language_hint", ""),
            "warnings": warnings,
            "preview_html": result["content_html"],
        }


# ---------- Admin: Image upload (generic — for blog editor) ----------
@api.post("/admin/upload/image")
async def admin_upload_image(
    file: UploadFile = File(...),
    confirm_expensive_job: bool = False,
    _=Depends(require_admin),
):
    _require_expensive_job_enabled(
        "admin_media_uploads",
        enabled=ENABLE_ADMIN_MEDIA_UPLOADS or ENABLE_JOURNAL_MEDIA_UPLOADS,
        confirm_expensive_job=confirm_expensive_job,
    )
    async with _expensive_job_slot("admin_media_uploads"):
        if file.content_type not in _ALLOWED_COVER_TYPES:
            raise HTTPException(status_code=400, detail="Unsupported image type")
        body = await file.read()
        try:
            validation = validate_raster_upload(body, file.content_type or "", ADMIN_MEDIA_UPLOAD_MAX_BYTES)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        _ensure_cloudinary()
        try:
            from config.cloudinary import upload_image  # type: ignore
        except Exception as e:
            raise HTTPException(status_code=503, detail=f"Image pipeline unavailable: {e}")
        result = upload_image(body, folder="earnalism/journal")
    return {"url": result["url"], "width": validation["width"], "height": validation["height"]}


# ---------- Admin: Categories ----------
@api.post("/admin/categories", response_model=Category)
@_public_metadata_mutation
async def admin_create_cat(payload: CategoryIn, _=Depends(require_admin)):
    slug = slugify(payload.slug or payload.name)
    if await db.categories.find_one({"slug": slug}):
        raise HTTPException(status_code=400, detail="Slug already exists")
    cat = Category(slug=slug, **{k: v for k, v in payload.model_dump().items() if k != "slug"})
    await db.categories.insert_one(cat.model_dump())
    return cat

@api.put("/admin/categories/{slug}", response_model=Category)
@_public_metadata_mutation
async def admin_update_cat(slug: str, payload: CategoryIn, _=Depends(require_admin)):
    existing = await db.categories.find_one({"slug": slug}, {"_id": 0})
    if not existing:
        raise HTTPException(status_code=404, detail="Category not found")
    update = payload.model_dump()
    update["slug"] = slug  # keep slug stable
    await db.categories.update_one({"slug": slug}, {"$set": update})
    return await db.categories.find_one({"slug": slug}, {"_id": 0})

@api.delete("/admin/categories/{slug}")
@_public_metadata_mutation
async def admin_delete_cat(slug: str, _=Depends(require_admin)):
    res = await db.categories.delete_one({"slug": slug})
    return {"deleted": res.deleted_count}


# ---------- Admin: Blog ----------
@api.post("/admin/blog", response_model=BlogPost)
async def admin_create_post(payload: BlogPostIn, _=Depends(require_admin)):
    slug = slugify(payload.slug or payload.title)
    if await db.blog_posts.find_one({"slug": slug}):
        raise HTTPException(status_code=400, detail="Slug already exists")
    values = payload.model_dump()
    values["content_html"] = sanitize_journal_html(values.get("content_html"))
    post = BlogPost(slug=slug, **{k: v for k, v in values.items() if k != "slug"})
    await db.blog_posts.insert_one(post.model_dump())
    await _public_cache_clear(public_metadata=False)
    return post

@api.put("/admin/blog/{slug}", response_model=BlogPost)
async def admin_update_post(slug: str, payload: BlogPostIn, _=Depends(require_admin)):
    existing = await db.blog_posts.find_one({"slug": slug}, {"_id": 0})
    if not existing:
        raise HTTPException(status_code=404, detail="Post not found")
    update = payload.model_dump()
    update["content_html"] = sanitize_journal_html(update.get("content_html"))
    update["updated_at"] = now_iso()
    update["slug"] = slug
    await db.blog_posts.update_one({"slug": slug}, {"$set": update})
    await _public_cache_clear(public_metadata=False)
    return await db.blog_posts.find_one({"slug": slug}, {"_id": 0})

@api.delete("/admin/blog/{slug}")
async def admin_delete_post(slug: str, _=Depends(require_admin)):
    res = await db.blog_posts.delete_one({"slug": slug})
    await _public_cache_clear(public_metadata=False)
    return {"deleted": res.deleted_count}

@api.get("/admin/blog", response_model=List[BlogPost])
async def admin_list_posts(_=Depends(require_admin)):
    return await db.blog_posts.find({}, {"_id": 0}).sort("created_at", -1).to_list(1000)


# ---------- Admin: Submissions ----------
@api.get("/admin/newsletter")
async def admin_newsletter(_=Depends(require_admin)):
    return await db.newsletter.find({}, {"_id": 0}).sort("created_at", -1).to_list(2000)

@api.get("/admin/contacts")
async def admin_contacts(_=Depends(require_admin)):
    return await db.contacts.find({}, {"_id": 0}).sort("created_at", -1).to_list(2000)


@api.patch("/admin/contacts/{cid}/status")
async def admin_set_contact_status(cid: str, payload: ContactStatusIn, _=Depends(require_admin)):
    if payload.status not in VALID_CONTACT_STATUSES:
        raise HTTPException(status_code=400, detail="Invalid status")
    res = await db.contacts.update_one(
        {"id": cid},
        {"$set": {"status": payload.status, "updated_at": now_iso()}},
    )
    if res.matched_count == 0:
        raise HTTPException(status_code=404, detail="Contact not found")
    return {"ok": True, "id": cid, "status": payload.status}


# ---------- Admin: Settings (social) ----------
@api.put("/admin/settings/social")
@_public_metadata_mutation
async def admin_set_social(payload: SocialIn, _=Depends(require_admin)):
    data = payload.model_dump()
    await db.settings.update_one(
        {"key": "social"},
        {"$set": {"key": "social", **data}},
        upsert=True,
    )
    return {"ok": True, **data}


# ---------- Admin: Settings (brand identity) ----------
@api.post("/admin/settings/brand/logo")
async def admin_upload_brand_logo(
    confirm_expensive_job: bool = False,
    file: UploadFile = File(...),
    _=Depends(require_admin),
):
    """Stage a Canva-exported logo in Cloudinary for an authenticated admin preview."""
    _require_expensive_job_enabled(
        "admin_media_uploads",
        enabled=ENABLE_ADMIN_MEDIA_UPLOADS,
        confirm_expensive_job=confirm_expensive_job,
    )
    async with _expensive_job_slot("admin_media_uploads"):
        body = await file.read()
        try:
            image_meta = validate_brand_logo(
                body,
                file.content_type or "",
                ADMIN_MEDIA_UPLOAD_MAX_BYTES,
            )
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

        _ensure_cloudinary()
        try:
            from config.cloudinary import upload_image  # type: ignore
        except Exception as exc:
            raise HTTPException(status_code=503, detail=f"Image pipeline unavailable: {exc}")
        result = upload_image(body, folder="earnalism/brand")

    return {
        "ok": True,
        "url": result["url"],
        "public_id": result.get("public_id"),
        **image_meta,
    }


@api.put("/admin/settings/brand")
@_public_metadata_mutation
async def admin_set_brand(payload: BrandIn, _=Depends(require_admin)):
    data = payload.model_dump()
    await db.settings.update_one(
        {"key": "brand"},
        {"$set": {"key": "brand", **data}},
        upsert=True,
    )
    await _public_cache_clear()
    return {"ok": True, **data}


# ---------- Admin: Featured ----------
@api.put("/admin/featured")
@_public_metadata_mutation
async def admin_set_featured(payload: FeaturedIn, _=Depends(require_admin)):
    book = await db.books.find_one({"slug": payload.book_slug}, {"_id": 0})
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    await db.settings.update_one(
        {"key": "featured_book"},
        {"$set": {"key": "featured_book", "book_slug": payload.book_slug}},
        upsert=True,
    )
    return {"ok": True, "book_slug": payload.book_slug}


# ---------- Reader User: Auth ----------
@api.post("/users/signup", response_model=UserAuthOut)
async def user_signup(payload: UserSignupIn, request: Request, response: Response):
    name = payload.name.strip()
    email = payload.email.lower().strip()
    if not name:
        raise HTTPException(status_code=400, detail="Name is required")
    if len(payload.password) < 8:
        raise HTTPException(status_code=400, detail="Password must be at least 8 characters")
    if await db.users.find_one({"email": email}):
        raise HTTPException(status_code=400, detail="An account with this email already exists")
    doc = {
        "id": str(uuid.uuid4()),
        "name": name,
        "email": email,
        "password_hash": hash_password(payload.password),
        "role": "user",
        "auth_provider": "email",
        "reading_seconds_balance": 0,
        "status": "active",
        "created_at": now_iso(),
    }
    try:
        await db.users.insert_one(doc)
    except DuplicateKeyError as exc:
        details = exc.details if isinstance(exc.details, dict) else {}
        pattern = details.get("keyPattern")
        if (
            isinstance(pattern, dict) and set(pattern) == {"email"}
            and isinstance(pattern["email"], int)
            and not isinstance(pattern["email"], bool)
            and pattern["email"] == 1
        ):
            raise HTTPException(status_code=400, detail="An account with this email already exists") from exc
        raise
    token = await _create_user_session(doc, request, response)
    return UserAuthOut(token=token, user=UserOut(**_user_public(doc)))


@api.post("/users/login", response_model=UserAuthOut)
async def user_login(payload: UserLoginIn, request: Request, response: Response):
    email = payload.email.lower().strip()
    user = await db.users.find_one({"email": email}, {"_id": 0})
    if not user or user.get("role") != "user":
        raise HTTPException(status_code=401, detail="Invalid email or password")
    if user.get("status") == "blocked":
        raise HTTPException(status_code=403, detail="Account is blocked. Please contact support.")
    if not _has_password_credential(user) and user.get("auth_provider") not in {None, "", "email"}:
        raise HTTPException(status_code=403, detail=_password_login_unavailable_detail(user))
    if not verify_password(payload.password, user.get("password_hash")):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    token = await _create_user_session(user, request, response)
    return UserAuthOut(token=token, user=UserOut(**_user_public(user)))


@api.post("/users/logout")
async def user_logout(response: Response, user=Depends(require_user)):
    session_id = user.get("session_id")
    await db.user_sessions.update_one(
        {"id": session_id, "user_id": user["id"]},
        {"$set": {"status": "logged_out", "logged_out_at": datetime.now(timezone.utc)}},
    )
    await db.users.update_one({"id": user["id"], "active_user_session_id": session_id}, {"$unset": {"active_user_session_id": ""}})
    await _invalidate_user_cache(user["id"], session_ids=[session_id])
    _clear_user_refresh_cookie(response)
    return {"ok": True}


@api.post("/users/refresh", response_model=UserAuthOut)
async def user_refresh(
    request: Request,
    response: Response,
    refresh_token: Optional[str] = Cookie(default=None, alias=USER_REFRESH_COOKIE),
):
    if not refresh_token:
        raise HTTPException(status_code=401, detail="Session expired, please login again.")
    refreshed = await _refresh_user_session(refresh_token, request, response)
    if not refreshed:
        raise HTTPException(status_code=401, detail="Session expired, please login again.")
    return refreshed


# ---------- Social auth: Google + Mobile OTP ----------
GOOGLE_CLIENT_ID = os.environ.get("GOOGLE_CLIENT_ID", "").strip()
GOOGLE_CLIENT_SECRET = os.environ.get("GOOGLE_CLIENT_SECRET", "").strip()
MSG91_AUTH_KEY = os.environ.get("MSG91_AUTH_KEY", "").strip()
MSG91_TEMPLATE_ID = os.environ.get("MSG91_TEMPLATE_ID", "").strip()
GOOGLE_TOKENINFO_URL = "https://oauth2.googleapis.com/tokeninfo"
GOOGLE_USERINFO_URL = "https://openidconnect.googleapis.com/v1/userinfo"


def _phone_email(mobile: str) -> str:
    digits = re.sub(r"\D", "", mobile)
    return f"mobile+{digits}@earnalism.local"


def _google_json(url: str, headers: Optional[Dict[str, str]] = None) -> dict:
    request = UrlRequest(url, headers=headers or {})
    with urlopen(request, timeout=10) as response:
        return _json.loads(response.read().decode("utf-8"))


def _google_audience_matches(info: dict) -> bool:
    audience = info.get("aud") or info.get("issued_to")
    if isinstance(audience, list):
        return GOOGLE_CLIENT_ID in audience
    return audience == GOOGLE_CLIENT_ID


def _google_email_verified(info: dict) -> bool:
    value = info.get("email_verified", info.get("verified_email", True))
    if isinstance(value, bool):
        return value
    return str(value).strip().lower() in {"1", "true", "yes"}


def _verify_google_access_token(access_token: str) -> dict:
    tokeninfo = _google_json(f"{GOOGLE_TOKENINFO_URL}?{urlencode({'access_token': access_token})}")
    if not _google_audience_matches(tokeninfo):
        raise ValueError("Google token audience mismatch")
    if not _google_email_verified(tokeninfo):
        raise ValueError("Google email is not verified")

    userinfo = {}
    if not tokeninfo.get("email") or not tokeninfo.get("name"):
        userinfo = _google_json(GOOGLE_USERINFO_URL, headers={"Authorization": f"Bearer {access_token}"})
        if not _google_email_verified(userinfo):
            raise ValueError("Google email is not verified")

    return {
        **userinfo,
        **tokeninfo,
        "email": (userinfo.get("email") or tokeninfo.get("email") or "").lower().strip(),
        "name": userinfo.get("name") or tokeninfo.get("name") or "",
        "picture": userinfo.get("picture") or tokeninfo.get("picture") or "",
    }


def _verify_google_credential(credential: str) -> dict:
    credential = (credential or "").strip()
    if not credential:
        raise ValueError("Missing Google credential")
    try:
        from google.oauth2 import id_token  # type: ignore
        from google.auth.transport import requests as google_requests  # type: ignore
    except Exception as e:
        raise RuntimeError(f"Google auth unavailable: {e}")

    try:
        idinfo = id_token.verify_oauth2_token(credential, google_requests.Request(), GOOGLE_CLIENT_ID)
        if not _google_email_verified(idinfo):
            raise ValueError("Google email is not verified")
        return idinfo
    except ValueError:
        return _verify_google_access_token(credential)


@api.post("/auth/google", response_model=UserAuthOut)
async def auth_google(payload: GoogleAuthIn, request: Request, response: Response):
    if not GOOGLE_CLIENT_ID:
        raise HTTPException(status_code=503, detail="Google sign-in is not configured")
    try:
        idinfo = _verify_google_credential(payload.credential)
    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=f"Google auth unavailable: {e}")
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid Google token")
    email = (idinfo.get("email") or "").lower().strip()
    if not email:
        raise HTTPException(status_code=401, detail="Google account has no email")
    name = idinfo.get("name") or email.split("@", 1)[0]
    picture = idinfo.get("picture") or ""

    user = await db.users.find_one({"email": email}, {"_id": 0})
    if not user:
        doc = {
            "id": str(uuid.uuid4()),
            "name": name,
            "email": email,
            "password_hash": "",
            "role": "user",
            "status": "active",
            "auth_provider": "google",
            "picture": picture,
            "reading_seconds_balance": 0,
            "created_at": now_iso(),
        }
        await db.users.insert_one(doc)
        user = doc
    elif user.get("status") == "blocked":
        raise HTTPException(status_code=403, detail="Account is blocked. Please contact support.")
    elif user.get("role") != "user":
        raise HTTPException(status_code=403, detail="User access required")

    token = await _create_user_session(user, request, response)
    return UserAuthOut(token=token, user=UserOut(**_user_public(user)))


@api.post("/auth/otp/request")
async def auth_otp_request(payload: OTPRequestIn):
    mobile = payload.mobile.strip()
    if not re.match(r"^\+91[6-9]\d{9}$", mobile):
        raise HTTPException(status_code=400, detail="Invalid mobile number")
    import random
    otp = str(random.randint(100000, 999999))
    expires = datetime.now(timezone.utc) + timedelta(minutes=10)
    await db.otp_store.update_one(
        {"mobile": mobile},
        {"$set": {"otp": otp, "expires": expires, "attempts": 0}},
        upsert=True,
    )
    if MSG91_AUTH_KEY and MSG91_TEMPLATE_ID:
        try:
            import httpx  # type: ignore
            async with httpx.AsyncClient(timeout=10.0) as client:
                await client.post(
                    "https://api.msg91.com/api/v5/otp",
                    params={
                        "authkey": MSG91_AUTH_KEY,
                        "mobile": mobile.lstrip("+"),
                        "template_id": MSG91_TEMPLATE_ID,
                        "otp": otp,
                    },
                )
        except Exception as e:
            logger.warning(f"MSG91 send failed: {e}")
    return {"success": True, "message": "OTP sent"}


@api.post("/auth/otp/verify", response_model=UserAuthOut)
async def auth_otp_verify(payload: OTPVerifyIn, request: Request, response: Response):
    mobile = payload.mobile.strip()
    record = await db.otp_store.find_one({"mobile": mobile})
    if not record:
        raise HTTPException(status_code=400, detail="OTP not requested")
    expires = record.get("expires")
    if isinstance(expires, datetime) and expires.tzinfo is None:
        expires = expires.replace(tzinfo=timezone.utc)
    if not expires or expires < datetime.now(timezone.utc):
        raise HTTPException(status_code=400, detail="OTP expired")
    if int(record.get("attempts", 0)) >= 3:
        raise HTTPException(status_code=429, detail="Too many attempts")
    if record.get("otp") != payload.otp.strip():
        await db.otp_store.update_one({"mobile": mobile}, {"$inc": {"attempts": 1}})
        raise HTTPException(status_code=400, detail="Incorrect OTP")
    await db.otp_store.delete_one({"mobile": mobile})

    synthetic_email = _phone_email(mobile)
    user = await db.users.find_one({"$or": [{"mobile": mobile}, {"email": synthetic_email}]}, {"_id": 0})
    if not user:
        doc = {
            "id": str(uuid.uuid4()),
            "name": mobile,
            "email": synthetic_email,
            "mobile": mobile,
            "password_hash": "",
            "role": "user",
            "status": "active",
            "auth_provider": "mobile_otp",
            "reading_seconds_balance": 0,
            "created_at": now_iso(),
        }
        await db.users.insert_one(doc)
        user = doc
    elif user.get("status") == "blocked":
        raise HTTPException(status_code=403, detail="Account is blocked. Please contact support.")

    token = await _create_user_session(user, request, response)
    return UserAuthOut(token=token, user=UserOut(**_user_public(user)))


@api.get("/users/me", response_model=UserOut)
async def user_me(user=Depends(require_user)):
    return UserOut(**_user_public(user))


@api.get("/users/me/wallet")
async def user_wallet(user=Depends(require_user)):
    return {"wallet_seconds": await _cached_user_wallet_seconds(user["id"])}


@api.get("/users/me/transactions/page")
async def user_transaction_page(cursor: str = "", limit: int = 50, user=Depends(require_user)):
    try:
        from .usage_history import history_query, history_page, FIELDS
    except ImportError:
        from usage_history import history_query, history_page, FIELDS
    if not 1 <= limit <= 100:
        raise HTTPException(status_code=400, detail="Usage page size must be between 1 and 100")
    try:
        query = history_query(user["id"], cursor)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid usage cursor")
    rows = await db.wallet_transactions.find(query, FIELDS).sort([("created_at", -1), ("id", -1)]).to_list(limit + 1)
    return history_page(rows, limit)


@api.get("/users/me/transactions", response_model=List[WalletTransactionOut])
async def user_my_transactions(user=Depends(require_user)):
    cache_key = _user_transactions_cache_id(user["id"])
    cached = await _redis_cache_get("user-private", cache_key)
    if cached is not None:
        return cached
    rows = await db.wallet_transactions.find({"user_id": user["id"]}, {"_id": 0}).sort("created_at", -1).to_list(100)
    await _redis_cache_set("user-private", cache_key, rows, USER_TRANSACTIONS_CACHE_TTL_SECONDS)
    return rows


@api.get("/users/me/rewards")
async def user_reward_state(user=Depends(require_user)):
    return await _reader_reward_state(user["id"])


@api.post("/users/me/rewards/completion")
async def user_record_reader_completion(payload: ReaderCompletionIn, user=Depends(require_user)):
    progress = max(0, min(100, int(payload.progress or 0)))
    if progress < 90:
        state = await _reader_reward_state(user["id"])
        return {**state, "recorded": False}

    book_slug = payload.book_slug.strip()[:120]
    chapter_id = payload.chapter_id.strip()[:120]
    if not book_slug or not chapter_id:
        raise HTTPException(status_code=400, detail="Book and chapter are required")

    await db.reader_completions.update_one(
        {
            "user_id": user["id"],
            "book_slug": book_slug,
            "chapter_id": chapter_id,
            "completed_on": _utc_day(),
        },
        {
            "$set": {
                "chapter_title": payload.chapter_title.strip()[:180],
                "progress": progress,
                "updated_at": now_iso(),
            },
            "$setOnInsert": {
                "id": str(uuid.uuid4()),
                "created_at": now_iso(),
            },
        },
        upsert=True,
    )
    state = await _reader_reward_state(user["id"])
    return {**state, "recorded": True}


@api.post("/users/me/rewards/claim")
async def user_claim_reader_reward(user=Depends(require_user)):
    state = await _reader_reward_state(user["id"])
    if state["claimed"]:
        return {
            **state,
            "claimed_now": False,
            "wallet_seconds": await _cached_user_wallet_seconds(user["id"]),
        }
    if not state["eligible"]:
        raise HTTPException(status_code=400, detail="Reward is not available yet")

    res = await db.reward_claims.update_one(
        {"user_id": user["id"], "reward_key": READER_STREAK_REWARD_KEY},
        {
            "$setOnInsert": {
                "id": str(uuid.uuid4()),
                "reward_key": READER_STREAK_REWARD_KEY,
                "user_id": user["id"],
                "credited_seconds": READER_STREAK_REWARD_SECONDS,
                "created_at": now_iso(),
            }
        },
        upsert=True,
    )
    if res.upserted_id is None:
        return {
            **await _reader_reward_state(user["id"]),
            "claimed_now": False,
            "wallet_seconds": await _cached_user_wallet_seconds(user["id"]),
        }

    await db.users.update_one(
        {"id": user["id"]},
        {
            "$inc": {
                "reading_seconds_balance": READER_STREAK_REWARD_SECONDS,
                "wallet_seconds": READER_STREAK_REWARD_SECONDS,
            }
        },
    )
    fresh = await db.users.find_one({"id": user["id"]}, {"_id": 0, "reading_seconds_balance": 1, "wallet_seconds": 1}) or {}
    await _record_wallet_ledger(
        user_id=user["id"],
        action="reward_credit",
        seconds_delta=READER_STREAK_REWARD_SECONDS,
        reason="The Reader’s Reserve streak credit",
        actor="system",
        balance_after=int(fresh.get("reading_seconds_balance", fresh.get("wallet_seconds", 0)) or 0),
    )
    return {
        **await _reader_reward_state(user["id"]),
        "claimed_now": True,
        "wallet_seconds": int(fresh.get("reading_seconds_balance", fresh.get("wallet_seconds", 0)) or 0),
    }


try:
    from backend import sredni_initial_review_profile as sredni_profile, sredni_initial_review_scope as sredni_review
except ImportError:
    import sredni_initial_review_profile as sredni_profile
    import sredni_initial_review_scope as sredni_review


async def _native_replacement_member_scope(book, user_id, request, *, session_scope=None, auth_session_id=None):
    """Recheck retained private authority after normal auth, without wallet writes."""
    if isinstance(book, dict) and book.get('slug') == sredni_profile.SLUG and book.get(sredni_profile.FIELD):
        try:
            verdict = _release_proxy_access_verdict(request)
            budget = await sredni_review.member_budget(db, book, user_id, auth_session_id,
                country=verdict.country if verdict.allowed else None, now=datetime.now(timezone.utc), session_scope=session_scope)
            if budget is None:
                if session_scope is not None:
                    raise HTTPException(status_code=403, detail={'code': 'SREDNI_REVIEW_SCOPE_DENIED'})
                return None
            return budget.validated_selection_scope(now=datetime.now(timezone.utc))
        except (ReadingPassError, ValueError, KeyError, TypeError):
            raise HTTPException(status_code=403, detail={'code': 'SREDNI_REVIEW_SCOPE_DENIED'}) from None
    native_session = isinstance(session_scope, dict) and bool(session_scope.get("native_replacement_authorization_id"))
    profile = native_audiobook_profiles.review_profile(book)
    if profile is None:
        if native_session:
            raise HTTPException(status_code=403, detail={"code": "NATIVE_REPLACEMENT_SCOPE_DENIED"})
        return None
    try:
        try:
            from . import native_audio_review_scope as scoped_review
        except ImportError:
            import native_audio_review_scope as scoped_review
        verdict = _release_proxy_access_verdict(request)
        scoped = await scoped_review.member_scope(db,book,user_id,
            country=verdict.country if verdict.allowed else None,now=datetime.now(timezone.utc),session_scope=session_scope)
        if scoped is not None:return scoped
    except (ReadingPassError, native_audiobook_replacement.ReplacementError, KeyError, ValueError, TypeError):
        raise HTTPException(status_code=403,detail={"code":"NATIVE_REPLACEMENT_SCOPE_DENIED"}) from None
    row = await db.users.find_one({"id": user_id}, {"_id": 0, "reader_acceptance_budget": 1}) or {}
    budget = row.get("reader_acceptance_budget")
    if not isinstance(budget, dict) or "native_replacement_authorization" not in budget:
        if native_session:
            raise HTTPException(status_code=403, detail={"code": "NATIVE_REPLACEMENT_SCOPE_DENIED"})
        return None
    if profile.SLUG != native_audiobook_replacement.SLUG:
        raise HTTPException(status_code=403, detail={"code": "NATIVE_REPLACEMENT_SCOPE_DENIED"})
    verdict = _release_proxy_access_verdict(request)
    try:
        scope = native_audiobook_replacement.private_scope(book, user_id, budget,
            country=verdict.country if verdict.allowed else None, now=datetime.now(timezone.utc),
            session_scope=session_scope)
        if native_session and scope is None:
            raise native_audiobook_replacement.ReplacementError("Native grant removed")
        return scope
    except (native_audiobook_replacement.ReplacementError, KeyError, ValueError, TypeError):
        raise HTTPException(status_code=403, detail={"code": "NATIVE_REPLACEMENT_SCOPE_DENIED"}) from None



async def _native_replacement_renewal_authority(request, user_id):
    """Native preflight after normal authentication; the financial handler stays exact.

    Starlette caches parsed JSON. This neither consumes the route body nor
    creates authority from its session ID: lookup is scoped to the member.
    Existing ReadingPassService validation/CAS rechecks the retained grant
    inside the subsequent transaction.
    """
    try:
        payload = await request.json()
    except (ValueError, TypeError):
        return  # Preserve the route's existing body-validation response.
    session_id = payload.get("session_id") if isinstance(payload, dict) else None
    if not isinstance(session_id, str) or not session_id:
        return
    session_hint = await db.reading_pass_sessions.find_one(
        {"id": session_id, "user_id": user_id},
        {"_id": 0, "content_type": 1, "content_id": 1, "scope": 1, "auth_session_id": 1},
    )
    scope = (session_hint or {}).get("scope") or {}
    if (session_hint and session_hint.get("content_type") == "audio"
            and isinstance(scope, dict) and (scope.get("native_replacement_authorization_id") or scope.get(sredni_review.SCOPE_KEY))):
        book = await _reader_audio_package_book_for_slug(session_hint["content_id"])
        await _native_replacement_member_scope(book, user_id, request, session_scope=scope,
            auth_session_id=session_hint.get('auth_session_id'))


def _listener_transport_canary_audio(audio, slug, request, principal):
    # This is presentation metadata, not media authority. Only the direct
    # authenticated Listener opts in; Reader/catalogue projections stay hidden.
    if (request.query_params.get('transport_canary') != '1'
            or not principal or principal.get('role') != 'user'):
        return audio, ''
    artifact = _controlled_artifact_doc(slug, include_content=False)
    if not artifact or not _can_expose_audiobook_package_canary(artifact, slug):
        return audio, ''
    package, descriptor, new_identity = _selected_audiobook_package(artifact, slug, request, create_rollout_identity=True)
    if not package:
        return audio, new_identity
    canary = artifact.get('audiobook_package_canary') or {}
    return {**audio, 'transport_canary': {
        'enabled': True, 'slug': slug,
        'scope': 'transport_canary_only_no_customer_discovery',
        'package_version': package['package_version'],
        'release_descriptor_sha256': descriptor,
        'duration_ms': package['duration_ms'],
        'rollout_percentage': canary.get('rollout_percentage'),
    }}, new_identity


async def _listener_authorized_audio(audio, slug, request, principal):
    if (slug == sredni_profile.SLUG and request.query_params.get('transport_canary') == '1'
            and principal and principal.get('role') == 'user'):
        artifact = _controlled_artifact_doc(slug, include_content=False)
        if artifact and artifact.get(sredni_profile.FIELD):
            try:
                verdict = _release_proxy_access_verdict(request)
                budget = await sredni_review.member_budget(db, artifact, principal['id'], principal.get('session_id'),
                    country=verdict.country if verdict.allowed else None, now=datetime.now(timezone.utc))
                metadata = sredni_profile.listener_metadata_from_verified_budget(artifact, budget,
                    country=verdict.country if verdict.allowed else None, now=datetime.now(timezone.utc)) if budget is not None else None
                if metadata is not None:
                    return {**audio, 'transport_canary': metadata}, ''
            except (ReadingPassError, ValueError, KeyError, TypeError):
                pass  # Metadata is not access authority; no fallback Sredni credit.
            return audio, ''
    # A verified promotion uses ordinary public presentation, including for the
    # same bounded reviewer. The persisted scoped counter is not reinstalled.
    profile = native_audiobook_profiles.profile_for_slug(slug)
    if profile is not None:
        artifact = _controlled_artifact_doc(slug,include_content=False)
        if artifact and (artifact.get(native_audiobook_replacement.FIELD) or {}).get('status') == 'PROMOTED_PUBLIC':
            try:
                if profile.public_review_package(artifact):
                    ordinary=dict(audio);ordinary.pop('transport_canary',None);return ordinary,''
            except (ValueError,KeyError,TypeError):
                pass  # Existing fail-closed public projection remains authoritative.
    if (request.query_params.get("transport_canary") == "1"
            and principal and principal.get("role") == "user"):
        artifact = _controlled_artifact_doc(slug, include_content=False)
        if artifact and artifact.get(native_audiobook_replacement.FIELD):
            scope = await _native_replacement_member_scope(artifact, principal["id"], request)
            if scope:
                package = native_audiobook_profiles.selected_from_verified_scope(artifact, scope)
                return {**audio, "transport_canary": {
                    "enabled": True, "slug": slug,
                    "scope": native_audiobook_replacement.PRIVATE_SCOPE,
                    "package_version": package["package_version"],
                    "release_descriptor_sha256": package["release_descriptor_sha256"],
                    "duration_ms": package["duration_ms"],
                }}, ""
    return _listener_transport_canary_audio(audio, slug, request, principal)


@api.get("/reader/book/{slug}/manifest")
async def reader_book_manifest(
    slug: str,
    request: Request,
    response: Response,
    preview: Optional[str] = None,
    principal: Optional[dict] = Depends(optional_principal),
):
    is_admin_preview = bool((preview or "").lower() == "admin" and principal and principal.get("role") == "admin")
    manifest = await _reader_book_manifest_doc(slug, admin_preview=is_admin_preview)
    if not manifest:
        raise HTTPException(status_code=404, detail="Book not found")

    access = {
        "role": "guest",
        "authenticated": False,
        "admin_preview": is_admin_preview,
        "wallet_seconds": 0,
        "can_read_paid": False,
    }
    if principal and principal.get("role") == "admin":
        access.update({
            "role": "admin",
            "authenticated": True,
            "admin_preview": is_admin_preview,
            "can_read_paid": True,
        })
    elif principal and principal.get("role") == "user":
        wallet_seconds = 0 if principal.get("status") == "blocked" else await _cached_user_wallet_seconds(principal["id"])
        access.update({
            "role": "user",
            "authenticated": True,
            "status": principal.get("status", "active"),
            "wallet_seconds": wallet_seconds,
            "can_read_paid": wallet_seconds > 0 and principal.get("status") != "blocked",
        })

    segment_state = await _active_reader_segment_manifest(slug) if READING_PASS_V2_ENABLED else None
    access["reading_pass"] = {
        "enabled": bool(READING_PASS_V2_ENABLED),
        "free_entitlement": bool(
            _title_text_access_mode(slug) == "PILOT_FULL_FREE"
            and PUBLIC_READER_EXPOSURE_ENABLED
            and slug in FREE_INDIA_READER_SLUGS
        ),
        "segments_ready": bool(segment_state),
        "public_text_pages": PUBLIC_TEXT_PAGE_COUNT,
        "public_audio_seconds": PUBLIC_AUDIO_PREVIEW_SECONDS,
        "heartbeat_seconds": READING_PASS_CONFIG.heartbeat_seconds,
        "maximum_lease_seconds": READING_PASS_CONFIG.maximum_lease_seconds,
        "text_inactivity_seconds": READING_PASS_CONFIG.text_inactivity_seconds,
        "book_manifest_url": f"/api/reading-pass/books/{slug}/manifest" if segment_state else "",
        "total_pages": int((segment_state or {}).get("total_pages", 0) or 0),
    }
    # The interactive reader manifest may describe canonical pages, but never
    # embeds protected page content.  The independent index makes the preview
    # boundary stable across viewport, zoom, and browser implementations.
    canonical_pages = None
    if segment_state:
        segment_rows = await db.reader_content_segments.find(
            {
                "book_slug": slug,
                "segmentation_version": segment_state["segmentation_version"],
            },
            {"_id": 0, "page_index": 1, "chapter_id": 1, "content_sha256": 1},
        ).sort("page_index", 1).to_list(100000)
        canonical_pages = {
            "schema_version": str(segment_state["segmentation_version"]),
            "content_revision": str(segment_state["version"]),
            "page_count": int(segment_state["total_pages"]),
            "ordering": "page_index_ascending_immutable",
            "preview_policy": {
                "unit": "canonical_page",
                "public_limit": PUBLIC_TEXT_PAGE_COUNT,
                "enforced_by": "server",
                "ready": True,
            },
            "pages": [
                {
                    "page_number": int(row["page_index"]),
                    "page_id": f"{slug}:{int(row['page_index'])}:{str(row.get('content_sha256', ''))[:16]}",
                    "chapter_id": str(row.get("chapter_id") or ""),
                    "content_revision": str(segment_state["version"]),
                    "content_hash": str(row.get("content_sha256") or ""),
                }
                for row in segment_rows
            ],
        }
    payload = {**manifest, "access": access}
    canary_audio, new_audio_identity = await _listener_authorized_audio(manifest.get('audio') or {}, slug, request, principal)
    if canary_audio is not manifest.get('audio'):
        payload['audio'] = canary_audio
    if new_audio_identity:
        response.set_cookie(AUDIOBOOK_ROLLOUT_COOKIE, new_audio_identity,
            max_age=365*24*60*60, secure=ENVIRONMENT == 'production', httponly=True,
            samesite='lax', path=f'/api/reader/book/{slug}')
    if canonical_pages:
        payload["canonical_pages"] = canonical_pages
    response.headers["X-Reader-Manifest-Version"] = manifest["version"]
    # The edition version does not identify the principal or current wallet.
    # Even guest responses must not be reused after sign-in or an account switch.
    response.headers["Cache-Control"] = "private, no-store"
    response.headers["Vary"] = "Authorization, Cookie"
    return payload


_b2_s3_clients: Dict[str, Any] = {}


def _b2_storage_configs() -> list[dict[str, str]]:
    """Return only fully configured audiobook stores.

    The private-audio store is intentionally separate from the legacy B2
    bucket. Its objects remain anonymous-inaccessible and are served only
    through the release-gated reader proxy.
    """

    stores = [
        {
            # Canonical package receipts bind primary objects to the uploader's
            # stable store role ("prod"). Keep the runtime read profile aligned
            # with that immutable receipt identity.
            "name": "prod",
            "endpoint": B2_AUDIOBOOK_PROD_S3_ENDPOINT,
            "region": B2_AUDIOBOOK_PROD_REGION,
            "bucket": B2_AUDIOBOOK_PROD_BUCKET,
            "access_key_id": B2_AUDIOBOOK_PROD_READ_ACCESS_KEY_ID,
            "secret_access_key": B2_AUDIOBOOK_PROD_READ_SECRET_ACCESS_KEY,
        },
        {
            "name": "prod_write",
            "endpoint": B2_AUDIOBOOK_PROD_S3_ENDPOINT,
            "region": B2_AUDIOBOOK_PROD_REGION,
            "bucket": B2_AUDIOBOOK_PROD_BUCKET,
            "access_key_id": B2_AUDIOBOOK_PROD_WRITE_ACCESS_KEY_ID,
            "secret_access_key": B2_AUDIOBOOK_PROD_WRITE_SECRET_ACCESS_KEY,
        },
        {
            "name": "primary",
            "endpoint": B2_S3_ENDPOINT,
            "region": B2_REGION,
            "bucket": B2_BUCKET,
            "access_key_id": B2_ACCESS_KEY_ID,
            "secret_access_key": B2_SECRET_ACCESS_KEY,
        },
        {
            "name": "private_audio",
            "endpoint": B2_PRIVATE_AUDIO_S3_ENDPOINT,
            "region": B2_PRIVATE_AUDIO_REGION,
            "bucket": B2_PRIVATE_AUDIO_BUCKET,
            "access_key_id": B2_PRIVATE_AUDIO_ACCESS_KEY_ID,
            "secret_access_key": B2_PRIVATE_AUDIO_SECRET_ACCESS_KEY,
        },
    ]
    return [store for store in stores if all(store.get(field) for field in ("endpoint", "region", "bucket", "access_key_id", "secret_access_key"))]


def _b2_storage_for_url(url: str) -> Optional[dict[str, str]]:
    parsed = urlparse(url or "")
    if parsed.scheme not in {"http", "https"}:
        return None
    path_parts = [unquote(part) for part in parsed.path.split("/") if part]
    for store in _b2_storage_configs():
        endpoint_host = urlparse(store["endpoint"]).netloc
        path_style = bool(
            endpoint_host
            and parsed.netloc == endpoint_host
            and path_parts
            and path_parts[0] == store["bucket"]
        )
        virtual_hosted = bool(
            endpoint_host
            and parsed.netloc == f"{store['bucket']}.{endpoint_host}"
            and path_parts
        )
        if path_style or virtual_hosted:
            return store
    return None


def _b2_is_configured(storage: Optional[dict[str, str]] = None) -> bool:
    if storage is not None:
        return all(storage.get(field) for field in ("endpoint", "region", "bucket", "access_key_id", "secret_access_key"))
    return any(store.get("name") == "primary" for store in _b2_storage_configs())


def _b2_client(storage: Optional[dict[str, str]] = None):
    selected = storage or next((store for store in _b2_storage_configs() if store.get("name") == "primary"), None)
    if not selected or not _b2_is_configured(selected):
        raise HTTPException(status_code=503, detail="B2 audiobook storage is not configured")
    cache_key = str(selected["name"])
    if cache_key in _b2_s3_clients:
        return _b2_s3_clients[cache_key]
    try:
        import boto3  # type: ignore
        from botocore.config import Config  # type: ignore
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"B2 client unavailable: {exc}")
    _b2_s3_clients[cache_key] = boto3.client(
        "s3",
        endpoint_url=selected["endpoint"],
        region_name=selected["region"],
        aws_access_key_id=selected["access_key_id"],
        aws_secret_access_key=selected["secret_access_key"],
        config=Config(s3={"addressing_style": "path"}),
    )
    return _b2_s3_clients[cache_key]


def _b2_key_from_url(url: str, storage: Optional[dict[str, str]] = None) -> str:
    parsed = urlparse(url or "")
    path_parts = [unquote(part) for part in parsed.path.split("/") if part]
    if not path_parts:
        return ""
    selected = storage or _b2_storage_for_url(url)
    bucket = str((selected or {}).get("bucket") or B2_BUCKET)
    endpoint_host = urlparse(str((selected or {}).get("endpoint") or B2_S3_ENDPOINT)).netloc
    if endpoint_host and parsed.netloc == f"{bucket}.{endpoint_host}":
        return "/".join(path_parts)
    if bucket and path_parts[0] == bucket:
        return "/".join(path_parts[1:])
    return ""


def _parse_byte_range(range_header: str, total_size: int) -> Tuple[Optional[str], int]:
    value = (range_header or "").strip()
    if not value:
        return None, 200
    match = re.match(r"^bytes=(\d*)-(\d*)$", value)
    if not match:
        return None, 416
    start_raw, end_raw = match.groups()
    if not start_raw and not end_raw:
        return None, 416
    if start_raw:
        start = int(start_raw)
        end = int(end_raw) if end_raw else total_size - 1
    else:
        suffix = int(end_raw)
        if suffix <= 0:
            return None, 416
        start = max(0, total_size - suffix)
        end = total_size - 1
    if start < 0 or end < start or start >= total_size:
        return None, 416
    end = min(end, total_size - 1)
    return f"bytes={start}-{end}", 206


def _content_range_header(byte_range: str, total_size: int) -> str:
    match = re.match(r"^bytes=(\d+)-(\d+)$", byte_range or "")
    if not match:
        return f"bytes */{total_size}"
    return f"bytes {match.group(1)}-{match.group(2)}/{total_size}"


def _range_content_length(byte_range: str, total_size: int) -> int:
    match = re.match(r"^bytes=(\d+)-(\d+)$", byte_range or "")
    if not match:
        return total_size
    return max(0, int(match.group(2)) - int(match.group(1)) + 1)


def _single_range_header_is_well_formed(range_header: str) -> bool:
    match = re.fullmatch(r"bytes=(\d*)-(\d*)", (range_header or "").strip())
    if not match:
        return False
    start_raw, end_raw = match.groups()
    if not start_raw and not end_raw:
        return False
    return not (not start_raw and int(end_raw) <= 0)


def _storage_error_http_status(exc: BaseException) -> int:
    response = getattr(exc, "response", None)
    if not isinstance(response, dict):
        return 0
    metadata = response.get("ResponseMetadata")
    try:
        return int((metadata or {}).get("HTTPStatusCode") or 0)
    except (TypeError, ValueError):
        return 0


def _range_response_matches_request(
    range_header: str,
    content_range: str,
    content_length: int,
) -> bool:
    requested = re.fullmatch(r"bytes=(\d*)-(\d*)", (range_header or "").strip())
    received = re.fullmatch(r"bytes (\d+)-(\d+)/(\d+)", (content_range or "").strip())
    if not requested or not received:
        return False
    start_raw, end_raw = requested.groups()
    start, end, total = (int(value) for value in received.groups())
    if total <= 0 or start < 0 or end < start or end >= total:
        return False
    if content_length != end - start + 1:
        return False
    if start_raw:
        requested_start = int(start_raw)
        if start != requested_start:
            return False
        requested_end = int(end_raw) if end_raw else total - 1
        return end == min(requested_end, total - 1)
    suffix = int(end_raw)
    return start == max(0, total - suffix) and end == total - 1


def _content_range_total_size(content_range: str) -> int:
    match = re.search(r"/(\d+)$", content_range or "")
    if not match:
        return 0
    try:
        return int(match.group(1))
    except ValueError:
        return 0


def _streaming_body_iterator(body):
    try:
        while True:
            chunk = body.read(64 * 1024)
            if not chunk:
                break
            yield chunk
    finally:
        close = getattr(body, "close", None)
        if callable(close):
            close()


def _audio_asset_content_type(asset_key: str, fallback: str = "") -> str:
    if fallback and fallback != "application/octet-stream":
        return fallback
    return {
        "mp3": "audio/mpeg",
        "timestamps": "application/json",
        "vtt": "text/vtt",
        "chapters": "application/json",
        "meta": "application/json",
        "metadata": "application/json",
        "manifest": "application/json",
    }.get(asset_key, "application/octet-stream")


def _audio_asset_cache_control(asset_key: str) -> str:
    # Browser-private because public audio remains separately gated; long enough
    # to keep playback and sidecar navigation warm during a reading session.
    if asset_key == "mp3":
        return "private, max-age=600, stale-while-revalidate=3600"
    return "private, max-age=3600, stale-while-revalidate=86400"


async def _b2_head_object(
    s3,
    *,
    bucket: str,
    key: str,
    version_id: str = "",
) -> dict:
    kwargs = {"Bucket": bucket, "Key": key}
    if version_id:
        kwargs["VersionId"] = version_id
    return await asyncio.to_thread(s3.head_object, **kwargs)


async def _b2_get_object(
    s3,
    *,
    bucket: str,
    key: str,
    byte_range: Optional[str],
    version_id: str = "",
) -> dict:
    kwargs = {"Bucket": bucket, "Key": key}
    if byte_range:
        kwargs["Range"] = byte_range
    if version_id:
        kwargs["VersionId"] = version_id
    return await asyncio.to_thread(s3.get_object, **kwargs)


_READER_AUDIO_BOOK_PROJECTION = {
    "_id": 0,
    "slug": 1,
    "is_published": 1,
    "audiobook": 1,
    "audiobook_package": 1,
    "audiobook_packages": 1,
    "audiobook_package_release_evidence": 1,
    "audiobook_active_release": 1,
    "audiobook_manuscript_sha256": 1,
    "audiobook_release_descriptor_sha256": 1,
    "audiobook_legacy_release_descriptor_sha256": 1,
    "audiobook_hidden_release_descriptor_sha256": 1,
    "audiobook_package_canary": 1,
    "audiobook_assets": 1,
    "audiobook_release_conveyor": 1,
    "audiobook_provider": 1,
    "audio_enabled": 1,
    "audiobook_enabled": 1,
    "generate_audiobook": 1,
    "rights_metadata": 1,
    "qa_status": 1,
    "source_hash": 1,
    "content_hash": 1,
    "provenance_hash": 1,
    "source_url": 1,
    "source_name": 1,
    "source_license": 1,
    "publication_status": 1,
    "approved_to_publish": 1,
}


async def _reader_audio_book_for_slug(slug: str) -> dict:
    book = await db.books.find_one(
        _controlled_public_book_query({"slug": slug}),
        _READER_AUDIO_BOOK_PROJECTION,
    )
    book = _reader_audio_truth_doc(book, slug)
    if not book or not can_expose_audio({**book, "slug": slug}):
        raise HTTPException(status_code=404, detail="Audiobook asset not found")
    return book


async def _reader_audio_package_book_for_slug(slug: str) -> dict:
    if not _is_controlled_public_slug(slug):
        raise HTTPException(status_code=404, detail="Audiobook asset not found")
    artifact = _controlled_artifact_doc(slug, include_content=False)
    if artifact and slug == sredni_profile.SLUG and artifact.get(sredni_profile.FIELD):
        try:
            if sredni_profile.candidate(artifact):
                return artifact  # Source lookup only. Normal auth+dedicated grant still required.
        except (ValueError, KeyError, TypeError):
            raise HTTPException(status_code=404, detail="Audiobook asset not found") from None
    if artifact and _can_expose_audiobook_package_canary(artifact, slug):
        return artifact
    # Stable releases continue through the legacy-safe resolver; its global
    # release gate must not be relaxed for a transport-only package canary.
    return await _reader_audio_book_for_slug(slug)


async def _stream_audiobook_asset_url(
    slug: str,
    asset_key: str,
    asset_url: str,
    request: Request,
    *,
    extra_headers: Optional[dict[str, str]] = None,
    version_id: str = "",
):
    normalized_key = str(asset_key or "mp3").strip().lower()
    response_headers = dict(extra_headers or {})
    storage = _b2_storage_for_url(asset_url)
    if storage is None:
        # Never redirect a controlled audiobook to an unmatched Backblaze
        # object. A missing/partial private-store configuration must fail
        # closed so the raw private URL cannot become a public fallback.
        if _audio_asset_looks_like_b2(asset_url):
            raise HTTPException(status_code=503, detail="Audiobook storage is not configured for this asset")
        if asset_url:
            return RedirectResponse(asset_url, status_code=307)
        raise HTTPException(status_code=404, detail="Audiobook asset not found")
    key = _b2_key_from_url(asset_url, storage)
    if not key:
        raise HTTPException(status_code=404, detail="B2 audiobook asset key not found")

    s3 = _b2_client(storage)
    bucket = storage["bucket"]
    range_header = (request.headers.get("range") or "").strip()
    if request.method != "HEAD" and range_header:
        if not _single_range_header_is_well_formed(range_header):
            try:
                head = await _b2_head_object(
                    s3,
                    bucket=bucket,
                    key=key,
                    version_id=version_id,
                )
            except Exception as exc:
                logger.warning(
                    "B2 audiobook asset head failed for invalid range %s/%s/%s: %s",
                    slug,
                    normalized_key,
                    key,
                    exc,
                )
                raise HTTPException(status_code=502, detail="Audiobook asset storage unavailable")
            total_size = int(head.get("ContentLength") or 0)
            return Response(
                status_code=416,
                headers={
                    "Accept-Ranges": "bytes",
                    "Content-Range": f"bytes */{total_size}",
                    "Cache-Control": _audio_asset_cache_control(normalized_key),
                    **response_headers,
                },
            )
        try:
            obj = await _b2_get_object(
                s3,
                bucket=bucket,
                key=key,
                byte_range=range_header,
                version_id=version_id,
            )
        except Exception as exc:
            if _storage_error_http_status(exc) == 416:
                try:
                    head = await _b2_head_object(
                        s3,
                        bucket=bucket,
                        key=key,
                        version_id=version_id,
                    )
                except Exception as head_exc:
                    logger.warning(
                        "B2 audiobook asset head failed after invalid range %s/%s/%s: %s",
                        slug,
                        normalized_key,
                        key,
                        head_exc,
                    )
                    raise HTTPException(
                        status_code=502,
                        detail="Audiobook asset storage unavailable",
                    )
                total_size = int(head.get("ContentLength") or 0)
                return Response(
                    status_code=416,
                    headers={
                        "Accept-Ranges": "bytes",
                        "Content-Range": f"bytes */{total_size}",
                        "Cache-Control": _audio_asset_cache_control(normalized_key),
                        **response_headers,
                    },
                )
            logger.warning(
                "B2 audiobook asset ranged get failed for %s/%s/%s: %s",
                slug,
                normalized_key,
                key,
                exc,
            )
            raise HTTPException(status_code=502, detail="Audiobook asset storage unavailable")
        content_range = str(obj.get("ContentRange") or "").strip()
        content_length = int(obj.get("ContentLength") or 0)
        if not _range_response_matches_request(
            range_header,
            content_range,
            content_length,
        ):
            body = obj.get("Body")
            close = getattr(body, "close", None)
            if callable(close):
                close()
            logger.error(
                "B2 ignored or malformed audiobook Range for %s/%s/%s: requested %r, received %r",
                slug,
                normalized_key,
                key,
                range_header,
                content_range,
            )
            raise HTTPException(
                status_code=502,
                detail="Audiobook storage did not honor the byte range",
            )
        content_type = _audio_asset_content_type(
            normalized_key,
            obj.get("ContentType") or "",
        )
        headers = {
            "Accept-Ranges": "bytes",
            "Content-Type": content_type,
            "Cache-Control": _audio_asset_cache_control(normalized_key),
            "Content-Length": str(content_length),
            "Content-Range": content_range,
            **response_headers,
        }
        etag = str(obj.get("ETag") or "").strip()
        if etag:
            headers["ETag"] = etag
        return await owned_streaming_response(
            obj["Body"], _streaming_body_iterator,
            status_code=206,
            media_type=content_type,
            headers=headers,
        )

    try:
        head = await _b2_head_object(s3, bucket=bucket, key=key, version_id=version_id)
    except Exception as exc:
        logger.warning("B2 audiobook asset head failed for %s/%s/%s: %s", slug, normalized_key, key, exc)
        raise HTTPException(status_code=404, detail="Audiobook asset object not found")

    total_size = int(head.get("ContentLength") or 0)
    content_type = _audio_asset_content_type(normalized_key, head.get("ContentType") or "")
    byte_range, status_code = _parse_byte_range(request.headers.get("range", ""), total_size)
    etag = str(head.get("ETag") or "").strip()
    base_headers = {
        "Accept-Ranges": "bytes",
        "Content-Type": content_type,
        "Cache-Control": _audio_asset_cache_control(normalized_key),
        **response_headers,
    }
    if etag:
        base_headers["ETag"] = etag
    if status_code == 416:
        return Response(status_code=416, headers={**base_headers, "Content-Range": f"bytes */{total_size}"})
    if not byte_range and _client_etag_matches(request, etag):
        return Response(status_code=304, headers=base_headers)

    if request.method == "HEAD":
        headers = {
            **base_headers,
            "Content-Length": str(_range_content_length(byte_range, total_size) if byte_range else total_size),
        }
        if status_code == 206 and byte_range:
            headers["Content-Range"] = _content_range_header(byte_range, total_size)
        return Response(status_code=status_code, headers=headers)

    try:
        obj = await _b2_get_object(
            s3,
            bucket=bucket,
            key=key,
            byte_range=byte_range,
            version_id=version_id,
        )
    except Exception as exc:
        logger.warning("B2 audiobook asset get failed for %s/%s/%s: %s", slug, normalized_key, key, exc)
        raise HTTPException(status_code=502, detail="Audiobook asset storage unavailable")

    content_length = int(obj.get("ContentLength") or total_size)
    headers = {
        **base_headers,
        "Content-Length": str(content_length),
    }
    if status_code == 206:
        expected_content_range = _content_range_header(byte_range, total_size)
        content_range = str(obj.get("ContentRange") or "").strip()
        if content_range != expected_content_range:
            body = obj.get("Body")
            close = getattr(body, "close", None)
            if callable(close):
                close()
            logger.error(
                "B2 ignored or malformed audiobook Range for %s/%s/%s: expected %r, received %r",
                slug,
                normalized_key,
                key,
                expected_content_range,
                content_range,
            )
            raise HTTPException(
                status_code=502,
                detail="Audiobook storage did not honor the byte range",
            )
        expected_length = _range_content_length(byte_range, total_size)
        if content_length != expected_length:
            body = obj.get("Body")
            close = getattr(body, "close", None)
            if callable(close):
                close()
            logger.error(
                "B2 returned the wrong audiobook Range length for %s/%s/%s: expected %s, received %s",
                slug,
                normalized_key,
                key,
                expected_length,
                content_length,
            )
            raise HTTPException(
                status_code=502,
                detail="Audiobook storage returned an invalid byte range",
            )
        headers["Content-Range"] = content_range
    return await owned_streaming_response(
        obj["Body"], _streaming_body_iterator,
        status_code=status_code,
        media_type=content_type,
        headers=headers,
    )


async def _reader_book_audiobook_asset(
    slug: str,
    asset_key: str,
    request: Request,
):
    normalized_key = str(asset_key or "mp3").strip().lower()
    if normalized_key not in ALLOWED_AUDIO_ASSET_KEYS:
        raise HTTPException(status_code=404, detail="Audiobook asset not found")
    book = await _reader_audio_book_for_slug(slug)
    asset_url = _book_audiobook_asset_url(book, normalized_key)
    return await _stream_audiobook_asset_url(slug, normalized_key, asset_url, request)


@api.api_route("/reader/book/{slug}/audiobook", methods=["GET", "HEAD"])
async def reader_book_audiobook(
    slug: str,
    request: Request,
    principal: Optional[dict] = Depends(optional_principal),
):
    # Resolve controlled release truth before applying the paid-media lease.
    # A disabled title is not protected media and must remain indistinguishable
    # from any other absent audiobook endpoint (404, never an auth challenge).
    await _reader_audio_book_for_slug(slug)
    await _authorize_reading_pass_audio(request, principal, slug)
    result = await _reader_book_audiobook_asset(slug, "mp3", request)
    return _reading_pass_protected_response(result)


async def _reader_book_audiobook_package_manifest_response(slug: str, request: Request):
    book = await _reader_audio_package_book_for_slug(slug)
    package_canary = (_can_expose_audiobook_package_canary(book, slug)
        or getattr(getattr(request, "state", None), "native_replacement_scope", None) is not None
        or getattr(getattr(request, "state", None), "sredni_initial_review_budget", None) is not None)
    package, _descriptor, new_rollout_identity = _selected_audiobook_package(
        book,
        slug,
        request,
        create_rollout_identity=True,
    )
    manifest = _reader_audio_package_manifest_from_package(package, slug)
    if not manifest:
        response = UTF8JSONResponse(
            status_code=404,
            content={"detail": "Audiobook package manifest not found"},
            headers={
                "Cache-Control": "private, no-store",
                "Vary": "Cookie",
            },
        )
        if new_rollout_identity:
            response.set_cookie(
                AUDIOBOOK_ROLLOUT_COOKIE,
                new_rollout_identity,
                max_age=365 * 24 * 60 * 60,
                secure=ENVIRONMENT == "production",
                httponly=True,
                samesite="lax",
                path=f"/api/reader/book/{slug}",
            )
        return response
    if not package_canary:
        cache_key = f"audiobook-package:{manifest['package_version']}"
        cached_manifest = await _redis_cache_get("reader-manifest", cache_key)
        if isinstance(cached_manifest, dict):
            manifest = cached_manifest
        else:
            await _redis_cache_set("reader-manifest", cache_key, manifest, 3600)
    etag = f'"{manifest["package_version"]}"'
    cache_control = (
        "private, no-store"
        if package_canary
        else "private, max-age=60, must-revalidate"
    )
    headers = {
        "Cache-Control": cache_control,
        "ETag": etag,
        "X-Audiobook-Package-Version": manifest["package_version"],
        **({"Vary": "Cookie"} if package_canary else {}),
    }
    if _client_etag_matches(request, etag):
        response = Response(status_code=304, headers=headers)
    elif request.method == "HEAD":
        body = _json.dumps(manifest, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        response = Response(
            status_code=200,
            headers={**headers, "Content-Type": "application/json; charset=utf-8", "Content-Length": str(len(body))},
        )
    else:
        response = UTF8JSONResponse(content=manifest, headers=headers)
    if new_rollout_identity:
        response.set_cookie(
            AUDIOBOOK_ROLLOUT_COOKIE,
            new_rollout_identity,
            max_age=365 * 24 * 60 * 60,
            secure=ENVIRONMENT == "production",
            httponly=True,
            samesite="lax",
            path=f"/api/reader/book/{slug}",
        )
    return response


async def _reader_book_audiobook_package_segment(
    slug: str,
    package_version: str,
    segment_id: str,
    asset_key: str,
    request: Request,
):
    book = await _reader_audio_package_book_for_slug(slug)
    package_canary = (_can_expose_audiobook_package_canary(book, slug)
        or getattr(getattr(request, "state", None), "native_replacement_scope", None) is not None
        or getattr(getattr(request, "state", None), "sredni_initial_review_budget", None) is not None)
    package, _descriptor, _new_identity = _selected_audiobook_package(
        book,
        slug,
        request,
        create_rollout_identity=False,
    )
    normalized_version = str(package_version or "").strip().lower()
    if not package or normalized_version != package["package_version"]:
        raise HTTPException(status_code=404, detail="Audiobook package segment not found")
    segment = _audio_package_segment(package, segment_id)
    if not segment:
        raise HTTPException(status_code=404, detail="Audiobook package segment not found")
    asset_name = {
        "mp3": "audio",
        "timestamps": "timestamps",
        "vtt": "vtt",
        "metadata": "metadata",
    }.get(str(asset_key or "").strip().lower())
    if not asset_name:
        raise HTTPException(status_code=404, detail="Audiobook package asset not found")
    asset = segment["assets"][asset_name]
    asset_url = _audio_package_storage_url(asset["storage"])
    if not asset_url:
        raise HTTPException(status_code=503, detail="Audiobook package storage is not configured")
    normalized_key = "mp3" if asset_name == "audio" else asset_name
    response_headers = {
        "X-Audiobook-Package-Version": package["package_version"],
    }
    if package_canary:
        response_headers.update(
            {
                "Cache-Control": "private, no-store",
                "Vary": "Cookie",
            }
        )
    return await _stream_audiobook_asset_url(
        slug,
        normalized_key,
        asset_url,
        request,
        extra_headers=response_headers,
        version_id=asset["storage"]["version_id"],
    )


@api.api_route("/reader/book/{slug}/audiobook/manifest", methods=["GET", "HEAD"])
async def reader_book_audiobook_package_manifest(
    slug: str,
    request: Request,
    principal: Optional[dict] = Depends(optional_principal),
):
    await _authorize_reading_pass_audio(request, principal, slug)
    result = await _reader_book_audiobook_package_manifest_response(slug, request)
    return _reading_pass_protected_response(result)


@api.api_route(
    "/reader/book/{slug}/audiobook/packages/{package_version}/segments/{segment_id}",
    methods=["GET", "HEAD"],
)
async def reader_book_audiobook_package_segment(
    slug: str,
    package_version: str,
    segment_id: str,
    request: Request,
    principal: Optional[dict] = Depends(optional_principal),
):
    await _authorize_reading_pass_audio(request, principal, slug)
    result = await _reader_book_audiobook_package_segment(
        slug,
        package_version,
        segment_id,
        "mp3",
        request,
    )
    return _reading_pass_protected_response(result)


@api.api_route(
    "/reader/book/{slug}/audiobook/packages/{package_version}/segments/{segment_id}/timestamps",
    methods=["GET", "HEAD"],
)
async def reader_book_audiobook_package_segment_timestamps(
    slug: str,
    package_version: str,
    segment_id: str,
    request: Request,
    principal: Optional[dict] = Depends(optional_principal),
):
    await _authorize_reading_pass_audio(request, principal, slug)
    result = await _reader_book_audiobook_package_segment(
        slug,
        package_version,
        segment_id,
        "timestamps",
        request,
    )
    return _reading_pass_protected_response(result)


@api.api_route(
    "/reader/book/{slug}/audiobook/packages/{package_version}/segments/{segment_id}/vtt",
    methods=["GET", "HEAD"],
)
async def reader_book_audiobook_package_segment_vtt(
    slug: str,
    package_version: str,
    segment_id: str,
    request: Request,
    principal: Optional[dict] = Depends(optional_principal),
):
    await _authorize_reading_pass_audio(request, principal, slug)
    result = await _reader_book_audiobook_package_segment(
        slug,
        package_version,
        segment_id,
        "vtt",
        request,
    )
    return _reading_pass_protected_response(result)


@api.api_route(
    "/reader/book/{slug}/audiobook/packages/{package_version}/segments/{segment_id}/metadata",
    methods=["GET", "HEAD"],
)
async def reader_book_audiobook_package_segment_metadata(
    slug: str,
    package_version: str,
    segment_id: str,
    request: Request,
    principal: Optional[dict] = Depends(optional_principal),
):
    await _authorize_reading_pass_audio(request, principal, slug)
    result = await _reader_book_audiobook_package_segment(
        slug,
        package_version,
        segment_id,
        "metadata",
        request,
    )
    return _reading_pass_protected_response(result)


@api.api_route("/reader/book/{slug}/audiobook/{asset_key}", methods=["GET", "HEAD"])
async def reader_book_audiobook_sidecar(
    slug: str,
    asset_key: str,
    request: Request,
    principal: Optional[dict] = Depends(optional_principal),
):
    await _authorize_reading_pass_audio(request, principal, slug)
    result = await _reader_book_audiobook_asset(slug, asset_key, request)
    return _reading_pass_protected_response(result)


# ---------- Reading Pass v2: canonical previews, leases, and positions ----------
def _reading_pass_enabled_or_404() -> None:
    if not READING_PASS_V2_ENABLED:
        raise HTTPException(status_code=404, detail={"code": "FEATURE_DISABLED", "message": "Reading Pass v2 is not enabled."})


def _reading_pass_http_error(exc: ReadingPassError) -> HTTPException:
    return HTTPException(status_code=exc.status_code, detail=exc.payload())


def _reading_pass_lease_headers(request: Request) -> tuple[str, str]:
    return (
        str(request.headers.get("x-reading-pass-session") or request.cookies.get("ear_reading_pass_session") or "").strip(),
        str(request.headers.get("x-reading-pass-lease") or request.cookies.get("ear_reading_pass_lease") or "").strip(),
    )


def _set_reading_pass_media_cookies(response: Response, result: Mapping[str, Any]) -> None:
    if result.get("content_type") != "audio" or not result.get("session_id") or not result.get("lease_token"):
        return
    max_age = READING_PASS_CONFIG.maximum_lease_seconds + READING_PASS_CONFIG.reconnect_grace_seconds
    cookie_settings = {
        "max_age": max_age,
        "httponly": True,
        "secure": COOKIE_SECURE,
        "samesite": "none" if COOKIE_SECURE else "lax",
        "path": "/api",
    }
    response.set_cookie(key="ear_reading_pass_session", value=str(result["session_id"]), **cookie_settings)
    response.set_cookie(key="ear_reading_pass_lease", value=str(result["lease_token"]), **cookie_settings)


def _clear_reading_pass_media_cookies(response: Response) -> None:
    settings = {
        "httponly": True,
        "secure": COOKIE_SECURE,
        "samesite": "none" if COOKIE_SECURE else "lax",
        "path": "/api",
    }
    response.delete_cookie(key="ear_reading_pass_session", **settings)
    response.delete_cookie(key="ear_reading_pass_lease", **settings)


async def _authorize_reading_pass_audio(request: Request, principal: Optional[dict], slug: str) -> dict:
    session_id, lease_token = _reading_pass_lease_headers(request)
    if not session_id or not lease_token:
        code = "AUTH_REQUIRED" if not principal or principal.get("role") != "user" else "PASS_REQUIRED"
        status = 401 if code == "AUTH_REQUIRED" else 403
        raise HTTPException(status_code=status, detail={"code": code, "message": "A current authenticated Reading Pass lease is required."})
    try:
        if principal and principal.get("role") == "user":
            result = await reading_pass_service.authorize(
                user_id=principal["id"],
                auth_session_id=principal.get("session_id", ""),
                session_id=session_id,
                lease_token=lease_token,
                content_type="audio",
                content_id=slug,
            )
        else:
            result = await reading_pass_service.authorize_media_credential(
                session_id=session_id,
                lease_token=lease_token,
                content_type="audio",
                content_id=slug,
            )
        native_scope = result.get("scope") or {}
        if native_scope.get(sredni_review.SCOPE_KEY) or result.get('acceptance_test_id') == sredni_profile.TEST_ID:
            book = await _reader_audio_package_book_for_slug(slug)
            verdict = _release_proxy_access_verdict(request)
            budget = await sredni_review.member_budget(db, book, result.get('user_id'), result.get('auth_session_id'),
                country=verdict.country if verdict.allowed else None, now=datetime.now(timezone.utc), session_scope=native_scope)
            if budget is None:
                raise HTTPException(status_code=403, detail={'code': 'SREDNI_REVIEW_SCOPE_DENIED'})
            request.state.sredni_initial_review_budget = budget
        if (native_scope.get("native_replacement_authorization_id")
                or (slug == "the-selfish-giant"
                    and result.get("acceptance_test_id") == native_audiobook_replacement.TEST_ID)):
            book = await _reader_audio_package_book_for_slug(slug)
            scope = await _native_replacement_member_scope(book, result.get("user_id"), request, session_scope=native_scope)
            if scope is None:
                raise HTTPException(status_code=403, detail={"code": "NATIVE_REPLACEMENT_SCOPE_DENIED"})
            request.state.native_replacement_scope = scope
        if (result.get("acceptance_test_id") == audio_acceptance_budget.TEST_ID
                or result.get("acceptance_test_id") == paired_audio_acceptance_budget.TEST_ID):
            book = await _reader_audio_package_book_for_slug(slug)
            package, _, _ = _selected_audiobook_package(book, slug, request)
            selected_scope = audio_acceptance_budget.package_scope(slug, package)
            if not selected_scope or any((result.get("scope") or {}).get(k) != v for k, v in selected_scope.items()):
                raise ReadingPassError("ACCEPTANCE_SCOPE_UNAVAILABLE", 403, "The acceptance package changed.")
        return result
    except ReadingPassError as exc:
        raise _reading_pass_http_error(exc) from exc


def _reading_pass_protected_response(response: Response) -> Response:
    if READING_PASS_V2_ENABLED:
        response.headers["Cache-Control"] = "private, no-store"
        response.headers["Pragma"] = "no-cache"
        response.headers["Vary"] = "Authorization, Cookie, X-Reading-Pass-Session, X-Reading-Pass-Lease"
    return response


async def _active_reader_segment_manifest(slug: str) -> Optional[dict]:
    return await db.reader_segment_manifests.find_one(
        {"book_slug": slug, "status": "active"},
        {"_id": 0},
    )


async def _stored_reader_segment_manifest(slug: str, segmentation_version: str, *, mongo_session=None) -> dict:
    manifest = await db.reader_segment_manifests.find_one(
        {"book_slug": slug, "segmentation_version": segmentation_version}, {"_id": 0}, session=mongo_session
    )
    if not manifest:
        raise HTTPException(status_code=404, detail={"code": "SEGMENT_VERSION_NOT_FOUND", "message": "The requested canonical version is not retained."})
    rows = await db.reader_content_segments.find(
        {"book_slug": slug, "segmentation_version": segmentation_version}, {"_id": 0}, session=mongo_session
    ).sort("page_index", 1).to_list(100000)
    expected_page_indices = list(range(1, len(rows) + 1))
    if (
        not rows
        or [int(row.get("page_index") or 0) for row in rows] != expected_page_indices
        or any(
            row.get("book_slug") != slug
            or row.get("segmentation_version") != segmentation_version
            or hashlib.sha256(str(row.get("content") or "").encode("utf-8")).hexdigest()
            != row.get("content_sha256")
            for row in rows
        )
    ):
        raise HTTPException(status_code=409, detail={"code": "SEGMENT_VERSION_INTEGRITY_FAILED", "message": "The retained canonical version is incomplete or corrupt."})
    derived = segment_manifest(rows)
    if (
        int(manifest.get("total_pages") or 0) != len(rows)
        or manifest.get("public_preview_pages") != derived["public_preview_pages"]
        or manifest.get("version") != derived["version"]
        or manifest.get("chapters") != derived["chapters"]
    ):
        raise HTTPException(status_code=409, detail={"code": "SEGMENT_VERSION_INTEGRITY_FAILED", "message": "The retained canonical manifest does not bind its stored pages."})
    return manifest


async def _reader_segment_activation_state(slug: str, *, mongo_session) -> dict:
    state = await db.reader_segment_activation_state.find_one({"book_slug": slug}, {"_id": 0}, session=mongo_session)
    if state:
        return state
    active = await db.reader_segment_manifests.find_one({"book_slug": slug, "status": "active"}, {"_id": 0}, session=mongo_session)
    if not active:
        raise HTTPException(status_code=409, detail={"code": "ACTIVE_SEGMENT_VERSION_MISSING", "message": "No active canonical version is available."})
    state = {"book_slug": slug, "active_segmentation_version": active["segmentation_version"], "generation": 0, "created_at": datetime.now(timezone.utc)}
    try:
        await db.reader_segment_activation_state.insert_one(state, session=mongo_session)
    except DuplicateKeyError:
        state = await db.reader_segment_activation_state.find_one({"book_slug": slug}, {"_id": 0}, session=mongo_session)
        if not state:
            raise
    return state


_READER_SEGMENT_OPERATION_INTENT_SCHEMA = "reader-segment-activation/v2"


def _reader_segment_operation_intent(
    *,
    book_slug: str,
    operation_kind: str,
    target_segmentation_version: str,
    expected_active_segmentation_version: Optional[str] = None,
    expected_activation_generation: Optional[int] = None,
) -> dict:
    """Return the complete durable identity for a segment activation operation.

    Operation IDs are globally unique.  The intent therefore has to bind the
    title and operation kind as well as the version preconditions; otherwise a
    valid retry for one title could be replayed against another title.
    """
    intent = {
        "schema": _READER_SEGMENT_OPERATION_INTENT_SCHEMA,
        "book_slug": book_slug,
        "operation_kind": operation_kind,
        "target_segmentation_version": target_segmentation_version,
    }
    if operation_kind == "promote":
        intent["expected_active_segmentation_version"] = expected_active_segmentation_version
        intent["expected_activation_generation"] = expected_activation_generation
    return intent


def _reader_segment_operation_digest(intent: dict) -> str:
    return hashlib.sha256(
        _json.dumps(intent, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()


def _reader_segment_operation_conflict() -> HTTPException:
    return HTTPException(
        status_code=409,
        detail={
            "code": "ACTIVATION_OPERATION_INTENT_CONFLICT",
            "message": "The operation ID is already bound to another title, operation kind, or immutable intent.",
        },
    )


def _reader_segment_legacy_operation_intent(operation: dict) -> Optional[dict]:
    """Recover only a fully evidenced v1 operation identity without rewriting it.

    The original records did carry ``book_slug`` and a result with the same
    title, but their digest omitted both title and operation kind.  We retain a
    same-title retry only if the stored result itself establishes every needed
    field and the old digest agrees.  Ambiguous or contradictory records fail
    closed rather than inheriting identity from a new request.
    """
    result = operation.get("result")
    stored_slug = operation.get("book_slug")
    if not isinstance(result, dict) or not isinstance(stored_slug, str) or not stored_slug:
        return None
    if result.get("book_slug") != stored_slug or not isinstance(result.get("segmentation_version"), str):
        return None
    if result.get("bootstrap") is True:
        if result.get("activation_generation") != 1 or "previous_segmentation_version" in result:
            return None
        legacy_intent = {"bootstrap": True, "target": result["segmentation_version"]}
        operation_kind = "bootstrap"
    else:
        previous = result.get("previous_segmentation_version")
        generation = result.get("activation_generation")
        if not isinstance(previous, str) or not isinstance(generation, int) or generation < 1:
            return None
        legacy_intent = {
            "target": result["segmentation_version"],
            "expected": previous,
            "generation": generation - 1,
        }
        operation_kind = "promote"
    legacy_digest = hashlib.sha256(
        _json.dumps(legacy_intent, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    if operation.get("intent_digest") != legacy_digest:
        return None
    return _reader_segment_operation_intent(
        book_slug=stored_slug,
        operation_kind=operation_kind,
        target_segmentation_version=result["segmentation_version"],
        expected_active_segmentation_version=legacy_intent.get("expected"),
        expected_activation_generation=legacy_intent.get("generation"),
    )


def _reader_segment_recover_operation_result(
    operation: dict,
    *,
    operation_id: str,
    request_intent: dict,
) -> dict:
    """Validate a stored durable operation before returning a retry result."""
    result = operation.get("result")
    if not isinstance(result, dict) or result.get("operation_id") != operation_id:
        raise _reader_segment_operation_conflict()

    if operation.get("operation_identity_schema") == _READER_SEGMENT_OPERATION_INTENT_SCHEMA:
        stored_intent = operation.get("intent")
        if not isinstance(stored_intent, dict):
            raise _reader_segment_operation_conflict()
        if (
            stored_intent.get("schema") != _READER_SEGMENT_OPERATION_INTENT_SCHEMA
            or operation.get("book_slug") != stored_intent.get("book_slug")
            or operation.get("operation_kind") != stored_intent.get("operation_kind")
            or operation.get("intent_digest") != _reader_segment_operation_digest(stored_intent)
            or stored_intent != request_intent
        ):
            raise _reader_segment_operation_conflict()
    else:
        # v1 records are never rewritten.  This explicit compatibility path is
        # deliberately narrower than the original lookup: title, kind, and all
        # intent fields must be evidenced by the existing record itself.
        if _reader_segment_legacy_operation_intent(operation) != request_intent:
            raise _reader_segment_operation_conflict()

    if (
        result.get("book_slug") != request_intent["book_slug"]
        or result.get("segmentation_version") != request_intent["target_segmentation_version"]
    ):
        raise _reader_segment_operation_conflict()
    if request_intent["operation_kind"] == "bootstrap":
        if result.get("bootstrap") is not True or result.get("activation_generation") != 1:
            raise _reader_segment_operation_conflict()
    elif (
        result.get("bootstrap") is True
        or result.get("previous_segmentation_version") != request_intent["expected_active_segmentation_version"]
        or result.get("activation_generation") != request_intent["expected_activation_generation"] + 1
    ):
        raise _reader_segment_operation_conflict()
    return result


async def _run_reader_segment_activation_transaction(
    operation,
    *,
    operation_id: Optional[str] = None,
    request_intent: Optional[dict] = None,
):
    """Run a bounded driver transaction and resolve a concurrent operation-ID race.

    The unique operation-id index is deliberately global.  A second transaction
    can nevertheless reach its final insert before it observes the first
    transaction's record.  Once Mongo aborts that loser, read the committed
    record outside the aborted transaction and apply the same strict recovery
    validation used by an ordinary retry.  This preserves idempotency for an
    identical request and returns the protocol conflict for every other one.
    """
    try:
        mongo_session = await client.start_session()
        async with mongo_session:
            with_transaction = getattr(mongo_session, "with_transaction", None)
            if callable(with_transaction):
                return await with_transaction(operation)
            async with mongo_session.start_transaction():
                return await operation(mongo_session)
    except DuplicateKeyError:
        if not operation_id or not request_intent:
            raise
        previous = await db.reader_segment_activation_operations.find_one(
            {"operation_id": operation_id}, {"_id": 0}
        )
        if not previous:
            raise
        return _reader_segment_recover_operation_result(
            previous, operation_id=operation_id, request_intent=request_intent
        )


async def _record_reader_segment_activation_operation(document: dict, *, mongo_session) -> None:
    """Persist the durable replay record as the final activation write."""
    await db.reader_segment_activation_operations.insert_one(document, session=mongo_session)


@api.get("/admin/reading-pass/books/{slug}/segments/active")
async def admin_reading_pass_active_segments(slug: str, admin=Depends(require_admin)):
    """Read the active immutable pointer for an expected-version promotion.

    This is intentionally metadata-only: callers use it to bind a later
    promotion request, not to reconstruct or alter a publication.
    """
    active = await _active_reader_segment_manifest(slug)
    if not active:
        raise HTTPException(status_code=404, detail={"code": "ACTIVE_SEGMENT_VERSION_MISSING", "message": "No active canonical version is available."})
    state = await db.reader_segment_activation_state.find_one({"book_slug": slug}, {"_id": 0})
    if state and state.get("active_segmentation_version") != active.get("segmentation_version"):
        raise HTTPException(status_code=409, detail={"code": "ACTIVATION_STATE_OUT_OF_SYNC", "message": "The canonical publication pointer requires investigation before promotion."})
    if state is not None and (type(state.get("generation")) is not int or state["generation"] < 0):
        raise HTTPException(status_code=409, detail={"code": "ACTIVATION_STATE_INVALID", "message": "The canonical publication generation requires investigation before promotion."})
    return {
        "book_slug": slug,
        "segmentation_version": active["segmentation_version"],
        "version": active["version"],
        "activation_generation": int((state or {}).get("generation", 0) or 0),
        # Missing legacy state can still describe a retained manifest, but is
        # not the physical pointer required by protected-session admission.
        "activation_state_present": state is not None,
    }


@api.get("/admin/books/{book_id}/serving-binding")
async def admin_open_window_serving_binding(book_id: str, response: Response, _=Depends(require_admin)):
    """One exact UUID, metadata only; no activation, cache write or source body."""
    try:
        from serving_publication_binding import (OPEN_WINDOW_UUID, OPEN_WINDOW_SLUG,
            BindingUnavailable, serving_binding_metadata)
        from catalog_truth import controlled_artifact_dir
        from utils.deployment_attestation import deployment_attestation
    except ImportError:
        from backend.serving_publication_binding import (OPEN_WINDOW_UUID, OPEN_WINDOW_SLUG,
            BindingUnavailable, serving_binding_metadata)
        from backend.catalog_truth import controlled_artifact_dir
        from backend.utils.deployment_attestation import deployment_attestation
    response.headers["Cache-Control"] = "private, no-store"
    if book_id != OPEN_WINDOW_UUID:
        raise HTTPException(status_code=404, detail={"code": "SERVING_BINDING_NOT_SUPPORTED"})
    rows = await db.books.find({"id": book_id}, {"_id": 0, "id": 1, "slug": 1}).to_list(2)
    try:
        root = controlled_artifact_dir(OPEN_WINDOW_SLUG)
        doc = await _reader_book_access_doc(OPEN_WINDOW_SLUG, populate_cache=False)
        result = serving_binding_metadata(requested_uuid=book_id, uuid_rows=rows, serving_doc=doc, root=root)
        if controlled_artifact_dir(OPEN_WINDOW_SLUG) != root:
            raise BindingUnavailable("Selected root changed during observation")
    except (BindingUnavailable, OSError, ValueError, TypeError, KeyError):
        raise HTTPException(status_code=409, detail={"code": "SERVING_BINDING_UNAVAILABLE", "message": "Exact current publication association is unavailable or ambiguous."})
    # Read only existing pointer metadata; do not build/activate canonical pages.
    active = await db.reader_segment_manifests.find({"book_slug": OPEN_WINDOW_SLUG, "status": "active"},
        {"_id": 0, "version": 1, "segmentation_version": 1}).to_list(2)
    state = await db.reader_segment_activation_state.find_one({"book_slug": OPEN_WINDOW_SLUG},
        {"_id": 0, "active_segmentation_version": 1, "generation": 1})
    if len(active) != 1 or not active[0].get("version") or not active[0].get("segmentation_version") or (state and (state.get("active_segmentation_version") != active[0].get("segmentation_version") or type(state.get("generation")) is not int or state["generation"] < 0)):
        raise HTTPException(status_code=409, detail={"code": "SERVING_BINDING_UNAVAILABLE"})
    result["canonical_pointer"] = {"manifest": active[0], "activation_generation": state["generation"] if state else 0, "generation_basis": "activation-state" if state else "existing-reader-default-without-state"}
    result["deployment"] = deployment_attestation()
    if result["deployment"]["status"] != "AVAILABLE":
        raise HTTPException(status_code=409, detail={"code": "SERVING_BINDING_UNAVAILABLE"})
    result["canonical_pointer_source_join"] = "Pointer metadata does not independently attest derivation from packet hashes"
    return result


@api.get("/admin/reading-pass/yugalanguriya/publication-inspection")
async def admin_inspect_yugalanguriya_publication(_=Depends(require_admin)):
    """Return only bounded non-secret Yugalanguriya publication metadata."""
    return await _yugalanguriya_publication_inspection()


@api.get("/admin/reading-pass/release-preflight")
async def admin_reading_pass_revocation_release_preflight(_=Depends(require_admin)):
    """Return bounded, read-only prerequisites for a text-revocation release."""
    return await _reading_pass_revocation_release_preflight()


@api.post("/admin/reading-pass/books/{slug}/segments")
async def admin_build_reading_pass_segments(slug: str, payload: ReadingPassSegmentMigrationIn, admin=Depends(require_admin)):
    return await _build_reader_segment_candidate(slug, payload, actor=f"admin:{admin.get('email', '')}")


async def _build_reader_segment_candidate(slug: str, payload: ReadingPassSegmentMigrationIn, *, actor: str):
    """Build immutable canonical pages from controlled reader truth.

    Dry-run is the default.  Activation is an explicit, audited operation and
    does not enable the global feature flag.
    """

    if payload.activate:
        raise HTTPException(status_code=409, detail={"code": "VERSIONED_PROMOTION_REQUIRED", "message": "Build candidates first, then use the versioned promotion operation."})
    book = await _reader_book_access_doc(slug)
    if not book:
        raise HTTPException(status_code=404, detail="Controlled reader edition not found")
    chapters = []
    for chapter in sorted(book.get("chapters") or [], key=lambda row: int(row.get("order", 0) or 0)):
        content = await _reader_chapter_content(slug, str(chapter.get("id") or ""))
        chapters.append({**chapter, "content": content})
    records = canonical_page_records(
        book_slug=slug,
        chapters=chapters,
        target_characters=payload.target_characters,
        segmentation_version=payload.segmentation_version,
    )
    manifest = segment_manifest(records)
    result = {
        "book_slug": slug,
        "segmentation_version": payload.segmentation_version,
        **manifest,
        "dry_run": payload.dry_run,
        "activated": False,
    }
    if payload.dry_run:
        return result

    mongo_session = await client.start_session()
    async with mongo_session:
        async with mongo_session.start_transaction():
            existing = await db.reader_content_segments.find(
                {"book_slug": slug, "segmentation_version": payload.segmentation_version},
                {"_id": 0, "page_index": 1, "content_sha256": 1},
                session=mongo_session,
            ).sort("page_index", 1).to_list(100000)
            expected = [(row["page_index"], row["content_sha256"]) for row in records]
            actual = [(row["page_index"], row.get("content_sha256", "")) for row in existing]
            if existing and actual != expected:
                raise HTTPException(
                    status_code=409,
                    detail={"code": "IMMUTABLE_SEGMENT_CONFLICT", "message": "This segmentation version already has different content."},
                )
            if not existing and records:
                created_at = datetime.now(timezone.utc)
                await db.reader_content_segments.insert_many(
                    [{**row, "created_at": created_at, "created_by": actor} for row in records],
                    ordered=True,
                    session=mongo_session,
                )
            await db.reader_segment_manifests.update_one(
                {"book_slug": slug, "segmentation_version": payload.segmentation_version},
                {"$setOnInsert": {**manifest, "id": str(uuid.uuid4()), "status": "prepared", "created_at": datetime.now(timezone.utc), "created_by": actor}},
                upsert=True,
                session=mongo_session,
            )
            stored = await _stored_reader_segment_manifest(
                slug, payload.segmentation_version, mongo_session=mongo_session
            )
            if (
                stored.get("version") != manifest["version"]
                or int(stored.get("total_pages") or 0) != len(records)
                or stored.get("chapters") != manifest["chapters"]
            ):
                raise HTTPException(
                    status_code=409,
                    detail={
                        "code": "IMMUTABLE_SEGMENT_CONFLICT",
                        "message": "The retained candidate does not match the derived canonical projection.",
                    },
                )
            result["prepared"] = True
    return result


@api.post("/admin/reading-pass/books/{slug}/segments/promote")
@_public_metadata_mutation
async def admin_promote_reading_pass_segments(slug: str, payload: ReadingPassSegmentPromotionIn, admin=Depends(require_admin)):
    """Atomically promote or recover a retained, verified immutable version."""
    intent = _reader_segment_operation_intent(
        book_slug=slug,
        operation_kind="promote",
        target_segmentation_version=payload.target_segmentation_version,
        expected_active_segmentation_version=payload.expected_active_segmentation_version,
        expected_activation_generation=payload.expected_activation_generation,
    )
    intent_digest = _reader_segment_operation_digest(intent)

    async def promote(mongo_session):
        previous = await db.reader_segment_activation_operations.find_one({"operation_id": payload.operation_id}, {"_id": 0}, session=mongo_session)
        if previous:
            return _reader_segment_recover_operation_result(
                previous, operation_id=payload.operation_id, request_intent=intent
            )
        state = await _reader_segment_activation_state(slug, mongo_session=mongo_session)
        if state.get("active_segmentation_version") != payload.expected_active_segmentation_version or int(state.get("generation", 0)) != payload.expected_activation_generation:
            raise HTTPException(status_code=409, detail={"code": "STALE_ACTIVE_SEGMENT_VERSION", "message": "The active canonical version changed; refresh before promotion."})
        if payload.target_segmentation_version == payload.expected_active_segmentation_version:
            raise HTTPException(status_code=409, detail={"code": "SEGMENT_VERSION_ALREADY_ACTIVE", "message": "The requested version is already active."})
        active = await _stored_reader_segment_manifest(
            slug, payload.expected_active_segmentation_version, mongo_session=mongo_session
        )
        if active.get("status") != "active":
            raise HTTPException(status_code=409, detail={"code": "STALE_ACTIVE_SEGMENT_VERSION", "message": "The expected canonical version is no longer active."})
        target = await _stored_reader_segment_manifest(slug, payload.target_segmentation_version, mongo_session=mongo_session)
        # A revocation is bound to the currently selected immutable
        # publication, not an undocumented permanent title-wide ban.  Retain
        # its complete record as history when a separately authorized,
        # compare-and-set promotion selects a replacement version.  Malformed
        # history is not silently overwritten.
        historical_revocations = state.get("text_revocation_history", [])
        if not isinstance(historical_revocations, list):
            raise HTTPException(status_code=503, detail={"code": "SEGMENT_AUTHORITY_UNAVAILABLE", "message": "The publication authority history could not be verified."})
        try:
            current_revocation = reading_pass_service._text_revocation(state)
            retained_revocations = []
            for entry in historical_revocations:
                if not isinstance(entry, dict) or not isinstance(entry.get("revocation"), dict):
                    raise ReadingPassError("CONTENT_AUTHORITY_UNAVAILABLE", 503, "The publication authority history could not be verified.")
                retained_revocations.append(reading_pass_service._text_revocation({"text_revocation": entry["revocation"]}))
        except ReadingPassError as exc:
            raise _reading_pass_http_error(exc) from exc
        if any(
            record
            and record["segmentation_version"] == payload.target_segmentation_version
            and record["manifest_version"] == target.get("version")
            for record in [current_revocation, *retained_revocations]
        ):
            raise HTTPException(status_code=409, detail={"code": "TEXT_PUBLICATION_ALREADY_REVOKED", "message": "A revoked publication cannot be reactivated by promotion or rollback."})
        now = datetime.now(timezone.utc)
        pointer_update = {
            "active_segmentation_version": payload.target_segmentation_version,
            "generation": payload.expected_activation_generation + 1,
            "updated_at": now,
        }
        pointer_unset = {}
        if current_revocation:
            pointer_update["text_revocation_history"] = [
                *historical_revocations,
                {
                    "revocation": current_revocation,
                    "superseded_at": now,
                    "superseded_by_activation_generation": payload.expected_activation_generation + 1,
                    "superseded_by_segmentation_version": payload.target_segmentation_version,
                },
            ]
            pointer_unset["text_revocation"] = ""
        updated = await db.reader_segment_activation_state.update_one(
            {"book_slug": slug, "active_segmentation_version": payload.expected_active_segmentation_version, "generation": payload.expected_activation_generation},
            {"$set": pointer_update, **({"$unset": pointer_unset} if pointer_unset else {})}, session=mongo_session,
        )
        if updated.modified_count != 1:
            raise HTTPException(status_code=409, detail={"code": "STALE_ACTIVE_SEGMENT_VERSION", "message": "The active canonical version changed; refresh before promotion."})
        await db.reader_segment_manifests.update_one({"book_slug": slug, "segmentation_version": payload.expected_active_segmentation_version, "status": "active"}, {"$set": {"status": "archived", "archived_at": now}}, session=mongo_session)
        promoted = await db.reader_segment_manifests.update_one({"book_slug": slug, "segmentation_version": payload.target_segmentation_version, "status": {"$in": ["prepared", "archived"]}}, {"$set": {"status": "active", "activated_at": now, "activated_by": f"admin:{admin.get('email', '')}"}}, session=mongo_session)
        if promoted.modified_count != 1:
            raise HTTPException(status_code=409, detail={"code": "SEGMENT_PROMOTION_CONFLICT", "message": "The retained target cannot be promoted."})
        result = {"book_slug": slug, "operation_id": payload.operation_id, "previous_segmentation_version": payload.expected_active_segmentation_version, "segmentation_version": payload.target_segmentation_version, "activation_generation": payload.expected_activation_generation + 1, "version": target["version"], "total_pages": target["total_pages"], "activated": True}
        await db.reading_pass_audit.insert_one({"id": str(uuid.uuid4()), "event": "canonical_segments_promoted", "book_slug": slug, "operation_id": payload.operation_id, "intent_digest": intent_digest, "actor": f"admin:{admin.get('email', '')}", "created_at": now}, session=mongo_session)
        await _record_reader_segment_activation_operation(
            {"id": str(uuid.uuid4()), "book_slug": slug, "operation_id": payload.operation_id, "operation_identity_schema": _READER_SEGMENT_OPERATION_INTENT_SCHEMA, "operation_kind": "promote", "intent": intent, "intent_digest": intent_digest, "result": result, "created_at": now},
            mongo_session=mongo_session,
        )
        return result

    return await _run_reader_segment_activation_transaction(
        promote, operation_id=payload.operation_id, request_intent=intent
    )


@api.post("/admin/reading-pass/books/{slug}/segments/bootstrap")
@_public_metadata_mutation
async def admin_bootstrap_reading_pass_segments(slug: str, payload: ReadingPassSegmentBootstrapIn, admin=Depends(require_admin)):
    return await _bootstrap_reader_segment_candidate(slug, payload, actor=f"admin:{admin.get('email', '')}")


@_public_metadata_mutation
async def _bootstrap_reader_segment_candidate(slug: str, payload: ReadingPassSegmentBootstrapIn, *, actor: str):
    """Create the first active pointer for an otherwise uninitialized title.

    This is intentionally not a compatibility alias for the retired build
    ``activate`` flag.  It cannot replace an active or archived publication,
    and it records the same durable operation result used for recovery.
    """
    intent = _reader_segment_operation_intent(
        book_slug=slug,
        operation_kind="bootstrap",
        target_segmentation_version=payload.target_segmentation_version,
    )
    intent_digest = _reader_segment_operation_digest(intent)

    async def bootstrap(mongo_session):
        previous = await db.reader_segment_activation_operations.find_one({"operation_id": payload.operation_id}, {"_id": 0}, session=mongo_session)
        if previous:
            return _reader_segment_recover_operation_result(
                previous, operation_id=payload.operation_id, request_intent=intent
            )
        if await db.reader_segment_activation_state.find_one({"book_slug": slug}, {"_id": 1}, session=mongo_session):
            raise HTTPException(status_code=409, detail={"code": "ACTIVE_SEGMENT_VERSION_EXISTS", "message": "This title already has a versioned publication pointer."})
        if await db.reader_segment_manifests.find_one({"book_slug": slug, "status": "active"}, {"_id": 1}, session=mongo_session):
            raise HTTPException(status_code=409, detail={"code": "ACTIVE_SEGMENT_VERSION_EXISTS", "message": "This title already has an active canonical version."})
        target = await _stored_reader_segment_manifest(slug, payload.target_segmentation_version, mongo_session=mongo_session)
        now = datetime.now(timezone.utc)
        try:
            promoted = await db.reader_segment_manifests.update_one(
                {"book_slug": slug, "segmentation_version": payload.target_segmentation_version, "status": "prepared"},
                {"$set": {"status": "active", "activated_at": now, "activated_by": actor}},
                session=mongo_session,
            )
            if promoted.modified_count != 1:
                raise HTTPException(status_code=409, detail={"code": "SEGMENT_PROMOTION_CONFLICT", "message": "The retained candidate cannot be initialized."})
            await db.reader_segment_activation_state.insert_one(
                {"book_slug": slug, "active_segmentation_version": payload.target_segmentation_version, "generation": 1, "created_at": now},
                session=mongo_session,
            )
        except DuplicateKeyError as exc:
            # A concurrent bootstrap won the unique active-pointer or active
            # manifest slot.  Surface a stable protocol conflict, and let the
            # transaction abort all writes from this losing attempt.
            raise HTTPException(status_code=409, detail={"code": "ACTIVE_SEGMENT_VERSION_EXISTS", "message": "This title already has a versioned publication pointer."}) from exc
        result = {"book_slug": slug, "operation_id": payload.operation_id, "segmentation_version": payload.target_segmentation_version, "activation_generation": 1, "version": target["version"], "total_pages": target["total_pages"], "activated": True, "bootstrap": True}
        await db.reading_pass_audit.insert_one({"id": str(uuid.uuid4()), "event": "canonical_segments_bootstrapped", "book_slug": slug, "operation_id": payload.operation_id, "intent_digest": intent_digest, "actor": actor, "created_at": now}, session=mongo_session)
        await _record_reader_segment_activation_operation(
            {"id": str(uuid.uuid4()), "book_slug": slug, "operation_id": payload.operation_id, "operation_identity_schema": _READER_SEGMENT_OPERATION_INTENT_SCHEMA, "operation_kind": "bootstrap", "intent": intent, "intent_digest": intent_digest, "result": result, "created_at": now},
            mongo_session=mongo_session,
        )
        return result

    return await _run_reader_segment_activation_transaction(
        bootstrap, operation_id=payload.operation_id, request_intent=intent
    )


async def _initialize_authorized_reader_release() -> list[dict]:
    """Run the owner's exact deployment initialization, never a promotion.

    This prepares source-bound pages through the existing immutable service
    and creates only an absent pointer through its audited transaction. It is
    not a public endpoint, an admin impersonation, or a country observation.
    Actual delivery keeps the signed India, entitlement and revocation gates.
    """
    if _acceptance_release_containment():
        return [{"status": "HELD_ACCEPTANCE_RELEASE_CONTAINMENT"}]
    if ENVIRONMENT != "production":
        return []
    if not READING_PASS_V2_ENABLED:
        logger.info("Approved Reader initialization: %s", _json.dumps({"status": "HELD_READING_PASS_DISABLED"}))
        return []
    actor = "system:owner-authorized-reader-bootstrap-v1"
    results = []
    try:
        plan = read_json_file(Path(__file__).parent / "data" / "approved_reader_bootstrap.json")
        if (plan.get("schema") != "earnalism.approved-reader-bootstrap.v1"
            or plan.get("bootstrap_only") is not True or plan.get("territory") != "IN"
            or plan.get("target_characters") != 3200):
            raise ValueError("invalid exact release initialization plan")
        entries = plan.get("titles")
        if not isinstance(entries, list) or len({row["slug"] for row in entries}) != len(entries):
            raise ValueError("invalid exact release title scope")
        accepted, revoked = load_production_registry()
        # The exact uniqueness constraints are the cross-replica activation
        # lock. Install only missing indexes, retaining all existing data and
        # indexes; conflicts/duplicates hold safely, never repair or delete.
        required_indexes = {
            "reader_content_segments": [([("book_slug", 1), ("page_index", 1), ("segmentation_version", 1)], None)],
            "reader_segment_manifests": [([("book_slug", 1), ("segmentation_version", 1)], None), ([("book_slug", 1)], {"status": "active"})],
            "reader_segment_activation_state": [([("book_slug", 1)], None)],
            "reader_segment_activation_operations": [([("operation_id", 1)], None)],
        }
        for collection, constraints in required_indexes.items():
            indexes = await db[collection].index_information()
            for keys, partial in constraints:
                def present():
                    return any(index.get("unique") is True and list(index.get("key", [])) == keys
                               and index.get("partialFilterExpression") == partial for index in indexes.values())
                if not present():
                    options = {"unique": True}
                    if partial is not None:
                        options["partialFilterExpression"] = partial
                    await db[collection].create_index(keys, **options)
                    indexes = await db[collection].index_information()
                if not present():
                    raise ValueError("canonical activation uniqueness prerequisite unavailable")
    except Exception as exc:
        logger.error("Approved Reader initialization held: %s", type(exc).__name__)
        return [{"status": "HELD_INITIALIZATION_PREREQUISITE"}]

    for entry in entries:
        slug = entry["slug"]
        result = {"slug": slug, "status": "HELD"}
        try:
            if not _is_controlled_public_slug(slug):
                raise ValueError("title is not in the approved Reader scope")
            record, components = _release_rights_artifact(slug)
            if (not record or record.get("decision_id") != entry.get("decision_id")
                or record_sha256(record) != entry.get("record_sha256")):
                raise ValueError("exact accepted decision changed")
            # This is offline validation of the configured release territory;
            # no production request or observed user country is asserted here.
            for action in ("reader_manifest", "reader_chapter", "reading_pass_page"):
                verdict = evaluate_runtime_path(
                    action, record=record, edition_id=slug, operator_id=RELEASE_RIGHTS_OPERATOR_ID,
                    country=plan["territory"], country_trusted=True, required_components=components,
                    accepted_records=accepted, revoked_decision_ids=revoked, now=datetime.now(timezone.utc),
                )
                if verdict.passed is not True:
                    raise ValueError("exact text use or component approval unavailable")
            if not await _reader_book_access_doc(slug):
                raise ValueError("approved source package is incomplete")
            # Any existing pointer includes suspended/revoked history and is
            # never automatically promoted, repaired, reset or overwritten.
            if await db.reader_segment_activation_state.find_one({"book_slug": slug}, {"_id": 1}):
                result["status"] = "PRESERVED_EXISTING_POINTER"
            elif await _active_reader_segment_manifest(slug):
                result["status"] = "PRESERVED_EXISTING_ACTIVE_VERSION"
            else:
                version = "approved-html-v1-" + entry["record_sha256"][:32]
                retained = await db.reader_segment_manifests.find({"book_slug": slug}, {"_id": 0}).to_list(100000)
                if any(row.get("segmentation_version") != version or row.get("created_by") != actor
                       or row.get("status") != "prepared" for row in retained):
                    result["status"] = "PRESERVED_RETAINED_OPERATOR_VERSION"
                else:
                    await _build_reader_segment_candidate(
                        slug, ReadingPassSegmentMigrationIn(segmentation_version=version,
                            target_characters=3200, dry_run=False, activate=False), actor=actor,
                    )
                    # Reuse exact checksum/parity verification and the existing
                    # expected-absence transaction; a concurrent winner is safe.
                    activated = await _bootstrap_reader_segment_candidate(
                        slug, ReadingPassSegmentBootstrapIn(target_segmentation_version=version,
                            operation_id="approved-reader-init:" + slug + ":" + entry["record_sha256"]), actor=actor,
                    )
                    result.update(status="INITIALIZED", version=activated["version"], total_pages=activated["total_pages"])
        except asyncio.CancelledError:
            raise
        except Exception as exc:
            result.update(status="HELD", reason=type(exc).__name__)
        results.append(result)
        logger.info("Approved Reader initialization: %s", _json.dumps(result, sort_keys=True))
    return results


@api.post("/admin/reading-pass/books/{slug}/text-revocation")
@_public_metadata_mutation
async def admin_revoke_reading_pass_text_publication(
    slug: str,
    payload: ReadingPassTextPublicationRevocationIn,
    admin=Depends(require_admin),
):
    """Durably revoke one active protected-text publication.

    This administrative writer is intentionally one-way: it records a
    server-timed cutoff and terminalizes matching active text leases. It does
    not accept a client-supplied cutoff, activate a title, decide rights, or
    provide an un-revoke path.
    """

    canonical_slug = str(slug or "").strip().lower()
    if not canonical_slug:
        raise HTTPException(status_code=404, detail={"code": "CONTENT_NOT_AUTHORIZED", "message": "Book not found."})
    # The service resolves an exact durable operation replay before checking
    # current authority in the same transaction. A pre-transaction pointer
    # check here would hide a committed result after a subsequent promotion.
    # New intents still require the exact active pointer and manifest there.
    try:
        return await reading_pass_service.revoke_text_publication(
            book_slug=canonical_slug,
            expected_activation_generation=payload.expected_activation_generation,
            expected_segmentation_version=payload.expected_segmentation_version,
            expected_manifest_version=payload.expected_manifest_version,
            operation_id=payload.operation_id,
            reason=payload.reason,
            actor_id=str(admin.get("id") or ""),
        )
    except ReadingPassError as exc:
        raise _reading_pass_http_error(exc) from exc


@api.post("/admin/reading-pass/audiobooks/{slug}/preview")
async def admin_register_reading_pass_preview(
    slug: str,
    payload: ReadingPassPreviewActivationIn,
    admin=Depends(require_admin),
):
    """Audiobook public previews are disabled for the controlled release."""

    raise HTTPException(
        status_code=404,
        detail={"code": "AUDIO_PREVIEW_DISABLED", "message": "Audiobook previews are unavailable."},
    )


@api.get("/reading-pass/config")
async def reading_pass_config():
    return {
        "enabled": READING_PASS_V2_ENABLED,
        "public_text_pages": PUBLIC_TEXT_PAGE_COUNT,
        "public_audio_seconds": PUBLIC_AUDIO_PREVIEW_SECONDS,
        "heartbeat_seconds": READING_PASS_CONFIG.heartbeat_seconds,
        "maximum_lease_seconds": READING_PASS_CONFIG.maximum_lease_seconds,
        "reconnect_grace_seconds": READING_PASS_CONFIG.reconnect_grace_seconds,
        "text_inactivity_seconds": READING_PASS_CONFIG.text_inactivity_seconds,
    }


@api.get("/admin/reading-pass/health")
async def admin_reading_pass_health(admin=Depends(require_admin)):
    """Return non-PII invariants for dashboards and staged-rollout alerts."""

    now = datetime.now(timezone.utc)
    since = now - timedelta(hours=1)
    overdue_before = now - timedelta(seconds=READING_PASS_CONFIG.reconnect_grace_seconds)
    active_sessions, overdue_sessions, negative_wallets, wallet_alias_mismatches, open_integrity_alerts = await asyncio.gather(
        db.reading_pass_sessions.count_documents({"status": {"$in": ["active", "paused"]}}),
        db.reading_pass_sessions.count_documents(
            {"status": "active", "lease_expires_at": {"$lt": overdue_before}}
        ),
        db.users.count_documents(
            {"role": "user", "reading_seconds_balance": {"$lt": 0}}
        ),
        db.users.count_documents(
            {"role": "user", "$expr": {"$ne": ["$reading_seconds_balance", "$wallet_seconds"]}}
        ),
        db.wallet_integrity_alerts.count_documents({"status": "open"}),
    )
    event_rows = await db.reading_pass_audit.aggregate(
        [
            {"$match": {"created_at": {"$gte": since}}},
            {"$group": {"_id": "$event", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}},
        ]
    ).to_list(100)
    ledger_mismatch_rows = await db.users.aggregate(
        [
            {"$match": {"role": "user"}},
            {
                "$lookup": {
                    "from": "wallet_ledger",
                    "let": {"health_user_id": "$id"},
                    "pipeline": [
                        {"$match": {"$expr": {"$eq": ["$user_id", "$$health_user_id"]}}},
                        {
                            "$group": {
                                "_id": None,
                                "balance": {
                                    "$sum": {
                                        "$ifNull": [
                                            "$signed_seconds",
                                            {
                                                "$subtract": [
                                                    {"$ifNull": ["$credit", 0]},
                                                    {"$ifNull": ["$debit", 0]},
                                                ]
                                            },
                                        ]
                                    }
                                },
                            }
                        },
                    ],
                    "as": "ledger_summary",
                }
            },
            {
                "$project": {
                    "wallet_balance": {"$ifNull": ["$reading_seconds_balance", 0]},
                    "ledger_balance": {
                        "$ifNull": [{"$arrayElemAt": ["$ledger_summary.balance", 0]}, 0]
                    },
                }
            },
            {"$match": {"$expr": {"$ne": ["$wallet_balance", "$ledger_balance"]}}},
            {"$count": "count"},
        ]
    ).to_list(1)
    ledger_balance_mismatches = int((ledger_mismatch_rows[0] if ledger_mismatch_rows else {}).get("count", 0))
    events = {str(row.get("_id") or "unknown"): int(row.get("count", 0)) for row in event_rows}
    healthy = (
        overdue_sessions == 0
        and negative_wallets == 0
        and wallet_alias_mismatches == 0
        and ledger_balance_mismatches == 0
        and open_integrity_alerts == 0
    )
    if not healthy:
        logger.error(
            "reading_pass_invariant_violation overdue_sessions=%s negative_wallets=%s alias_mismatches=%s ledger_mismatches=%s open_integrity_alerts=%s",
            overdue_sessions,
            negative_wallets,
            wallet_alias_mismatches,
            ledger_balance_mismatches,
            open_integrity_alerts,
        )
    return {
        "feature_enabled": READING_PASS_V2_ENABLED,
        "healthy": healthy,
        "checked_at": now.isoformat(),
        "window_seconds": 3600,
        "active_sessions": active_sessions,
        "overdue_active_sessions": overdue_sessions,
        "negative_wallets": negative_wallets,
        "wallet_alias_mismatches": wallet_alias_mismatches,
        "ledger_balance_mismatches": ledger_balance_mismatches,
        "open_wallet_integrity_alerts": open_integrity_alerts,
        "events": events,
        "alert_on": [
            "negative_wallets",
            "wallet_alias_mismatches",
            "ledger_balance_mismatches",
            "open_wallet_integrity_alerts",
            "overdue_active_sessions",
            "suspected_replay",
            "device_transfer",
            "device_revoked",
        ],
        "actor": admin.get("email", "admin"),
    }


@api.get("/reading-pass/wallet")
async def reading_pass_wallet(user=Depends(require_user)):
    _reading_pass_enabled_or_404()
    try:
        return await reading_pass_service.wallet_state(user["id"])
    except ReadingPassError as exc:
        raise _reading_pass_http_error(exc) from exc


@api.get("/reading-pass/books/{slug}/manifest")
async def reading_pass_book_manifest(slug: str, response: Response):
    _reading_pass_enabled_or_404()
    book = await _reader_book_access_doc(slug)
    if not book:
        raise HTTPException(status_code=404, detail={"code": "CONTENT_NOT_AUTHORIZED", "message": "Book not found."})
    manifest = await _active_reader_segment_manifest(slug)
    if not manifest:
        raise HTTPException(status_code=503, detail={"code": "SEGMENTS_NOT_READY", "message": "Canonical reading pages are not ready."})
    manifest = await _stored_reader_segment_manifest(slug, manifest["segmentation_version"])
    response.headers["Cache-Control"] = "public, max-age=60, stale-while-revalidate=300"
    chapters = canonicalize_segment_manifest_chapters(
        manifest.get("chapters", []),
        book.get("chapters", []),
    )
    return {
        "book_slug": slug,
        "version": manifest["version"],
        "segmentation_version": manifest["segmentation_version"],
        "total_pages": int(manifest["total_pages"]),
        "public_preview_pages": PUBLIC_TEXT_PAGE_COUNT,
        "chapters": chapters,
    }


# Match the existing canonical ingestion target while separately bounding
# markup bytes. These are server payload limits, not viewport page estimates.
PUBLIC_READER_SEGMENT_TEXT_LIMIT = 3_200
PUBLIC_READER_SEGMENT_HTML_BYTES_LIMIT = 65_536


def _bounded_public_reader_segment(content: str) -> bool:
    if not isinstance(content, str) or len(content.encode("utf-8")) > PUBLIC_READER_SEGMENT_HTML_BYTES_LIMIT:
        return False
    blocks = _canonical_reader_content_blocks(content)
    if "\n".join(blocks).strip() == content:
        # Ingestion sums block text before inserting serialization newlines.
        # Exclude only those proven separators, never normalize legacy bodies.
        text_size = sum(len(html.unescape(re.sub(r"<[^>]+>", "", block))) for block in blocks)
    else:
        text_size = len(html.unescape(re.sub(r"<[^>]+>", "", content)))
    return text_size <= PUBLIC_READER_SEGMENT_TEXT_LIMIT


@api.get("/reader/book/{slug}/pages/{page_index}")
@api.get("/reading-pass/books/{slug}/pages/{page_index}")
async def reading_pass_book_page(
    slug: str,
    page_index: int,
    request: Request,
    response: Response,
    principal: Optional[dict] = Depends(optional_principal),
):
    _reading_pass_enabled_or_404()
    if page_index < 1:
        raise HTTPException(status_code=404, detail={"code": "CONTENT_NOT_AUTHORIZED", "message": "Page not found."})
    # Resolve the controlled publication truth before consulting a retained
    # segment manifest.  Segment records can outlive a publication decision;
    # they must never restore page delivery for a quarantined or unavailable
    # edition.
    book = await _reader_book_access_doc(slug)
    if not book:
        raise HTTPException(status_code=404, detail={"code": "CONTENT_NOT_AUTHORIZED", "message": "Book not found."})
    manifest = await _active_reader_segment_manifest(slug)
    if not manifest:
        raise HTTPException(status_code=503, detail={"code": "SEGMENTS_NOT_READY", "message": "Canonical reading pages are not ready."})
    manifest = await _stored_reader_segment_manifest(slug, manifest["segmentation_version"])
    preview = public_text_page(page_index)
    session_id, lease_token = _reading_pass_lease_headers(request)
    # A visual preview can end inside canonical unit 1, 2 or 3. Full delivery
    # of any such unit must use the same publication-bound lease as later units.
    protected_delivery = not preview or bool(session_id or lease_token)
    if protected_delivery:
        if not principal or principal.get("role") != "user":
            raise HTTPException(status_code=401, detail={"code": "AUTH_REQUIRED", "message": "Sign in to continue beyond the free preview."})
        if principal.get("status") == "blocked":
            raise HTTPException(status_code=403, detail={"code": "CONTENT_NOT_AUTHORIZED", "message": "This account cannot access protected content."})
        session_id, lease_token = _reading_pass_lease_headers(request)
        if not session_id or not lease_token:
            raise HTTPException(status_code=403, detail={"code": "PASS_REQUIRED", "message": "A current Reading Pass lease is required."})
        try:
            session_doc = await reading_pass_service.authorize(
                user_id=principal["id"],
                auth_session_id=principal.get("session_id", ""),
                session_id=session_id,
                lease_token=lease_token,
                content_type="text",
                content_id=slug,
            )
        except ReadingPassError as exc:
            raise _reading_pass_http_error(exc) from exc
        scope = session_doc.get("scope") if isinstance(session_doc.get("scope"), dict) else {}
        if ENVIRONMENT == "production" and PUBLIC_READER_EXPOSURE_ENABLED:
            entitlement_kind = session_doc.get("entitlement_kind")
            access_mode = _title_text_access_mode(slug)
            expected_kind = FREE_INDIA_READER_ENTITLEMENT if access_mode == "PILOT_FULL_FREE" else "metered"
            policy_allowed = (
                _free_india_reader_verdict(request, slug) if access_mode == "PILOT_FULL_FREE"
                else _commercial_india_reader_verdict(request, slug)
            )
            if access_mode is None or entitlement_kind != expected_kind or scope.get("release_country") != "IN" or not policy_allowed:
                raise HTTPException(status_code=403, detail={"code": "CONTENT_NOT_AUTHORIZED"})
        segmentation_version = str(scope.get("segmentation_version") or "")
        manifest_version = str(scope.get("manifest_version") or "")
        if not segmentation_version or not manifest_version:
            raise HTTPException(
                status_code=409,
                detail={"code": "LEGACY_SESSION_PUBLICATION_VERSION_UNVERIFIED", "message": "Restart the reading session to bind it to a canonical publication version."},
            )
        manifest = await _stored_reader_segment_manifest(slug, segmentation_version)
        if manifest.get("version") != manifest_version:
            raise HTTPException(
                status_code=409,
                detail={"code": "PUBLICATION_VERSION_MISMATCH", "message": "The reading session is not bound to this retained canonical version."},
            )
        response.headers["Cache-Control"] = "private, no-store"
        response.headers["Pragma"] = "no-cache"
        response.headers["Vary"] = "Authorization, X-Reading-Pass-Session, X-Reading-Pass-Lease"
    else:
        response.headers["Cache-Control"] = "public, max-age=300, immutable"

    projection = {"_id": 0, "content": 1, "content_sha256": 1, "page_index": 1, "chapter_id": 1, "chapter_title": 1}
    segment = await db.reader_content_segments.find_one(
        {
            "book_slug": slug,
            "page_index": page_index,
            "segmentation_version": manifest["segmentation_version"],
        },
        projection,
    )
    if not segment:
        raise HTTPException(status_code=404, detail={"code": "CONTENT_NOT_AUTHORIZED", "message": "Page not found."})
    if not protected_delivery and not _bounded_public_reader_segment(segment.get("content", "")):
        # Never clip a retained immutable segment under its original hash. An
        # oversized legacy block is unavailable as a preview until ordinary
        # Reading Pass authorization succeeds, including for short editions.
        raise HTTPException(status_code=403, detail={
            "code": "PREVIEW_REQUIRES_PASS",
            "message": "This edition's preview cannot be shown safely. Use a valid Reading Pass to continue.",
        })

    return {
        "book_slug": slug,
        "page_index": page_index,
        "total_pages": int(manifest["total_pages"]),
        "segmentation_version": manifest["segmentation_version"],
        "manifest_version": manifest["version"],
        "is_preview": preview,
        "chapter_id": segment.get("chapter_id", ""),
        "chapter_title": canonical_segment_chapter_title(
            book.get("chapters", []),
            segment.get("chapter_id"),
            segment.get("chapter_title", ""),
        ),
        "content_sha256": segment.get("content_sha256", ""),
        "content": segment.get("content", ""),
    }


async def _reading_pass_start(payload: ReadingPassSessionStartIn, user: dict, response: Response, *, transfer: bool, request: Request | None = None) -> dict:
    _reading_pass_enabled_or_404()
    content_type = str(payload.content_type or "").lower()
    scope: dict[str, Any] = {}
    if content_type == "text":
        page_index = int(payload.canonical_page_index or 0)
        if page_index <= PUBLIC_TEXT_PAGE_COUNT and not payload.require_protected_text:
            return {"status": "Preview", "balance_seconds": await _cached_user_wallet_seconds(user["id"]), "preview": True}
        # Retained segment records are not Reader authority.  Resolve the
        # current controlled-publication decision before touching a manifest,
        # page record, or the metered session service.  In particular, a held
        # title's retained records must not be sufficient to start or transfer
        # a protected Reading Pass session.
        try:
            book = await _reader_book_access_doc(payload.content_id)
        except HTTPException:
            raise
        except Exception as exc:
            logger.warning(
                "Reading Pass text admission authority unavailable: error_type=%s",
                type(exc).__name__,
            )
            raise HTTPException(
                status_code=503,
                detail={
                    "code": "CONTENT_AUTHORITY_UNAVAILABLE",
                    "message": "Reader availability could not be verified.",
                },
            ) from exc
        if not book:
            raise HTTPException(
                status_code=404,
                detail={"code": "CONTENT_NOT_AUTHORIZED", "message": "Book not found."},
            )
        canonical_content_id = str(book.get("slug") or "").strip().lower()
        if not canonical_content_id:
            logger.warning(
                "Reading Pass text admission authority returned no canonical identity"
            )
            raise HTTPException(
                status_code=503,
                detail={
                    "code": "CONTENT_AUTHORITY_UNAVAILABLE",
                    "message": "Reader availability could not be verified.",
                },
            )
        manifest = await _active_reader_segment_manifest(canonical_content_id)
        if manifest:
            manifest = await _stored_reader_segment_manifest(
                canonical_content_id, manifest["segmentation_version"]
            )
        activation_state = await db.reader_segment_activation_state.find_one(
            {"book_slug": canonical_content_id},
            {"_id": 0, "active_segmentation_version": 1, "generation": 1, "text_revocation": 1},
        )
        if (
            not manifest
            or not activation_state
            or activation_state.get("active_segmentation_version") != manifest.get("segmentation_version")
            or not isinstance(activation_state.get("generation"), int)
        ):
            raise HTTPException(
                status_code=503,
                detail={
                    "code": "CONTENT_AUTHORITY_UNAVAILABLE",
                    "message": "Reader availability could not be verified.",
                },
            )
        text_revocation = activation_state.get("text_revocation")
        if isinstance(text_revocation, dict) and text_revocation.get("status") == "revoked":
            raise HTTPException(
                status_code=403,
                detail={"code": "CONTENT_REVOKED", "message": "This protected text is no longer available."},
            )
        exists = bool(
            manifest
            and await db.reader_content_segments.find_one(
                {
                    "book_slug": canonical_content_id,
                    "page_index": page_index,
                    "segmentation_version": manifest["segmentation_version"],
                },
                {"_id": 1},
            )
        )
        if not exists:
            raise HTTPException(status_code=404, detail={"code": "CONTENT_NOT_AUTHORIZED", "message": "Canonical page not found."})
        scope = {
            "canonical_page_index": page_index,
            "segmentation_version": manifest["segmentation_version"],
            "manifest_version": manifest["version"],
            "authority_activation_generation": activation_state["generation"],
        }
        free_entitlement = bool(request and _free_india_reader_verdict(request, canonical_content_id))
        commercial_entitlement = bool(request and _commercial_india_reader_verdict(request, canonical_content_id))
        if request is not None and ENVIRONMENT == "production" and PUBLIC_READER_EXPOSURE_ENABLED and not (free_entitlement or commercial_entitlement):
            raise HTTPException(status_code=451, detail={"code": "RELEASE_RIGHTS_DENIED"})
        if free_entitlement or commercial_entitlement:
            scope["release_country"] = "IN"
    elif content_type == "audio":
        position = float(payload.media_position_seconds or 0)
        # Explicit full listening always requires the existing paid/native grant.
        # Public previews use separately clipped bytes, never this session path.
        book = await _reader_audio_package_book_for_slug(payload.content_id)
        if not book:
            raise HTTPException(status_code=404, detail={"code": "CONTENT_NOT_AUTHORIZED", "message": "Audiobook not found."})
        scope = {"media_position_seconds": position}
        native_scope = await _native_replacement_member_scope(book, user["id"], request,
            auth_session_id=user.get('session_id')) if request is not None else None
        if payload.content_id == sredni_profile.SLUG and book.get(sredni_profile.FIELD) and native_scope is None:
            raise HTTPException(status_code=403, detail={'code': 'SREDNI_REVIEW_SCOPE_DENIED'})
        if native_scope:
            if transfer:
                raise HTTPException(status_code=403, detail={"code": "NATIVE_REPLACEMENT_TRANSFER_DENIED"})
            scope.update(native_scope)
        # The rollout cookie is scoped to /reader/book/<slug>, not this
        # session-start endpoint. Bind the trusted exact candidate here;
        # protected media still independently enforces cohort selection.
        if native_scope is None and payload.content_id == audio_acceptance_budget.SLUG:
            descriptor = audio_acceptance_budget.DESCRIPTOR
            package = _validated_audiobook_package(book, payload.content_id,
                raw_package=_book_audiobook_release_packages(book).get(descriptor),
                expected_release_descriptor_sha256=descriptor)
            if package and _has_release_eligible_audiobook_package_evidence(book, payload.content_id, descriptor, package):
                scope.update(audio_acceptance_budget.package_scope(payload.content_id, package))
    else:
        raise HTTPException(status_code=403, detail={"code": "CONTENT_NOT_AUTHORIZED", "message": "Unsupported content type."})
    try:
        result = await reading_pass_service.start_session(
            user_id=user["id"],
            auth_session_id=user.get("session_id", ""),
            device_id=payload.device_id,
            device_label=payload.device_label or "Reader device",
            content_type=content_type,
            content_id=canonical_content_id if content_type == "text" else payload.content_id,
            scope=scope,
            transfer=transfer,
            free_entitlement=free_entitlement if content_type == "text" else False,
            prepare_text=content_type == "text",
        )
        await _invalidate_user_cache(user["id"])
        _set_reading_pass_media_cookies(response, result)
        return result
    except ReadingPassError as exc:
        raise _reading_pass_http_error(exc) from exc
    except DuplicateKeyError as exc:
        state = await reading_pass_service.wallet_state(user["id"])
        raise HTTPException(
            status_code=409,
            detail={"code": "SESSION_ACTIVE_ELSEWHERE", "message": "Reading Pass time is already active.", "active_session": state.get("active_session")},
        ) from exc


@api.post("/reading-pass/sessions/start")
async def reading_pass_session_start(payload: ReadingPassSessionStartIn, request: Request, response: Response, user=Depends(require_user)):
    return await _reading_pass_start(payload, user, response, transfer=False, request=request)


@api.post("/reading-pass/sessions/transfer")
async def reading_pass_session_transfer(payload: ReadingPassSessionStartIn, request: Request, response: Response, user=Depends(require_user)):
    return await _reading_pass_start(payload, user, response, transfer=True, request=request)


@api.post("/reading-pass/leases/renew")
async def reading_pass_lease_renew(payload: ReadingPassLeaseRenewIn, request: Request, response: Response, user=Depends(require_user)):
    _reading_pass_enabled_or_404()
    _session_id, lease_token = _reading_pass_lease_headers(request)
    if not lease_token:
        raise HTTPException(status_code=403, detail={"code": "LEASE_EXPIRED", "message": "Lease token is required."})
    # A current controlled-publication lookup is distinct from a committed
    # title revocation. The service checks the durable revocation record in
    # its transaction; this route supplies only whether the current source
    # truth is allowed, denied without a historical cutoff, or temporarily
    # unavailable. Never turn a lookup exception into confirmed revocation.
    text_authority = "allowed"
    session_hint = await db.reading_pass_sessions.find_one(
        {"id": payload.session_id, "user_id": user["id"]},
        {"_id": 0, "content_type": 1, "content_id": 1, "entitlement_kind": 1, "scope.release_country": 1},
    )
    if session_hint and session_hint.get("content_type") == "text":
        try:
            current_book = await _reader_book_access_doc(str(session_hint.get("content_id") or ""))
        except Exception as exc:
            logger.warning("Reading Pass text renewal authority unavailable: error_type=%s", type(exc).__name__)
            text_authority = "unavailable"
        else:
            text_authority = "allowed" if current_book else "denied"
        if ENVIRONMENT == "production" and PUBLIC_READER_EXPOSURE_ENABLED:
            slug = str(session_hint.get("content_id") or "")
            entitlement_kind = session_hint.get("entitlement_kind")
            access_mode = _title_text_access_mode(slug)
            policy_allowed = (
                entitlement_kind == FREE_INDIA_READER_ENTITLEMENT
                and _free_india_reader_verdict(request, slug)
            ) if access_mode == "PILOT_FULL_FREE" else (
                access_mode == "COMMERCIAL_ENTITLEMENT"
                and entitlement_kind == "metered"
                and _commercial_india_reader_verdict(request, slug)
            )
            scope = session_hint.get("scope") if isinstance(session_hint.get("scope"), dict) else {}
            text_authority = "allowed" if text_authority == "allowed" and policy_allowed and scope.get("release_country") == "IN" else "denied"
    try:
        result = await reading_pass_service.renew_lease(
            user_id=user["id"],
            auth_session_id=user.get("session_id", ""),
            session_id=payload.session_id,
            lease_token=lease_token,
            lease_version=payload.lease_version,
            sequence=payload.sequence,
            idempotency_key=payload.idempotency_key,
            active=payload.active,
            playback_state=payload.playback_state,
            text_authority=text_authority,
            text_phase=payload.text_phase,
        )
        await _invalidate_user_cache(user["id"])
        await _set_user_wallet_cache(user["id"], int(result.get("balance_seconds", 0)))
        # A paused audio lease remains valid and rotates its media credential.
        # Clearing it here prevents the native audio element from resuming.
        if result.get("status") in {"Running", "Connecting", "Paused"}:
            _set_reading_pass_media_cookies(response, result)
        elif result.get("content_type") == "audio":
            _clear_reading_pass_media_cookies(response)
        return result
    except ReadingPassError as exc:
        raise _reading_pass_http_error(exc) from exc


@api.post("/reading-pass/sessions/end")
async def reading_pass_session_end(payload: ReadingPassSessionEndIn, response: Response, user=Depends(require_user)):
    _reading_pass_enabled_or_404()
    result = await reading_pass_service.end_session(
        user_id=user["id"],
        auth_session_id=user.get("session_id", ""),
        session_id=payload.session_id,
        reason=payload.reason,
    )
    await _invalidate_user_cache(user["id"])
    if result.get("balance_seconds") is not None:
        await _set_user_wallet_cache(user["id"], int(result["balance_seconds"]))
    _clear_reading_pass_media_cookies(response)
    return result


@api.get("/reading-pass/positions/{content_type}/{content_id}")
async def reading_pass_get_position(content_type: str, content_id: str, user=Depends(require_user)):
    _reading_pass_enabled_or_404()
    row = await db.reading_pass_positions.find_one(
        {"user_id": user["id"], "content_type": content_type, "content_id": content_id}, {"_id": 0}
    )
    result = row or {"content_type": content_type, "content_id": content_id, "position": {}, "version": 0}
    if content_type != "text":
        return result
    position = result.get("position") if isinstance(result.get("position"), dict) else {}
    segmentation_version = str(position.get("segmentation_version") or "")
    manifest_version = str(position.get("manifest_version") or "")
    if not segmentation_version or not manifest_version:
        return {**result, "publication_version_compatibility": "legacy_unversioned"}
    retained = await db.reader_segment_manifests.find_one(
        {"book_slug": content_id, "segmentation_version": segmentation_version},
        {"_id": 0, "version": 1, "status": 1},
    )
    if not retained or retained.get("version") != manifest_version:
        return {**result, "publication_version_compatibility": "unavailable"}
    return {
        **result,
        "publication_version_compatibility": "active" if retained.get("status") == "active" else "retained_nonactive",
    }


@api.put("/reading-pass/positions")
async def reading_pass_save_position(payload: ReadingPassPositionIn, user=Depends(require_user)):
    _reading_pass_enabled_or_404()
    try:
        if payload.content_type == "text" and (
            payload.publication_segmentation_version or payload.publication_manifest_version
        ):
            if not payload.publication_segmentation_version or not payload.publication_manifest_version:
                raise ReadingPassError(
                    "PUBLICATION_VERSION_REQUIRED", 400,
                    "Both canonical publication version fields are required together.",
                )
            manifest = await _stored_reader_segment_manifest(
                payload.content_id, payload.publication_segmentation_version
            )
            if manifest.get("version") != payload.publication_manifest_version:
                raise ReadingPassError(
                    "PUBLICATION_VERSION_MISMATCH", 409,
                    "The position does not bind to a retained canonical publication version.",
                )
            page_index = int(payload.position.get("canonical_page_index", 0) or 0)
            expected_page = await db.reader_content_segments.find_one(
                {
                    "book_slug": payload.content_id,
                    "segmentation_version": payload.publication_segmentation_version,
                    "page_index": page_index,
                },
                {"_id": 0, "chapter_id": 1},
            )
            if not expected_page or (
                payload.position.get("chapter_id")
                and expected_page.get("chapter_id") != payload.position.get("chapter_id")
            ):
                raise ReadingPassError(
                    "PUBLICATION_POSITION_MISMATCH", 409,
                    "The position does not match the bound canonical publication page.",
                )
        return await reading_pass_service.save_position(
            user_id=user["id"],
            content_type=payload.content_type,
            content_id=payload.content_id,
            position=payload.position,
            version=payload.version,
            publication_segmentation_version=payload.publication_segmentation_version,
            publication_manifest_version=payload.publication_manifest_version,
        )
    except ReadingPassError as exc:
        raise _reading_pass_http_error(exc) from exc


@api.get("/reading-pass/devices")
async def reading_pass_devices(user=Depends(require_user)):
    _reading_pass_enabled_or_404()
    auth_sessions = await db.user_sessions.find(
        {"user_id": user["id"]},
        {
            "_id": 0,
            "id": 1,
            "status": 1,
            "created_at": 1,
            "last_seen_at": 1,
            "user_agent": 1,
            "revoked_at": 1,
        },
    ).sort("last_seen_at", -1).to_list(50)
    reading_devices = await db.reading_pass_devices.find(
        {"user_id": user["id"]}, {"_id": 0}
    ).sort("last_seen_at", -1).to_list(50)
    by_auth_session = {
        str(row.get("auth_session_id") or ""): row
        for row in reading_devices
        if row.get("auth_session_id")
    }
    rows = []
    for auth_session in auth_sessions:
        metered = by_auth_session.get(str(auth_session.get("id") or ""), {})
        rows.append(
            {
                "session_id": auth_session.get("id"),
                "device_id": metered.get("device_id", ""),
                "device_label": metered.get("device_label") or str(auth_session.get("user_agent") or "Browser")[:120],
                "status": auth_session.get("status", "unknown"),
                "created_at": auth_session.get("created_at"),
                "last_seen_at": auth_session.get("last_seen_at"),
                "revoked_at": auth_session.get("revoked_at") or metered.get("revoked_at"),
                "current": auth_session.get("id") == user.get("session_id"),
            }
        )
    return {"devices": rows}


@api.delete("/reading-pass/devices/{device_id}")
async def reading_pass_revoke_device(device_id: str, user=Depends(require_user)):
    _reading_pass_enabled_or_404()
    metered = await db.reading_pass_devices.find_one(
        {"user_id": user["id"], "$or": [{"device_id": device_id}, {"auth_session_id": device_id}]},
        {"_id": 0},
    )
    auth_session_id = str((metered or {}).get("auth_session_id") or device_id)
    auth_session = await db.user_sessions.find_one(
        {"id": auth_session_id, "user_id": user["id"]},
        {"_id": 0, "id": 1},
    )
    if not metered and not auth_session:
        raise HTTPException(
            status_code=404,
            detail={"code": "DEVICE_NOT_FOUND", "message": "This device session was not found."},
        )
    try:
        result = await reading_pass_service.revoke_auth_session(
            user_id=user["id"],
            auth_session_id=auth_session_id,
        )
    except ReadingPassError as exc:
        raise _reading_pass_http_error(exc) from exc
    await _invalidate_user_cache(user["id"], session_ids=[auth_session_id])
    if result.get("balance_seconds") is not None:
        await _set_user_wallet_cache(user["id"], int(result["balance_seconds"]))
    return {**result, "device_id": str((metered or {}).get("device_id") or device_id)}


def _reading_pass_preview_record_valid(preview: Optional[Mapping[str, Any]]) -> bool:
    if not preview:
        return False
    storage = preview.get("storage") if isinstance(preview.get("storage"), dict) else {}
    key = str(storage.get("key") or "")
    sha256 = str(preview.get("sha256") or "")
    try:
        return bool(
            0 < float(preview.get("duration_seconds", 0) or 0) <= PUBLIC_AUDIO_PREVIEW_SECONDS
            and int(preview.get("bytes", 0) or 0) > 0
            and _SHA256_RE.fullmatch(sha256)
            and _SHA256_RE.fullmatch(str(preview.get("source_sha256") or ""))
            and str(preview.get("version") or "") == f"sha256-{sha256}"
            and key.lower().endswith(".mp3")
            and "preview" in key.lower()
            and sha256 in key.lower()
            and str(storage.get("version_id") or "")
            and _audio_package_storage_url(storage)
        )
    except (TypeError, ValueError):
        return False


# Public preview delivery is deliberately separate from protected media admission.
try:
    from backend.audiobook_preview import preview_segments, clip_mp3, MAX_SOURCE_BYTES, PreviewClipCache, PreviewCapacityError
except ModuleNotFoundError:
    from audiobook_preview import preview_segments, clip_mp3, MAX_SOURCE_BYTES, PreviewClipCache, PreviewCapacityError
import threading as _preview_threading
_preview_worker = _preview_threading.BoundedSemaphore(1)
_preview_clips = PreviewClipCache()


async def _public_preview_package(slug):
    book = await _reader_audio_book_for_slug(slug)
    package, _, _ = _selected_audiobook_package(book, slug)
    if not package:
        raise HTTPException(status_code=404, detail="Public audiobook preview unavailable")
    return package


@api.get("/reader/book/{slug}/audiobook/preview/manifest")
async def public_audiobook_preview_manifest(slug: str, response: Response):
    package = await _public_preview_package(slug)
    segments = []
    position = 0
    for track, chunk, budget in preview_segments(package):
        segments.append({"segment_id": chunk["segment_id"], "chapter_id": track["chapter_id"],
            "duration_ms": budget, "cumulative_start_ms": position,
            "audio_url": f"/api/reader/book/{slug}/audiobook/preview/packages/{package['package_version']}/segments/{chunk['segment_id']}"})
        position += budget
    response.headers["Cache-Control"] = "private, no-store"
    return {"schema_version": "audiobook_preview.v1", "slug": slug,
        "package_version": package["package_version"], "duration_ms": position, "segments": segments}


def _clipped_public_preview(asset, budget):
    # The lock remains held inside the worker even if the HTTP caller cancels.
    # No unbounded thread queue, source URL redirect, original body or Redis blob.
    if not _preview_worker.acquire(blocking=False):
        raise HTTPException(status_code=503, detail="Preview preparation busy")
    try:
        storage = asset["storage"]
        url = _audio_package_storage_url(storage)
        selected = _b2_storage_for_url(url) if url else None
        if not selected or not storage.get("version_id") or asset.get("mime_type") != "audio/mpeg":
            raise ValueError("Immutable MP3 storage required")
        obj = _b2_client(selected).get_object(Bucket=storage["bucket"], Key=storage["key"],
            VersionId=storage["version_id"], Range=f"bytes=0-{MAX_SOURCE_BYTES - 1}")
        body = obj["Body"]
        try:
            source = body.read(MAX_SOURCE_BYTES + 1)
        finally:
            body.close()
        if str(obj.get("VersionId", "")) != storage["version_id"]:
            raise ValueError("Source version mismatch")
        return clip_mp3(source, budget, complete_source=len(source) == int(asset["size_bytes"]))
    finally:
        _preview_worker.release()


@api.api_route("/reader/book/{slug}/audiobook/preview/packages/{package_version}/segments/{segment_id}", methods=["GET", "HEAD"])
async def public_audiobook_preview_segment(slug: str, package_version: str, segment_id: str, request: Request):
    # Recheck publication, rights middleware and exact active package before every
    # cache hit. Private canaries and revoked/obsolete releases never enter here.
    package = await _public_preview_package(slug)
    if package["package_version"] != package_version:
        raise HTTPException(status_code=404, detail="Preview version unavailable")
    selected = next(((chunk, budget) for _, chunk, budget in preview_segments(package) if chunk["segment_id"] == segment_id), None)
    if selected is None:
        raise HTTPException(status_code=404, detail="Preview segment unavailable")
    chunk, budget = selected
    try:
        asset = chunk["assets"]["audio"]
        storage = asset["storage"]
        identity = (asset["sha256"], storage["bucket"], storage["key"], storage["version_id"], budget)
        data, _ = await _preview_clips.get(identity, lambda: _clipped_public_preview(asset, budget))
    except PreviewCapacityError:
        raise HTTPException(status_code=503, detail="Preview preparation busy") from None
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=503, detail="Preview audio unavailable") from None
    size = len(data)
    headers = {"Cache-Control": "private, no-store", "Accept-Ranges": "bytes", "X-Content-Type-Options": "nosniff"}
    start, end, status = 0, size - 1, 200
    byte_range = request.headers.get("range")
    if byte_range:
        match = re.fullmatch(r"bytes=(\d*)-(\d*)", byte_range)
        try:
            if not match or not any(match.groups()):
                raise ValueError()
            left, right = match.groups()
            if left:
                start, end = int(left), min(int(right) if right else size - 1, size - 1)
            else:
                suffix = int(right)
                if suffix <= 0:
                    raise ValueError()
                start = max(0, size - suffix)
            if start >= size or start > end:
                raise ValueError()
        except ValueError:
            return Response(status_code=416, headers={**headers, "Content-Range": f"bytes */{size}"})
        status = 206
        headers["Content-Range"] = f"bytes {start}-{end}/{size}"
    headers["Content-Length"] = str(end - start + 1)
    return Response(content=b"" if request.method == "HEAD" else data[start:end + 1], status_code=status,
        media_type="audio/mpeg", headers=headers)


@api.get("/reading-pass/audiobooks/{slug}/preview/manifest")
async def reading_pass_audiobook_preview_manifest(slug: str, response: Response):
    raise HTTPException(status_code=404, detail={"code": "AUDIO_PREVIEW_DISABLED", "message": "Audiobook previews are unavailable."})


@api.api_route("/reading-pass/audiobooks/{slug}/preview/audio", methods=["GET", "HEAD"])
async def reading_pass_audiobook_preview_audio(slug: str, request: Request):
    raise HTTPException(status_code=404, detail={"code": "AUDIO_PREVIEW_DISABLED", "message": "Audiobook previews are unavailable."})


@api.post("/reader/metrics")
async def reader_metrics(
    payload: ReaderMetricIn,
    request: Request,
    principal: Optional[dict] = Depends(optional_principal),
):
    if not READER_RUM_ENABLED:
        return {"ok": True, "recorded": False}
    event = _safe_metric_name(payload.event, fallback="reader_metric")
    timings = _safe_numeric_map(payload.timings, maximum=120_000)
    metrics = _safe_numeric_map(payload.metrics)
    tags = _safe_tag_map(payload.tags)
    await _aggregate_reader_metric(event, timings, metrics)

    should_persist = _should_persist_reader_metric(timings)
    if should_persist:
        await db.reader_experience_events.insert_one({
            "id": str(uuid.uuid4()),
            "event": event,
            "session_id": normalize_text(payload.session_id)[:120],
            "book_slug": normalize_text(payload.book_slug)[:160],
            "chapter_id": normalize_text(payload.chapter_id)[:160],
            "route": normalize_text(payload.route)[:240],
            "timings": timings,
            "metrics": metrics,
            "tags": tags,
            "role": (principal or {}).get("role", "guest") if principal else "guest",
            "user_id": (principal or {}).get("id", "") if principal and principal.get("role") == "user" else "",
            "client_country": request.headers.get("x-vercel-ip-country", request.headers.get("cf-ipcountry", ""))[:8],
            "created_at": now_iso(),
        })
    return {"ok": True, "recorded": should_persist}


# ---------- Reader: Sessions + Heartbeat ----------
HEARTBEAT_TICK_SECONDS = 30
LOW_BALANCE_THRESHOLD = 300


def _billable_reading_seconds(
    last_debit_at,
    now: datetime,
    *,
    visible: bool = True,
    idle: bool = False,
) -> int:
    """Compatibility wrapper using the current runtime billing thresholds."""

    return _domain_billable_reading_seconds(
        last_debit_at,
        now,
        visible=visible,
        idle=idle,
        heartbeat_tick_seconds=HEARTBEAT_TICK_SECONDS,
        heartbeat_early_grace_seconds=READING_HEARTBEAT_EARLY_GRACE_SECONDS,
        session_idle_grace_seconds=READING_SESSION_IDLE_GRACE_SECONDS,
    )


def _should_reset_reading_clock(last_debit_at, now: datetime, *, visible: bool = True, idle: bool = False) -> bool:
    return _domain_should_reset_reading_clock(
        last_debit_at,
        now,
        visible=visible,
        idle=idle,
        session_idle_grace_seconds=READING_SESSION_IDLE_GRACE_SECONDS,
    )


async def _apply_reading_debit(user_id: str, session_id: str, book_title: str, seconds: int) -> Tuple[int, int]:
    if seconds <= 0:
        return 0, await _cached_user_wallet_seconds(user_id)

    fresh = await db.users.find_one({"id": user_id}, {"_id": 0, "reading_seconds_balance": 1, "wallet_seconds": 1, "reader_acceptance_budget": 1}) or {}
    if "reader_acceptance_budget" in fresh:
        raise HTTPException(status_code=403, detail={"code": "ACCEPTANCE_REQUIRES_READING_PASS", "message": "Acceptance accounts require the capped lease service."})
    wallet = int(fresh.get("reading_seconds_balance", fresh.get("wallet_seconds", 0)) or 0)
    debit = min(seconds, max(0, wallet))
    remaining = max(0, wallet - debit)
    if debit <= 0:
        return 0, remaining

    res = await db.users.update_one(
        {"id": user_id, "reading_seconds_balance": wallet, "reader_acceptance_budget": {"$exists": False}},
        {"$set": {"reading_seconds_balance": remaining, "wallet_seconds": remaining}},
    )
    if res.modified_count != 1:
        fresh = await db.users.find_one({"id": user_id}, {"_id": 0, "reading_seconds_balance": 1, "wallet_seconds": 1}) or {}
        wallet = int(fresh.get("reading_seconds_balance", fresh.get("wallet_seconds", 0)) or 0)
        await _set_user_wallet_cache(user_id, wallet)
        return 0, wallet
    await _record_wallet_ledger(
        user_id=user_id,
        session_id=session_id,
        action="reading_debit",
        seconds_delta=-debit,
        reason=f"Reading {book_title[:40]}",
        actor="system",
        balance_after=remaining,
    )
    return debit, remaining


async def _settle_active_reading_session(
    user_id: str,
    session_id: str,
    book_title: str = "",
    *,
    visible: bool = True,
    idle: bool = False,
) -> Tuple[int, int, str]:
    now = datetime.now(timezone.utc)
    active = await db.users.find_one({"id": user_id}, {"_id": 0, "active_reading_session": 1})
    session = (active or {}).get("active_reading_session") or {}
    if session.get("session_id") != session_id:
        return 0, await _cached_user_wallet_seconds(user_id), "session_invalid"

    last_debit_at = session.get("last_debit_at") or session.get("last_pulse_at") or session.get("started_at")
    billable = _billable_reading_seconds(last_debit_at, now, visible=visible, idle=idle)
    reset_clock = _should_reset_reading_clock(last_debit_at, now, visible=visible, idle=idle)
    if billable <= 0:
        if reset_clock:
            await db.users.update_one(
                {"id": user_id, "active_reading_session.session_id": session_id},
                {"$set": {"active_reading_session.last_debit_at": now, "active_reading_session.last_pulse_at": now}},
            )
        else:
            await db.users.update_one(
                {"id": user_id, "active_reading_session.session_id": session_id},
                {"$set": {"active_reading_session.last_pulse_at": now}},
            )
        status = "paused" if reset_clock else "active"
        return 0, await _cached_user_wallet_seconds(user_id), status

    debit_filter = {"id": user_id, "active_reading_session.session_id": session_id}
    if session.get("last_debit_at") is not None:
        debit_filter["active_reading_session.last_debit_at"] = session.get("last_debit_at")
    res = await db.users.update_one(
        debit_filter,
        {"$set": {"active_reading_session.last_debit_at": now, "active_reading_session.last_pulse_at": now}},
    )
    if res.modified_count != 1:
        return 0, await _cached_user_wallet_seconds(user_id), "session_invalid"
    deducted, remaining = await _apply_reading_debit(user_id, session_id, book_title or "Earnalism", billable)
    return deducted, remaining, "active"


@api.post("/reader/session/start")
async def reader_session_start(payload: ReaderSessionStartIn, user=Depends(require_user)):
    if READING_PASS_V2_ENABLED:
        raise HTTPException(
            status_code=409,
            detail={"code": "READING_PASS_REQUIRED", "message": "Use canonical Reading Pass pages and leases."},
        )
    book_slug = payload.book_slug or payload.book_id
    if not book_slug:
        raise HTTPException(status_code=400, detail="Book id is required")
    book = await _reader_book_access_doc(book_slug)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    balance = await _cached_user_wallet_seconds(user["id"])
    is_preview = _is_free_preview_chapter(book, payload.chapter_id)
    if balance <= 0 and not is_preview:
        raise HTTPException(status_code=402, detail="Insufficient reading time. Top up to continue.")
    sid = str(uuid.uuid4())
    await db.reading_sessions.update_many(
        {"user_id": user["id"], "status": "active"},
        {"$set": {"status": "replaced", "ended_at": now_iso()}},
    )
    now = datetime.now(timezone.utc)
    await db.reading_sessions.insert_one({
        "id": sid,
        "user_id": user["id"],
        "book_slug": book_slug,
        "chapter_id": payload.chapter_id,
        "started_at": now,
        "last_heartbeat_at": now,
        "last_debit_at": now,
        "seconds_consumed": 0,
        "status": "active",
        "auth_session_id": user.get("session_id", ""),
    })
    return {
        "session_id": sid,
        "remaining_seconds": balance,
        "is_preview": is_preview,
        "tick_seconds": HEARTBEAT_TICK_SECONDS,
    }


@api.post("/reader/heartbeat")
async def reader_heartbeat(payload: ReaderHeartbeatIn, user=Depends(require_user)):
    if READING_PASS_V2_ENABLED:
        raise HTTPException(
            status_code=409,
            detail={"code": "READING_PASS_REQUIRED", "message": "Legacy reader heartbeats are disabled while Reading Pass is active."},
        )
    session = await db.reading_sessions.find_one({"id": payload.session_id, "user_id": user["id"]}, {"_id": 0})
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    if session.get("status") != "active":
        return {"deducted_seconds": 0, "remaining_seconds": 0, "status": session.get("status", "ended"), "is_preview": False}
    if session.get("auth_session_id") and session.get("auth_session_id") != user.get("session_id"):
        await db.reading_sessions.update_one(
            {"id": payload.session_id},
            {"$set": {"status": "replaced", "ended_at": now_iso(), "ended_reason": "auth_session_mismatch"}},
        )
        return {"deducted_seconds": 0, "remaining_seconds": 0, "status": "session_invalid", "is_preview": False}

    book = await _reader_book_access_doc(session["book_slug"])
    if not book:
        await db.reading_sessions.update_one({"id": payload.session_id}, {"$set": {"status": "ended"}})
        raise HTTPException(status_code=404, detail="Book not found")

    chapter_id = payload.chapter_id or session.get("chapter_id")
    is_preview = _is_free_preview_chapter(book, chapter_id)

    balance = await _cached_user_wallet_seconds(user["id"])

    deducted = 0
    status = "active"

    if is_preview:
        status = "preview"
    elif balance <= 0:
        status = "depleted"
    else:
        now = datetime.now(timezone.utc)
        last_debit_at = session.get("last_debit_at") or session.get("last_heartbeat_at")
        billable = _billable_reading_seconds(
            last_debit_at,
            now,
            visible=payload.visible,
            idle=payload.idle,
        )
        reset_clock = _should_reset_reading_clock(
            last_debit_at,
            now,
            visible=payload.visible,
            idle=payload.idle,
        )
        if billable > 0:
            heartbeat_filter = {"id": payload.session_id}
            if session.get("last_debit_at") is not None:
                heartbeat_filter["last_debit_at"] = session.get("last_debit_at")
            res = await db.reading_sessions.update_one(
                heartbeat_filter,
                {"$set": {"last_debit_at": now}},
            )
            if res.modified_count == 1:
                deducted, balance = await _apply_reading_debit(user["id"], payload.session_id, book.get("title", "Earnalism"), billable)
                status = "depleted" if balance <= 0 else "active"
        elif reset_clock:
            await db.reading_sessions.update_one(
                {"id": payload.session_id},
                {"$set": {"last_debit_at": now}},
            )
            status = "paused"

    await db.reading_sessions.update_one(
        {"id": payload.session_id},
        {
            "$set": {"last_heartbeat_at": datetime.now(timezone.utc), "chapter_id": chapter_id},
            "$inc": {"seconds_consumed": deducted},
        },
    )

    return {
        "deducted_seconds": deducted,
        "remaining_seconds": balance,
        "status": status,
        "is_preview": is_preview,
    }


@api.post("/reader/session/end")
async def reader_session_end(payload: ReaderSessionEndIn, user=Depends(require_user)):
    if READING_PASS_V2_ENABLED:
        res = await db.reading_sessions.update_one(
            {"id": payload.session_id, "user_id": user["id"], "status": "active"},
            {"$set": {"status": "ended", "ended_at": now_iso(), "ended_reason": "migrated_to_reading_pass"}},
        )
        return {"ended": res.modified_count, "status": "migrated_to_reading_pass"}
    res = await db.reading_sessions.update_one(
        {"id": payload.session_id, "user_id": user["id"], "status": "active"},
        {"$set": {"status": "ended", "ended_at": now_iso()}},
    )
    return {"ended": res.modified_count}


# Aliases for /reading/session/ endpoints (frontend compatibility)
@api.post("/reading/session/start")
async def reading_session_start_v2(payload: ReaderSessionStartIn, request: Request, user=Depends(require_user)):
    if READING_PASS_V2_ENABLED:
        raise HTTPException(
            status_code=409,
            detail={"code": "READING_PASS_REQUIRED", "message": "Use the Reading Pass lease API for protected consumption."},
        )
    session_id = payload.session_id or str(uuid.uuid4())
    book_id = payload.book_id or payload.book_slug
    if not book_id:
        raise HTTPException(status_code=400, detail="Book id is required")
    fresh = await db.users.find_one({"id": user["id"]}, {"_id": 0, "active_reading_session": 1}) or {}
    existing = (fresh.get("active_reading_session") or {})
    if existing.get("session_id") and existing.get("session_id") != session_id:
        old_book = await _reader_book_access_doc(existing.get("book_id", "")) or {}
        await _settle_active_reading_session(user["id"], existing["session_id"], old_book.get("title", "Earnalism"))
    now = datetime.utcnow()
    await db.users.update_one(
        {"id": user["id"]},
        {
            "$set": {
                "active_reading_session": {
                    "session_id": session_id,
                    "book_id": book_id,
                    "chapter_id": payload.chapter_id,
                    "started_at": now,
                    "last_pulse_at": now,
                    "last_debit_at": now,
                    "device": request.headers.get("user-agent", "unknown")[:100],
                    "auth_session_id": user.get("session_id", ""),
                }
            }
        },
    )
    await _invalidate_user_cache(user["id"])
    return {"success": True, "session_id": session_id}


@api.post("/reading/session/end")
async def reading_session_end_v2(payload: ReaderSessionEndIn, principal: Optional[dict] = Depends(optional_principal)):
    if not principal or principal.get("role") != "user":
        return {"success": False, "status": "session_invalid"}
    user = principal
    if READING_PASS_V2_ENABLED:
        await db.users.update_one(
            {"id": user["id"], "active_reading_session.session_id": payload.session_id},
            {"$unset": {"active_reading_session": ""}},
        )
        await _invalidate_user_cache(user["id"])
        return {"success": True, "status": "migrated_to_reading_pass"}
    fresh = await db.users.find_one({"id": user["id"]}, {"_id": 0, "active_reading_session": 1}) or {}
    active = fresh.get("active_reading_session") or {}
    if active.get("session_id") != payload.session_id:
        return {"success": False, "status": "session_invalid"}
    if active.get("auth_session_id") and active.get("auth_session_id") != user.get("session_id"):
        return {"success": False, "status": "session_invalid"}
    book = await _reader_book_access_doc(active.get("book_id", "")) or {}
    await _settle_active_reading_session(user["id"], payload.session_id, book.get("title", "Earnalism"))
    await db.users.update_one({"id": user["id"]}, {"$unset": {"active_reading_session": ""}})
    await _invalidate_user_cache(user["id"])
    return {"success": True}


@api.post("/reading/pulse")
async def reading_pulse(payload: ReadingPulseIn, principal: Optional[dict] = Depends(optional_principal)):
    if not principal or principal.get("role") != "user" or principal.get("status") == "blocked":
        return {"success": False, "status": "session_invalid"}
    user = principal
    if READING_PASS_V2_ENABLED:
        raise HTTPException(
            status_code=409,
            detail={"code": "READING_PASS_REQUIRED", "message": "Legacy reading pulses are disabled while Reading Pass is active."},
        )
    fresh = await db.users.find_one({"id": user["id"]}, {"_id": 0, "active_reading_session": 1}) or {}
    active = fresh.get("active_reading_session") or {}
    if active.get("session_id") != payload.session_id:
        return {"success": False, "status": "session_invalid"}
    if active.get("auth_session_id") and active.get("auth_session_id") != user.get("session_id"):
        return {"success": False, "status": "session_invalid"}

    wallet = await _cached_user_wallet_seconds(user["id"])
    if wallet <= 0:
        return {"success": False, "status": "wallet_empty", "wallet_seconds": 0}

    book = await _reader_book_access_doc(active.get("book_id", "")) or {}
    deducted, remaining, settle_status = await _settle_active_reading_session(
        user["id"],
        payload.session_id,
        book.get("title", "Earnalism"),
        visible=payload.visible,
        idle=payload.idle,
    )
    if settle_status in {"paused", "session_invalid"}:
        status = settle_status
    else:
        status = "wallet_empty" if remaining <= 0 else ("low_balance" if remaining <= LOW_BALANCE_THRESHOLD else "ok")
    if deducted <= 0:
        await db.users.update_one(
            {"id": user["id"]},
            {"$set": {"active_reading_session.last_pulse_at": datetime.now(timezone.utc)}},
        )
    return {"success": status != "wallet_empty", "status": status, "wallet_seconds": remaining, "deducted_seconds": deducted}


@api.get("/reading/packs")
async def reading_packs():
    cache_key = _public_cache_key("reading_packs")
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        return cached
    result = [
        {"id": p["id"], "minutes": p["minutes"], "price": p["price_inr"], "label": p["label"]}
        for p in PACKS
    ]
    await _public_cache_set(cache_key, result)
    return result


# ---------- Reader: Gated chapter content ----------
# Returns chapter BODY only when the caller is authorised. Guests, blocked
# users and users with no reading time get a locked metadata-only response.
# Admin tokens always pass (used for the admin reader preview).
@api.get("/reader/chapter/{slug}/{chapter_id}")
async def reader_get_chapter(
    slug: str,
    chapter_id: str,
    request: Request,
    response: Response,
    v: Optional[str] = None,
    principal: Optional[dict] = Depends(optional_principal),
):
    is_admin_preview = bool(principal and principal.get("role") == "admin")
    book_meta = await _reader_book_access_doc(slug, admin_preview=is_admin_preview)
    if not book_meta:
        raise HTTPException(status_code=404, detail="Book not found")
    chapters = sorted((book_meta.get("chapters") or []), key=lambda c: c.get("order", 0))
    target_meta = next((c for c in chapters if c.get("id") == chapter_id), None)
    if not target_meta:
        raise HTTPException(status_code=404, detail="Chapter not found")
    if READING_PASS_V2_ENABLED and not is_admin_preview:
        raise HTTPException(
            status_code=409,
            detail={
                "code": "CANONICAL_PAGE_REQUIRED",
                "message": "Use the canonical Reading Pass page endpoint for this edition.",
                "manifest_url": f"/api/reading-pass/books/{slug}/manifest",
            },
        )

    if not READING_PASS_V2_ENABLED and not is_admin_preview:
        # Feature-off is an unavailable safe state, not permission to revive
        # legacy full-chapter delivery using only a wallet balance.
        return {"locked": True, "reason": "AUTH_REQUIRED" if not principal else "PASS_REQUIRED",
                "message": "Canonical Reading Pass access is required.",
                "chapter": {"id": target_meta["id"], "title": target_meta.get("title", ""), "order": target_meta.get("order", 0)}}

    meta = {
        "id": target_meta["id"],
        "title": target_meta.get("title", ""),
        "order": target_meta.get("order", 0),
        "is_preview": target_meta.get("is_preview", False),
        "content_version": target_meta.get("content_version") or v or "",
    }
    is_preview = _is_free_preview_chapter(book_meta, chapter_id)
    content_version = meta["content_version"] or _stable_digest({
        "slug": slug,
        "chapter_id": chapter_id,
        "book_generation": await _reader_content_cache_generation_value(),
    }, length=20)
    response.headers["ETag"] = f'W/"reader-chapter-{content_version}"'
    response.headers["X-Reader-Chapter-Version"] = content_version

    def not_modified_response(cache_control: str) -> Optional[Response]:
        etag = response.headers["ETag"]
        if not _client_etag_matches(request, etag):
            return None
        return Response(
            status_code=304,
            headers={
                "ETag": etag,
                "X-Reader-Chapter-Version": content_version,
                "Cache-Control": cache_control,
            },
        )

    async def unlocked_chapter_response(preview: bool):
        content = await _reader_chapter_content(slug, chapter_id, admin_preview=is_admin_preview)
        return {
            "locked": False,
            "is_preview": preview,
            "chapter": {**meta, "content_version": content_version, "is_preview": preview, "content": content},
        }

    # Free preview is open to everyone — no auth, no deduction.
    if is_preview and not is_admin_preview:
        response.headers["Cache-Control"] = "public, max-age=60, stale-while-revalidate=300"
        not_modified = not_modified_response(response.headers["Cache-Control"])
        if not_modified:
            return not_modified
        cache_key = _public_cache_key(
            "reader_preview_chapter",
            slug=slug,
            chapter_id=chapter_id,
            content_version=content_version,
        )
        cached = await _public_cache_get(cache_key)
        if cached is not None:
            return cached
        result = await unlocked_chapter_response(True)
        await _public_cache_set(cache_key, result)
        return result

    # Admin always has full access (admin reader preview).
    if is_admin_preview:
        response.headers["Cache-Control"] = "private, max-age=20"
        not_modified = not_modified_response(response.headers["Cache-Control"])
        if not_modified:
            return not_modified
        return await unlocked_chapter_response(False)

    # Reader user
    if principal and principal.get("role") == "user":
        if principal.get("status") == "blocked":
            return {
                "locked": True,
                "reason": "BLOCKED",
                "message": "Account is blocked. Please contact support.",
                "chapter": meta,
            }
        if await _cached_user_wallet_seconds(principal["id"]) > 0:
            response.headers["Cache-Control"] = "private, max-age=45, stale-while-revalidate=180"
            not_modified = not_modified_response(response.headers["Cache-Control"])
            if not_modified:
                return not_modified
            return await unlocked_chapter_response(False)
        return {
            "locked": True,
            "reason": "INSUFFICIENT_READING_TIME",
            "message": "Your reading time has ended. Top up to continue reading.",
            "chapter": meta,
        }

    # Guest
    return {
        "locked": True,
        "reason": "AUTH_REQUIRED",
        "message": "Sign in and add reading time to continue.",
        "chapter": meta,
    }


# ---------- Admin: Reader Users + Wallet ----------
@api.get("/admin/users")
async def admin_list_users(_=Depends(require_admin)):
    rows = await db.users.find(
        {"role": "user"},
        {"_id": 0, "password_hash": 0},
    ).sort("created_at", -1).to_list(2000)
    return [_user_public(r) for r in rows]


@api.post("/admin/users/{uid}/wallet/adjust")
async def admin_wallet_adjust(uid: str, payload: WalletAdjustIn, admin=Depends(require_admin)):
    user = await db.users.find_one({"id": uid, "role": "user"}, {"_id": 0})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    seconds_delta = int(payload.minutes) * 60
    current = int(user.get("reading_seconds_balance", 0))
    new_balance = max(0, current + seconds_delta)
    actual_delta = new_balance - current
    await db.users.update_one(
        {"id": uid},
        {"$set": {"reading_seconds_balance": new_balance, "wallet_seconds": new_balance}},
    )
    await _record_wallet_ledger(
        user_id=uid,
        action="admin_adjustment",
        seconds_delta=actual_delta,
        reason=payload.reason.strip() or ("Admin top-up" if actual_delta >= 0 else "Admin deduction"),
        actor=f"admin:{admin.get('email','')}",
        balance_after=new_balance,
    )
    return {
        "ok": True,
        "user_id": uid,
        "applied_seconds": actual_delta,
        "reading_seconds_balance": new_balance,
    }


@api.get("/admin/users/{uid}/transactions", response_model=List[WalletTransactionOut])
async def admin_user_transactions(uid: str, _=Depends(require_admin)):
    rows = await db.wallet_transactions.find(
        {"user_id": uid}, {"_id": 0}
    ).sort("created_at", -1).to_list(500)
    return rows


@api.get("/admin/users/{uid}/wallet/refund-review")
async def admin_wallet_refund_review(uid: str, lookback_days: int = 30, _=Depends(require_admin)):
    user = await db.users.find_one({"id": uid, "role": "user"}, {"_id": 0, "password_hash": 0})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    days = max(1, min(365, int(lookback_days or 30)))
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    txs = await db.wallet_transactions.find({"user_id": uid}, {"_id": 0}).sort("created_at", -1).to_list(2000)
    txs = [
        tx for tx in txs
        if (_as_utc_dt(tx.get("created_at")) or datetime.max.replace(tzinfo=timezone.utc)) >= cutoff
    ]
    refund_rows = await db.wallet_refunds.find({"user_id": uid}, {"_id": 0}).sort("created_at", -1).to_list(500)
    refunded_ids = {row.get("candidate_id") for row in refund_rows if row.get("candidate_id")}
    candidates = _wallet_refund_candidates(txs, refunded_ids)
    stored_balance = int(user.get("reading_seconds_balance", user.get("wallet_seconds", 0)) or 0)
    ledger_balance = await _ledger_balance(uid)
    return {
        "user": _user_public(user),
        "lookback_days": days,
        "stored_balance_seconds": stored_balance,
        "ledger_balance_seconds": ledger_balance,
        "wallet_divergence_seconds": stored_balance - ledger_balance,
        "candidate_count": len(candidates),
        "refundable_seconds": sum(int(c.get("refundable_seconds", 0) or 0) for c in candidates),
        "candidates": candidates,
        "previous_refunds": refund_rows[:25],
    }


@api.post("/admin/users/{uid}/wallet/refund-approve")
async def admin_wallet_refund_approve(uid: str, payload: WalletRefundApproveIn, admin=Depends(require_admin)):
    user = await db.users.find_one({"id": uid, "role": "user"}, {"_id": 0, "password_hash": 0})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    requested = {candidate_id.strip() for candidate_id in payload.candidate_ids if candidate_id.strip()}
    if not requested:
        raise HTTPException(status_code=400, detail="Select at least one refund candidate before approval")

    async def operation(mongo_session):
        recipient = await db.users.find_one({"id": uid, "role": "user"}, {"_id": 0, "id": 1}, session=mongo_session)
        if not recipient:
            raise HTTPException(status_code=404, detail="User not found")
        txs = await db.wallet_transactions.find({"user_id": uid}, {"_id": 0}, session=mongo_session).sort("created_at", -1).to_list(2000)
        refunded_rows = await db.wallet_refunds.find({"user_id": uid}, {"_id": 0, "candidate_id": 1}, session=mongo_session).to_list(1000)
        refunded_ids = {row.get("candidate_id") for row in refunded_rows if row.get("candidate_id")}
        open_candidates = _wallet_refund_candidates(txs, refunded_ids)
        candidates_by_id = {c["candidate_id"]: c for c in open_candidates}
        missing = sorted(requested - set(candidates_by_id))
        if missing:
            raise HTTPException(status_code=409, detail={
                "message": "Some selected candidates were already refunded or are no longer eligible.",
                "candidate_ids": missing,
            })

        batch_id = str(uuid.uuid4())
        now = now_iso()
        approved: List[dict] = []
        for candidate_id in sorted(requested):
            candidate = candidates_by_id[candidate_id]
            refund_doc = {
                "id": str(uuid.uuid4()),
                "batch_id": batch_id,
                "candidate_id": candidate_id,
                "user_id": uid,
                "status": "approved",
                "source_transaction_id": candidate.get("source_transaction_id", ""),
                "session_id": candidate.get("session_id", ""),
                "issue": candidate.get("issue", ""),
                "charged_seconds": int(candidate.get("charged_seconds", 0) or 0),
                "refunded_seconds": int(candidate.get("refundable_seconds", 0) or 0),
                "evidence": candidate.get("evidence", ""),
                "admin_note": payload.note.strip()[:500],
                "approved_by": f"admin:{admin.get('email','')}",
                "created_at": now,
                "credited": False,
            }
            result = await db.wallet_refunds.update_one(
                {"candidate_id": candidate_id},
                {"$setOnInsert": refund_doc},
                upsert=True,
                session=mongo_session,
            )
            if result.upserted_id is not None:
                approved.append(refund_doc)

        applied_seconds = sum(int(row.get("refunded_seconds", 0) or 0) for row in approved)
        if applied_seconds <= 0:
            fresh = await db.users.find_one({"id": uid}, {"_id": 0, "reading_seconds_balance": 1, "wallet_seconds": 1}, session=mongo_session) or {}
            return {
                "ok": True,
                "applied_seconds": 0,
                "applied_candidates": [],
                "reading_seconds_balance": int(fresh.get("reading_seconds_balance", fresh.get("wallet_seconds", 0)) or 0),
                "message": "Selected candidates were already approved.",
            }

        balance_update = await db.users.update_one(
            {"id": uid, "role": "user"},
            {"$inc": {"reading_seconds_balance": applied_seconds, "wallet_seconds": applied_seconds}},
            session=mongo_session,
        )
        if balance_update.modified_count != 1:
            raise HTTPException(status_code=409, detail="Refund recipient balance was not updated")
        fresh = await db.users.find_one({"id": uid}, {"_id": 0, "reading_seconds_balance": 1, "wallet_seconds": 1}, session=mongo_session) or {}
        balance_after = int(fresh.get("reading_seconds_balance", fresh.get("wallet_seconds", 0)) or 0)
        tx = await _record_wallet_ledger(
            user_id=uid,
            action="refund_credit",
            seconds_delta=applied_seconds,
            reason=f"Admin-approved billing refund ({len(approved)} finding{'s' if len(approved) != 1 else ''})",
            actor=f"admin:{admin.get('email','')}",
            balance_after=balance_after,
            mongo_session=mongo_session,
            extra={
                "refund_batch_id": batch_id,
                "candidate_ids": ",".join(row["candidate_id"] for row in approved),
                "admin_note": payload.note.strip()[:240],
            },
        )
        await db.wallet_refunds.update_many(
            {"batch_id": batch_id, "candidate_id": {"$in": [row["candidate_id"] for row in approved]}},
            {"$set": {"credited": True, "credited_transaction_id": tx["id"], "balance_after": balance_after}},
            session=mongo_session,
        )
        return {
            "ok": True,
            "batch_id": batch_id,
            "applied_seconds": applied_seconds,
            "applied_candidates": approved,
            "transaction_id": tx["id"],
            "reading_seconds_balance": balance_after,
        }

    if db is not reading_pass_service.db:
        raise HTTPException(status_code=503, detail="Transactional wallet service unavailable")
    result = await reading_pass_service._transaction(operation)
    await _invalidate_user_cache(uid)
    return result


@api.patch("/admin/users/{uid}/status")
async def admin_user_status(uid: str, payload: UserStatusIn, _=Depends(require_admin)):
    if payload.status not in {"active", "blocked"}:
        raise HTTPException(status_code=400, detail="Invalid status")
    res = await db.users.update_one({"id": uid, "role": "user"}, {"$set": {"status": payload.status}})
    if res.matched_count == 0:
        raise HTTPException(status_code=404, detail="User not found")
    await _invalidate_user_cache(uid)
    return {"ok": True, "id": uid, "status": payload.status}


@api.post("/admin/users/{uid}/credentials/rotate")
async def admin_rotate_user_credentials(
    uid: str,
    payload: AdminUserCredentialRotationIn,
    admin=Depends(require_admin),
):
    """Rotate one reader credential with atomic DB changes and resumable cleanup.

    This is intentionally an authenticated operator workflow, not a public
    password-reset endpoint. Its compare-and-set version guard prevents a
    dry-run result from overwriting a credential rotated by another operator.
    A dry run returns the private credential version and an operation id. The
    caller must reuse both for execution and retries.
    """
    expected_email = str(payload.expected_email).lower().strip()
    identity_filter = {"id": uid, "email": expected_email, "role": "user"}
    operation_id = (payload.operation_id or "").strip()
    if payload.dry_run and not operation_id:
        operation_id = str(uuid.uuid4())
    if not payload.dry_run and not operation_id:
        raise HTTPException(status_code=400, detail="Use the operation id returned by the dry run")
    match_count = await db.users.count_documents(identity_filter)
    if match_count != 1:
        raise HTTPException(status_code=409, detail="Expected one matching ordinary-user account")

    user = await db.users.find_one(identity_filter, {"_id": 0})
    if not user:  # defensive: preserve the same fail-closed identity contract
        raise HTTPException(status_code=409, detail="Expected ordinary-user account is unavailable")
    credential_version = int(user.get("credential_version", 0) or 0)
    existing_operation = await db.credential_rotation_operations.find_one({"operation_id": operation_id}, {"_id": 0})
    if not payload.dry_run and payload.expected_credential_version is None:
        raise HTTPException(status_code=400, detail="Use the credential version returned by the dry run")
    if not payload.dry_run and not existing_operation and payload.expected_credential_version != credential_version:
        raise HTTPException(status_code=409, detail="Credential version changed; run a new dry run")

    active_auth_sessions = await db.user_sessions.find(
        {"user_id": uid, "status": "active"}, {"_id": 0, "id": 1}
    ).to_list(1000)
    active_auth_session_ids = [str(row.get("id") or "") for row in active_auth_sessions if row.get("id")]
    summary = {
        "ok": True,
        "user_id": uid,
        "email": expected_email,
        "credential_version": credential_version,
        "active_auth_session_count": len(active_auth_session_ids),
        "metered_sessions_untouched": True,
        "balance_ledger_positions_roles_and_publication_access_untouched": True,
        "operation_id": operation_id,
    }
    if payload.dry_run:
        return {**summary, "dry_run": True, "cleanup_state": "not_started"}

    async def resume_existing_operation(operation: dict) -> dict:
        if (
            operation.get("user_id") != uid
            or operation.get("email") != expected_email
            or int(operation.get("expected_credential_version", -1)) != int(payload.expected_credential_version)
        ):
            raise HTTPException(status_code=409, detail="Credential rotation operation does not match this account")
        state = operation.get("state")
        if state == "complete":
            return {
                **summary,
                "dry_run": False,
                "credential_version": int(operation.get("credential_version", credential_version + 1)),
                "revoked_auth_session_count": len(operation.get("auth_session_ids") or []),
                "cleanup_state": "complete",
                "already_complete": True,
            }
        if state != "cache_invalidation_pending":
            raise HTTPException(status_code=503, detail={
                "code": "CREDENTIAL_ROTATION_STATE_UNAVAILABLE",
                "operation_id": operation_id,
            })
        current_user = await db.users.find_one(identity_filter, {"_id": 0})
        if not current_user or int(current_user.get("credential_version", -1) or -1) != int(operation.get("credential_version", -2)):
            raise HTTPException(status_code=409, detail="Credential changed after the incomplete rotation")
        try:
            await _invalidate_user_cache_strict(uid, session_ids=list(operation.get("auth_session_ids") or []))
            completion = await db.credential_rotation_operations.update_one(
                {"operation_id": operation_id, "state": "cache_invalidation_pending"},
                {"$set": {"state": "complete", "cache_invalidated_at": now_iso()}},
            )
            if completion.matched_count != 1:
                current = await db.credential_rotation_operations.find_one({"operation_id": operation_id}, {"_id": 0})
                if not current or current.get("state") != "complete":
                    raise RuntimeError("Credential rotation completion state was not recorded")
        except HTTPException:
            raise
        except Exception as exc:
            logger.warning("Credential rotation cache cleanup is pending for operation=%s", operation_id, exc_info=True)
            raise HTTPException(status_code=503, detail={
                "code": "CREDENTIAL_ROTATION_CLEANUP_PENDING",
                "operation_id": operation_id,
                "message": "Database rotation committed; retry this same operation id to complete cache cleanup.",
            }) from exc
        return {
            **summary,
            "dry_run": False,
            "credential_version": int(operation.get("credential_version", credential_version + 1)),
            "revoked_auth_session_count": len(operation.get("auth_session_ids") or []),
            "cleanup_state": "complete",
            "resumed": True,
        }

    if existing_operation:
        return await resume_existing_operation(existing_operation)

    if payload.new_password is None:
        raise HTTPException(status_code=400, detail="A replacement password is required for execution")
    replacement_password = payload.new_password.get_secret_value()
    if len(replacement_password) < 8:
        raise HTTPException(status_code=400, detail="Replacement password must be at least 8 characters")

    version_filter = ({"credential_version": credential_version} if credential_version > 0
                      else {"$or": [{"credential_version": 0}, {"credential_version": {"$exists": False}}]})
    now = now_iso()

    async def apply_database_rotation(mongo_session):
        # Recheck all mutable facts inside the transaction, including the
        # operation id, so a concurrent operator cannot overwrite credentials.
        transactional_user = await db.users.find_one(identity_filter, {"_id": 0}, session=mongo_session)
        if not transactional_user or int(transactional_user.get("credential_version", 0) or 0) != credential_version:
            raise HTTPException(status_code=409, detail="Credential version changed; no rotation was applied")
        duplicate = await db.credential_rotation_operations.find_one({"operation_id": operation_id}, {"_id": 0}, session=mongo_session)
        if duplicate:
            raise DuplicateKeyError("Credential rotation operation already exists")
        transactional_sessions = await db.user_sessions.find(
            {"user_id": uid, "status": "active"}, {"_id": 0, "id": 1}, session=mongo_session
        ).to_list(1000)
        transactional_session_ids = [str(row.get("id") or "") for row in transactional_sessions if row.get("id")]
        result = await db.users.update_one(
            {"$and": [identity_filter, version_filter]},
            {"$set": {
                "password_hash": hash_password(replacement_password),
                "auth_provider": "email",
                "credential_version": credential_version + 1,
                "credential_rotated_at": now,
                "credential_rotated_by": f"admin:{admin.get('email', '')}",
            }, "$unset": {"active_user_session_id": ""}},
            session=mongo_session,
        )
        if result.matched_count != 1:
            raise HTTPException(status_code=409, detail="Credential version changed; no rotation was applied")
        await db.user_sessions.update_many(
            {"user_id": uid, "status": "active"},
            {"$set": {"status": "revoked", "revoked_at": now, "revoked_reason": "credential_rotation"}},
            session=mongo_session,
        )
        await db.reader_security_events.insert_one({
            "event_type": "admin_credential_rotation",
            "user_id": uid,
            "actor": f"admin:{admin.get('email', '')}",
            "created_at": now,
            "credential_version": credential_version + 1,
            "revoked_auth_session_count": len(transactional_session_ids),
            "operation_id": operation_id,
        }, session=mongo_session)
        operation = {
            "operation_id": operation_id,
            "user_id": uid,
            "email": expected_email,
            "expected_credential_version": credential_version,
            "credential_version": credential_version + 1,
            "auth_session_ids": transactional_session_ids,
            "state": "cache_invalidation_pending",
            "created_at": now,
        }
        await db.credential_rotation_operations.insert_one(operation, session=mongo_session)
        return operation

    try:
        mongo_session = await client.start_session()
        async with mongo_session:
            async with mongo_session.start_transaction():
                operation = await apply_database_rotation(mongo_session)
    except DuplicateKeyError:
        existing_operation = await db.credential_rotation_operations.find_one({"operation_id": operation_id}, {"_id": 0})
        if not existing_operation:
            raise HTTPException(status_code=409, detail="Credential rotation operation conflicts with another request")
        return await resume_existing_operation(existing_operation)
    except HTTPException:
        raise
    except Exception as exc:
        logger.warning("Credential rotation database transaction did not complete for operation=%s", operation_id, exc_info=True)
        raise HTTPException(status_code=503, detail={
            "code": "CREDENTIAL_ROTATION_TRANSACTION_UNAVAILABLE",
            "operation_id": operation_id,
        }) from exc
    return await resume_existing_operation(operation)


# =====================================================================
# Razorpay test-mode wallet top-up
# =====================================================================

# ---------- Public: Pack catalogue ----------
@api.get("/payments/packs", response_model=List[PackOut])
async def payments_list_packs():
    if not _public_paid_commerce_available():
        return []
    cache_key = _public_cache_key("payment_packs")
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        return cached
    result = [PackOut(**p).model_dump() for p in PACKS]
    await _public_cache_set(cache_key, result)
    return result


@api.get("/payments/config")
async def payments_config():
    """Lightweight config shim used by frontend to know if Razorpay is wired."""
    if not _public_paid_commerce_available():
        return {"available": False, "configured": False, "mode": "disabled", "key_id": ""}
    cache_key = _public_cache_key("payment_config")
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        return cached
    result = {
        "configured": razorpay_keys_configured(),
        "mode": RAZORPAY_MODE,
        "key_id": RAZORPAY_KEY_ID if razorpay_keys_configured() else "",
    }
    await _public_cache_set(cache_key, result)
    return result


@api.get("/payments/offers")
async def payments_public_offers():
    """One public, cacheable Commerce bootstrap payload.

    Existing packs and config routes remain the compatibility contract; this
    additive route removes the initial Commerce waterfall without exposing any
    additional payment or account state.
    """
    if not _public_paid_commerce_available():
        return {"packs": [], "config": {"available": False, "configured": False, "mode": "disabled", "key_id": ""}}
    cache_key = _public_cache_key("payment_offers")
    cached = await _public_cache_get(cache_key)
    if cached is not None:
        return cached
    result = {
        "packs": [PackOut(**pack).model_dump() for pack in PACKS],
        "config": {
            "configured": razorpay_keys_configured(),
            "mode": RAZORPAY_MODE,
            "key_id": RAZORPAY_KEY_ID if razorpay_keys_configured() else "",
        },
    }
    await _public_cache_set(cache_key, result)
    return result


# ---------- Wallet credit helper (idempotent) ----------
async def _credit_wallet_for_intent(intent: dict, payment_id: Optional[str], source: str) -> dict:
    """Atomically transition a top-up intent to 'credited' and add minutes to
    the user's wallet. Safe against concurrent webhook + verify calls.
    Returns the refreshed intent.
    """
    if _topup_intent_is_expired(intent):
        await db.topup_intents.update_one(
            {"id": intent["id"], "status": {"$nin": ["credited", "expired"]}},
            {
                "$set": {
                    "status": "expired",
                    "failed_reason": "intent_expired",
                    "expired_at": now_iso(),
                }
            },
        )
        return await db.topup_intents.find_one({"id": intent["id"]}, {"_id": 0}) or {**intent, "status": "expired"}

    # Existing isolated unit fixtures replace the module database with a
    # deliberately transaction-less fake.  Keep that test seam compatible;
    # the real runtime database is identity-bound to the transaction service
    # and can never enter this branch.
    if db is not reading_pass_service.db:
        set_doc = {"status": "credited", "credited_at": now_iso(), "credited_by": source}
        if payment_id:
            set_doc["razorpay_payment_id"] = payment_id
        res = await db.topup_intents.update_one(
            {"id": intent["id"], "status": {"$ne": "credited"}}, {"$set": set_doc}
        )
        if res.modified_count != 1:
            return await db.topup_intents.find_one({"id": intent["id"]}, {"_id": 0}) or intent
        seconds = int(intent["minutes"]) * 60
        user_id = intent["user_id"]
        await db.users.update_one(
            {"id": user_id, "role": "user"},
            {"$inc": {"reading_seconds_balance": seconds, "wallet_seconds": seconds}},
        )
        fresh = await db.users.find_one(
            {"id": user_id}, {"_id": 0, "reading_seconds_balance": 1, "wallet_seconds": 1}
        ) or {}
        await _record_wallet_ledger(
            user_id=user_id,
            action="topup_credit",
            seconds_delta=seconds,
            reason=f"Razorpay top-up · {intent.get('pack_id')} · {intent['minutes']} min",
            actor=f"razorpay:{source}",
            balance_after=int(fresh.get("reading_seconds_balance", fresh.get("wallet_seconds", 0)) or 0),
            extra={"topup_intent_id": intent["id"]},
        )
        return await db.topup_intents.find_one({"id": intent["id"]}, {"_id": 0}) or {**intent, **set_doc}

    # The intent transition, user balance increment, immutable ledger event,
    # compatibility transaction row, and audit event commit together.  This
    # closes the former crash window between marking an intent credited and
    # actually adding its seconds.
    try:
        refreshed = await reading_pass_service.credit_verified_payment(
            intent=intent,
            payment_id=payment_id or "",
            source=source,
        )
    except ReadingPassError as exc:
        raise _reading_pass_http_error(exc) from exc
    await _invalidate_user_cache(intent["user_id"])
    fresh = await db.users.find_one(
        {"id": intent["user_id"]},
        {"_id": 0, "reading_seconds_balance": 1, "wallet_seconds": 1},
    ) or {}
    await _set_user_wallet_cache(
        intent["user_id"],
        int(fresh.get("reading_seconds_balance", fresh.get("wallet_seconds", 0)) or 0),
    )
    return refreshed or intent


# ---------- Reader: create a top-up intent + Razorpay order ----------
@api.post("/payments/topup", response_model=TopUpCreateOut)
async def payments_create_topup(payload: TopUpCreateIn, user=Depends(require_user)):
    _public_paid_commerce_enabled_or_404()
    pack = PACKS_BY_ID.get(payload.pack_id)
    if not pack:
        raise HTTPException(status_code=400, detail="Unknown pack")
    if not razorpay_keys_configured():
        raise HTTPException(
            status_code=503,
            detail="Razorpay is not configured yet. Add RAZORPAY_KEY_ID and RAZORPAY_KEY_SECRET to enable payments.",
        )
    client = get_razorpay_client()
    if client is None:
        raise HTTPException(status_code=503, detail="Razorpay SDK is unavailable on this server.")

    intent_id = str(uuid.uuid4())
    receipt = f"earn-{intent_id[:24]}"  # Razorpay receipt must be <= 40 chars

    try:
        order = client.order.create({
            "amount": pack["amount_paise"],
            "currency": "INR",
            "receipt": receipt,
            "payment_capture": 1,
            "notes": {
                "intent_id": intent_id,
                "user_id": user["id"],
                "pack_id": pack["id"],
                "minutes": str(pack["minutes"]),
            },
        })
    except Exception as exc:  # razorpay.errors.* — swallow to a clean 502
        logger.exception("Razorpay order.create failed")
        raise HTTPException(status_code=502, detail=f"Could not start payment: {exc}")

    await db.topup_intents.insert_one({
        "id": intent_id,
        "user_id": user["id"],
        "user_email": user.get("email", ""),
        "pack_id": pack["id"],
        "minutes": pack["minutes"],
        "amount_paise": pack["amount_paise"],
        "currency": "INR",
        "razorpay_order_id": order["id"],
        "razorpay_payment_id": None,
        "status": "created",  # created -> paid -> credited (or failed)
        "mode": RAZORPAY_MODE,
        "created_at": now_iso(),
        "expires_at": topup_intent_expires_at(),
        "credited_at": None,
        "credited_by": None,
        "analytics_session_id": _safe_analytics_session_id(payload.anonymous_session_id),
        "analytics_attribution": _safe_analytics_attribution(payload.model_dump()),
        "analytics_environment": _safe_analytics_environment(payload.deployment_environment),
    })
    await _record_server_analytics_event(
        "checkout_started",
        session_id=payload.anonymous_session_id,
        route="/pricing",
        metadata={
            **_safe_analytics_attribution(payload.model_dump()),
            "pack_id": pack["id"],
            "minutes": pack["minutes"],
            "amount_inr": int(pack["amount_paise"]) // 100,
            "currency": "INR",
        },
        deployment_environment=payload.deployment_environment,
    )
    await _invalidate_user_cache(user["id"])

    return TopUpCreateOut(
        intent_id=intent_id,
        razorpay_order_id=order["id"],
        key_id=RAZORPAY_KEY_ID,
        amount=pack["amount_paise"],
        currency="INR",
        name="The Earnalism Digital Library",
        description=f'{pack["label"]} · {pack["minutes"]} minutes',
        pack=PackOut(**pack),
        prefill={
            "name": user.get("name", ""),
            "email": user.get("email", ""),
        },
    )


# ---------- Reader: verify Razorpay checkout signature & credit ----------
@api.post("/payments/verify")
async def payments_verify(payload: PaymentVerifyIn, user=Depends(require_user)):
    _public_paid_commerce_enabled_or_404()
    intent = await db.topup_intents.find_one(
        {"razorpay_order_id": payload.razorpay_order_id, "user_id": user["id"]},
        {"_id": 0},
    )
    if not intent:
        raise HTTPException(status_code=404, detail="Top-up intent not found")
    if not razorpay_keys_configured():
        raise HTTPException(status_code=503, detail="Razorpay is not configured")

    # Verify HMAC-SHA256(order_id|payment_id, KEY_SECRET)
    expected = _hmac_sha256_hex(
        RAZORPAY_KEY_SECRET,
        f"{payload.razorpay_order_id}|{payload.razorpay_payment_id}".encode("utf-8"),
    )
    if not hmac.compare_digest(expected, payload.razorpay_signature):
        await db.topup_intents.update_one({"id": intent["id"], "status": {"$ne": "credited"}}, {"$set": {"status": "failed", "failed_reason": "bad_signature"}})
        await _invalidate_user_cache(user["id"])
        raise HTTPException(status_code=400, detail="Invalid payment signature")

    payment = _fetch_captured_razorpay_payment(intent, payload.razorpay_payment_id)
    refreshed = await _credit_wallet_for_intent(intent, str(payment["id"]), "verify")
    if refreshed.get("status") != "credited":
        await _invalidate_user_cache(user["id"])
        raise HTTPException(status_code=409, detail="Top-up intent is expired or not creditable")
    await _record_purchase_conversion(refreshed)
    return {
        "ok": True,
        "intent": refreshed,
        "reading_seconds_balance": await _cached_user_wallet_seconds(user["id"]),
    }


# ---------- Razorpay webhook (authoritative) ----------
@api.post("/payments/webhook")
async def payments_webhook(request: Request):
    raw_body = await request.body()
    signature_values = request.headers.getlist("X-Razorpay-Signature")

    if not RAZORPAY_WEBHOOK_SECRET:
        # Refuse to silently accept unsigned events.
        raise HTTPException(status_code=503, detail="Webhook secret not configured")
    verified, signature_reason = _verified_razorpay_signature(RAZORPAY_WEBHOOK_SECRET, raw_body, signature_values)
    if not verified:
        # Store the rejected event so admins can audit attempts.
        try:
            await db.payment_webhook_events.insert_one({
                "id": str(uuid.uuid4()),
                "event_id": f"rejected:{uuid.uuid4()}",
                "event": "unknown",
                "status": "rejected_bad_signature",
                "signature_reason": signature_reason,
                "body_length": len(raw_body),
                "body_sha256": hashlib.sha256(raw_body).hexdigest(),
                "created_at": now_iso(),
            })
        except Exception:
            logger.warning("Could not persist rejected Razorpay webhook audit event", exc_info=True)
        raise HTTPException(status_code=400, detail="Invalid webhook signature")

    try:
        body = _json.loads(raw_body)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON")

    event = body.get("event", "")
    event_id = request.headers.get("X-Razorpay-Event-Id") or body.get("id")
    payment = (body.get("payload") or {}).get("payment", {}).get("entity") or {}
    payment_id = payment.get("id")
    order_id = payment.get("order_id")

    # Idempotency: reject duplicate event ids quickly.
    if event_id:
        seen = await db.payment_webhook_events.find_one({"event_id": event_id}, {"_id": 0})
        if seen:
            try:
                await db.payment_webhook_events.insert_one({
                    "id": str(uuid.uuid4()),
                    "event_id": f"duplicate:{uuid.uuid4()}",
                    "event": event or seen.get("event", ""),
                    "status": "duplicate_replay_blocked",
                    "event_id_hash": hashlib.sha256(str(event_id).encode("utf-8")).hexdigest()[:24],
                    "created_at": now_iso(),
                })
            except Exception:
                logger.warning("Could not persist duplicate Razorpay webhook metric", exc_info=True)
            return {"ok": True, "duplicate": True, "event_id": event_id}

    log_doc = {
        "id": str(uuid.uuid4()),
        "event_id": event_id,
        "event": event,
        "status": "received",
        "razorpay_order_id": order_id,
        "razorpay_payment_id": payment_id,
        "body_length": len(raw_body),
        "body_sha256": hashlib.sha256(raw_body).hexdigest(),
        "created_at": now_iso(),
    }

    intent = None
    if order_id:
        intent = await db.topup_intents.find_one({"razorpay_order_id": order_id}, {"_id": 0})

    if event == "payment.captured" and intent:
        if _razorpay_payment_matches_intent(payment, intent):
            refreshed = await _credit_wallet_for_intent(intent, payment_id, "webhook")
            log_doc["status"] = "credited" if refreshed.get("status") == "credited" else refreshed.get("status", "ignored")
            if log_doc["status"] == "credited":
                await _record_purchase_conversion(refreshed)
        else:
            log_doc["status"] = "rejected_payment_mismatch"
    elif event == "payment.failed" and intent:
        await db.topup_intents.update_one(
            {"id": intent["id"], "status": "created"},
            {"$set": {"status": "failed", "razorpay_payment_id": payment_id, "failed_reason": payment.get("error_description", "payment_failed")}},
        )
        await _invalidate_user_cache(intent.get("user_id", ""))
        log_doc["status"] = "marked_failed"
    elif not intent:
        log_doc["status"] = "unmatched_intent"
    else:
        log_doc["status"] = "ignored"

    await db.payment_webhook_events.insert_one(log_doc)
    return {"ok": True, "event": event, "status": log_doc["status"]}


# ---------- Dev-only: simulate a webhook to exercise the credit flow ----------
@api.post("/payments/_simulate_topup")
async def payments_simulate_topup(payload: TopUpCreateIn, user=Depends(require_user)):
    """Dev-only mirror of /payments/topup that does NOT call Razorpay. Creates
    a top-up intent with a synthetic order id so the credit path can be
    exercised end-to-end before real keys are wired up.

    Disabled when RAZORPAY_MODE is not 'test'.
    """
    _public_paid_commerce_enabled_or_404()
    if ENVIRONMENT == "production" or RAZORPAY_MODE != "test":
        raise HTTPException(status_code=403, detail="Simulator disabled outside test mode")
    pack = PACKS_BY_ID.get(payload.pack_id)
    if not pack:
        raise HTTPException(status_code=400, detail="Unknown pack")
    intent_id = str(uuid.uuid4())
    fake_order_id = f"order_test_{uuid.uuid4().hex[:18]}"
    await db.topup_intents.insert_one({
        "id": intent_id,
        "user_id": user["id"],
        "user_email": user.get("email", ""),
        "pack_id": pack["id"],
        "minutes": pack["minutes"],
        "amount_paise": pack["amount_paise"],
        "currency": "INR",
        "razorpay_order_id": fake_order_id,
        "razorpay_payment_id": None,
        "status": "created",
        "mode": "test_simulated",
        "created_at": now_iso(),
        "expires_at": topup_intent_expires_at(),
        "credited_at": None,
        "credited_by": None,
    })
    await _invalidate_user_cache(user["id"])
    return {
        "intent_id": intent_id,
        "razorpay_order_id": fake_order_id,
        "amount": pack["amount_paise"],
        "currency": "INR",
        "pack": PackOut(**pack).model_dump(),
        "simulated": True,
    }


@api.post("/payments/_simulate_webhook")
async def payments_simulate_webhook(
    intent_id: str,
    user=Depends(require_user),
):
    """Test helper. Only enabled when RAZORPAY_MODE=='test'. Lets a logged-in
    user (or admin via curl) drive an intent to 'credited' WITHOUT real
    Razorpay — useful when keys are not configured yet.
    """
    _public_paid_commerce_enabled_or_404()
    if ENVIRONMENT == "production" or RAZORPAY_MODE != "test":
        raise HTTPException(status_code=403, detail="Simulator disabled outside test mode")
    intent = await db.topup_intents.find_one({"id": intent_id}, {"_id": 0})
    if not intent:
        raise HTTPException(status_code=404, detail="Intent not found")
    if intent["user_id"] != user["id"]:
        raise HTTPException(status_code=403, detail="Not your intent")
    if intent["status"] == "credited":
        return {"ok": True, "duplicate": True, "intent": intent}
    fake_payment_id = f"pay_test_{uuid.uuid4().hex[:20]}"
    refreshed = await _credit_wallet_for_intent(intent, fake_payment_id, "simulate")
    refreshed_status = refreshed.get("status", "unknown")
    await db.payment_webhook_events.insert_one({
        "id": str(uuid.uuid4()),
        "event_id": f"evt_sim_{uuid.uuid4().hex[:20]}",
        "event": "payment.captured",
        "status": "credited_simulated" if refreshed_status == "credited" else f"{refreshed_status}_simulated",
        "razorpay_order_id": intent.get("razorpay_order_id"),
        "razorpay_payment_id": fake_payment_id,
        "raw": "{simulated}",
        "created_at": now_iso(),
    })
    return {
        "ok": True,
        "simulated": True,
        "intent": refreshed,
        "reading_seconds_balance": await _cached_user_wallet_seconds(user["id"]),
    }


# ---------- Reader: own top-up history ----------
@api.get("/payments/me/intents")
async def payments_my_intents(user=Depends(require_user)):
    cache_key = _user_payment_intents_cache_id(user["id"])
    cached = await _redis_cache_get("user-private", cache_key)
    if cached is not None:
        return cached
    rows = await db.topup_intents.find({"user_id": user["id"]}, {"_id": 0}).sort("created_at", -1).to_list(100)
    await _redis_cache_set("user-private", cache_key, rows, USER_PAYMENT_INTENTS_CACHE_TTL_SECONDS)
    return rows


# ---------- Admin: payments dashboard ----------
@api.get("/admin/payments/intents")
async def admin_list_intents(_=Depends(require_admin)):
    rows = await db.topup_intents.find({}, {"_id": 0}).sort("created_at", -1).to_list(2000)
    return rows


@api.get("/admin/payments/webhooks")
async def admin_list_webhooks(_=Depends(require_admin)):
    rows = await db.payment_webhook_events.find({}, {"_id": 0}).sort("created_at", -1).to_list(2000)
    return rows


@api.get("/admin/secure-reader/alerts")
async def admin_secure_reader_alerts(_=Depends(require_admin)):
    rows = await db.reader_security_events.find(
        {"event_type": {"$in": sorted(SECURE_READER_RECORDED_EVENTS)}},
        {"_id": 0},
    ).sort("created_at", -1).to_list(500)

    grouped: Dict[str, dict] = {}
    for row in rows:
        key = row.get("session_id") or row.get("id")
        alert = grouped.setdefault(key, {
            "session_id": key,
            "user_email": row.get("user_email", ""),
            "book_slug": row.get("book_slug", ""),
            "chapter_id": row.get("chapter_id", ""),
            "latest_at": row.get("created_at"),
            "total_attempts": 0,
            "events": {},
        })
        alert["total_attempts"] += 1
        event_type = row.get("event_type", "unknown")
        alert["events"][event_type] = alert["events"].get(event_type, 0) + 1
        if str(row.get("created_at", "")) > str(alert.get("latest_at", "")):
            alert["latest_at"] = row.get("created_at")

    alerts = sorted(grouped.values(), key=lambda item: item.get("latest_at") or "", reverse=True)
    high_risk = [item for item in alerts if item["total_attempts"] >= 3]
    return {
        "summary": {
            "events": len(rows),
            "sessions": len(alerts),
            "high_risk_sessions": len(high_risk),
        },
        "alerts": alerts,
    }


@api.get("/admin/launch-monitor/summary")
async def admin_launch_monitor_summary(_=Depends(require_admin)):
    return await build_launch_monitor_summary()


@api.post("/admin/payments/intents/{intent_id}/reconcile")
async def admin_reconcile_intent(intent_id: str, payload: PaymentReconcileIn, admin=Depends(require_admin)):
    """Manually mark an intent as credited (e.g. webhook never fired). Idempotent."""
    intent = await db.topup_intents.find_one({"id": intent_id}, {"_id": 0})
    if not intent:
        raise HTTPException(status_code=404, detail="Intent not found")
    if intent["status"] == "credited":
        return {"ok": True, "duplicate": True, "intent": intent}
    payment_id = intent.get("razorpay_payment_id")
    if not payment_id:
        raise HTTPException(status_code=409, detail="Captured payment proof is required for reconciliation")
    payment = _fetch_captured_razorpay_payment(intent, str(payment_id))
    refreshed = await _credit_wallet_for_intent(
        intent,
        str(payment["id"]),
        f"admin_reconcile:{admin.get('email','')}:{payload.note[:80]}",
    )
    return {"ok": True, "intent": refreshed}


def _current_rss_bytes() -> Optional[int]:
    statm = Path("/proc/self/statm")
    if not statm.exists():
        return None
    try:
        parts = statm.read_text(encoding="utf-8").split()
        if len(parts) < 2:
            return None
        page_size = os.sysconf("SC_PAGE_SIZE")
        return int(parts[1]) * int(page_size)
    except Exception:
        return None


def _process_memory_snapshot() -> Dict[str, Any]:
    max_rss_raw = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    # Linux reports KiB; macOS reports bytes. Railway runs Linux, but keep local
    # diagnostics readable on developer machines too.
    max_rss_bytes = max_rss_raw if max_rss_raw > 10 * 1024 * 1024 else max_rss_raw * 1024
    return {
        "rss_bytes": _current_rss_bytes(),
        "max_rss_bytes": max_rss_bytes,
        "public_cache_entries": len(_public_cache),
        "rate_limit_buckets": len(_rate_limit_hits),
    }


@api.get("/admin/system/cost-control")
async def admin_system_cost_control(_=Depends(require_admin)):
    return {
        "environment": ENVIRONMENT,
        "uptime_seconds": round(time.monotonic() - _PROCESS_STARTED_AT, 2),
        "memory": _process_memory_snapshot(),
        "flags": _cost_control_flags(),
        "active_background_jobs": int(_expensive_job_state.get("active", 0)),
        "expensive_jobs_started": dict(_expensive_job_state.get("started", {})),
        "expensive_jobs_blocked": dict(_expensive_job_state.get("blocked", {})),
        "runtime_keys_detected": {
            "openai": bool(os.environ.get("OPENAI_API_KEY")),
            "cloudinary": _cloudinary_config_detected(),
            "b2_storage": _b2_is_configured(),
            "redis": bool(REDIS_URL),
        },
        "notes": {
            "secrets_exposed": False,
            "heavy_jobs_default_disabled": (
                not ENABLE_BACKGROUND_WORKERS
                and not ENABLE_AUDIOBOOK_PIPELINE
                and not ENABLE_BOOK_RENDERING_JOBS
                and not ENABLE_COVER_GENERATION
                and not ENABLE_SCHEDULED_JOBS
                and not ENABLE_QUEUE_CONSUMER
            ),
        },
    }


@api.get("/admin/cache/status")
async def admin_cache_status(_=Depends(require_admin)):
    memory: Dict[str, Any] = {}
    keyspace: Dict[str, Any] = {}
    config: Dict[str, Any] = {}
    dbsize: Optional[int] = None
    if _redis_state_enabled():
        try:
            raw_memory = await _redis_client.info("memory")
            memory = {
                key: raw_memory.get(key)
                for key in (
                    "used_memory",
                    "used_memory_human",
                    "used_memory_peak",
                    "used_memory_peak_human",
                    "maxmemory",
                    "maxmemory_human",
                    "maxmemory_policy",
                    "mem_fragmentation_ratio",
                )
                if key in raw_memory
            }
        except Exception:
            logger.warning("Redis memory info failed", exc_info=True)
        try:
            keyspace = await _redis_client.info("keyspace")
        except Exception:
            logger.warning("Redis keyspace info failed", exc_info=True)
        try:
            dbsize = int(await _redis_client.dbsize())
        except Exception:
            logger.warning("Redis dbsize failed", exc_info=True)
        try:
            config = await _redis_client.config_get("maxmemory*")
        except Exception:
            config = {}

    return {
        "enabled": REDIS_CACHE_ENABLED,
        "available": _redis_state_enabled(),
        "public_metadata_enabled": REDIS_PUBLIC_METADATA_ENABLED or REDIS_CACHE_ENABLED or MULTI_REPLICA_ENABLED,
        "public_metadata_available": _public_metadata_redis_enabled(),
        "multi_replica_enabled": MULTI_REPLICA_ENABLED,
        "key_prefix": REDIS_KEY_PREFIX,
        "timeouts_seconds": {
            "connect": REDIS_SOCKET_CONNECT_TIMEOUT_SECONDS,
            "operation": REDIS_SOCKET_TIMEOUT_SECONDS,
        },
        "ttl_seconds": {
            "public": PUBLIC_CACHE_TTL_SECONDS,
            "user_auth": USER_AUTH_CACHE_TTL_SECONDS,
            "user_session": USER_SESSION_CACHE_TTL_SECONDS,
            "user_wallet": USER_WALLET_CACHE_TTL_SECONDS,
            "user_transactions": USER_TRANSACTIONS_CACHE_TTL_SECONDS,
            "user_payment_intents": USER_PAYMENT_INTENTS_CACHE_TTL_SECONDS,
            "reader_manifest": READER_MANIFEST_CACHE_TTL_SECONDS,
            "reader_book": READER_BOOK_CACHE_TTL_SECONDS,
            "reader_chapter": READER_CHAPTER_CACHE_TTL_SECONDS,
        },
        "compression": {
            "min_payload_bytes": REDIS_CACHE_COMPRESS_MIN_BYTES,
            "ttl_jitter_seconds": REDIS_CACHE_TTL_JITTER_SECONDS,
        },
        "reader_rum": {
            "enabled": READER_RUM_ENABLED,
            "sample_rate": READER_RUM_SAMPLE_RATE,
            "slow_ms": READER_RUM_SLOW_MS,
            "aggregate_ttl_seconds": READER_RUM_AGGREGATE_TTL_SECONDS,
        },
        "stats": dict(_cache_stats),
        "policy": {
            "allowed_payloads": REDIS_CACHE_ALLOWED_PAYLOADS,
            "excluded_payloads": REDIS_CACHE_EXCLUDED_PAYLOADS,
            "media_binary_guard_enabled": True,
            "media_binary_note": (
                "Redis stores metadata, reader manifests, chapter text and short-lived state only. "
                "Book-cover images and audiobook binaries stay on Cloudinary/CDN/browser caches."
            ),
        },
        "redis": {
            "dbsize": dbsize,
            "memory": memory,
            "keyspace": keyspace,
            "config": config,
            "startup_config": _redis_config_status,
            "requested_maxmemory": REDIS_MAXMEMORY,
            "requested_maxmemory_policy": REDIS_MAXMEMORY_POLICY,
        },
        "architecture_note": (
            "This Redis instance is a shared backend cache in the Railway service region. "
            "It lowers MongoDB pressure and cross-replica misses, but India/UK latency still depends on backend placement/CDN strategy."
        ),
    }


app.include_router(api)

# Kitchen Mate shares this Railway process and Motor pool only when explicitly enabled.
# Its data, sessions and API routes are isolated in backend.kitchen_mate.
if _env_bool("KITCHEN_MATE_ENABLED", False):
    try:
        from backend.kitchen_mate.api import build_router as build_kitchen_mate_router
    except ModuleNotFoundError as exc:
        if exc.name != "backend":
            raise
        from kitchen_mate.api import build_router as build_kitchen_mate_router
    app.include_router(build_kitchen_mate_router(client))

CANONICAL_PRODUCTION_CORS_ORIGINS = frozenset(
    {"https://theearnalism.com", "https://www.theearnalism.com"}
)


def resolve_cors_origins(
    environment: str,
    frontend_url: str = "",
    configured_origins: str = "",
) -> set[str]:
    """Build a closed CORS allowlist for the configured deployment."""
    origins = {
        origin.strip().rstrip("/")
        for origin in configured_origins.split(",")
        if origin.strip()
    }
    if frontend_url.strip():
        origins.add(frontend_url.strip().rstrip("/"))
    if environment == "production":
        # The public web origins are an explicit allowlist, not a wildcard or
        # an environment-dependent deployment assumption.
        origins.update(CANONICAL_PRODUCTION_CORS_ORIGINS)
    else:
        origins.update({"http://localhost:3000", "http://127.0.0.1:3000"})
    return origins


cors_origins = resolve_cors_origins(
    ENVIRONMENT,
    os.getenv("FRONTEND_URL", ""),
    os.getenv("CORS_ORIGINS", ""),
)

app.add_middleware(GZipMiddleware, minimum_size=1024)
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=sorted(cors_origins),
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=[
        "Authorization",
        "Cache-Control",
        "Content-Type",
        "Pragma",
        "X-Request-ID",
        "X-Requested-With",
        "X-Razorpay-Event-Id",
        "X-Razorpay-Signature",
        # Protected canonical pages carry this opaque, short-lived lease
        # pair.  Keep the CORS allowlist explicit: without these headers a
        # browser-origin request is preflight-blocked before the server can
        # authorize the active Reading Pass session.
        "X-Reading-Pass-Session",
        "X-Reading-Pass-Lease",
    ],
    expose_headers=[
        "X-Request-ID",
        "X-Response-Time-ms",
        "Server-Timing",
        "Cache-Control",
        "ETag",
        "X-Reader-Manifest-Version",
        "X-Reader-Chapter-Version",
    ],
)
# Header projection runs outside CORS and gzip; lifecycle accounting wraps it.
app.add_middleware(PublicCacheVaryOriginMiddleware)

# Outermost user middleware awaits its full ASGI application, not only
# call_next's response headers. This preserves streaming and background cleanup.
try:
    from utils.streaming_drain import StreamingDrainMiddleware
except ImportError:
    from backend.utils.streaming_drain import StreamingDrainMiddleware
app.add_middleware(StreamingDrainMiddleware, state=_shutdown_state)


# ---------- Seed ----------
SEED_CATEGORIES = [
    {"slug": "bengali-classics", "name": "Bengali Classics", "description": "A cultural identity shelf for Bengali literature, short fiction, and clean digital editions for readers in India and beyond.", "order": 1, "image_url": "/assets/shelves/bengali-classics.jpg"},
    {"slug": "literary-fiction", "name": "Literary Fiction", "description": "Enduring novels and modern literary works prepared for focused, thoughtful reading.", "order": 2, "image_url": "/assets/shelves/literary-fiction.jpg"},
    {"slug": "young-readers", "name": "Young Readers", "description": "Classic and modern children's books for younger readers, families, and lifelong rereading.", "order": 3, "image_url": "/assets/shelves/young-readers.jpg"},
    {"slug": "business", "name": "Business & Entrepreneurship", "description": "Founder reads on building, growing, and sustaining ventures.", "order": 4, "image_url": "/assets/shelves/business.jpg"},
    {"slug": "technology", "name": "Technology & AI", "description": "Software, AI, data, digital systems, product thinking, and the future of work.", "order": 5, "image_url": "/assets/shelves/technology-ai.jpg"},
    {"slug": "history-strategy", "name": "History & Strategy", "description": "Modern history, geopolitics, statecraft, diplomacy, and strategic thought.", "order": 6, "image_url": "/assets/shelves/history-strategy.jpg"},
    {"slug": "adventure", "name": "Adventure", "description": "Survival, journeys, and high-stakes stories of movement and courage.", "order": 7, "image_url": "/assets/shelves/adventure.jpg"},
    {"slug": "science-fiction", "name": "Science Fiction", "description": "Speculative classics about invention, time, society, and possible futures.", "order": 8, "image_url": "/assets/shelves/science-fiction.jpg"},
    {"slug": "gothic-fiction", "name": "Gothic Fiction", "description": "Atmospheric classics of fear, invention, mystery, and moral tension.", "order": 9, "image_url": "/assets/shelves/gothic-fiction.jpg"},
]

RETIRED_SEED_BOOK_SLUGS = frozenset({
    "the-architecture-of-intelligent-systems",
    "brownies-to-break-even-and-beyond",
})

RETIRED_PUBLIC_BLOG_SLUGS = frozenset({
    "the-quiet-power-of-a-premium-bookstore-brand",
})

SEED_POSTS = [
    {
        "slug": "why-every-small-business-needs-a-story-before-a-strategy",
        "title": "Why Every Small Business Needs a Story Before a Strategy",
        "excerpt": "Strategy without story is choreography without music. Here's how to find the line that holds your business together.",
        "content": "Most small businesses arrive at strategy too early. They map the funnel before they have found the feeling — the singular line a customer carries home. A story is not a tagline; it is the gravitational center that makes every later decision feel inevitable. When you know the story, pricing becomes posture, marketing becomes memory, and operations become craft.\n\nBegin with the moment you would defend in a quiet room: the reason this venture is worth your unhurried years. Write it down without flourish. Read it aloud. Then build the strategy that protects it.",
        "category": "Business",
        "pull_quote": "Strategy without story is choreography without music.",
        "cover_image_url": "https://images.unsplash.com/photo-1764087957302-ef0756ed8e0a?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1ODB8MHwxfHNlYXJjaHwxfHxsdXh1cnklMjBmb3VudGFpbiUyMHBlbiUyMHdyaXRpbmclMjBkZXNrfGVufDB8fHx8MTc3NzYxNzE3N3ww&ixlib=rb-4.1.0&q=85",
        "is_published": True,
    },
    {
        "slug": "the-quiet-power-of-a-premium-bookstore-brand",
        "title": "The Quiet Power of a Premium Bookstore Brand",
        "excerpt": "Why restraint, ritual, and refusal are the most underrated assets in running a modern independent bookstore.",
        "content": "A premium brand is not loud — it is precise. It refuses noisy launches, declines easy collaborations, and waits for the right shelf. In bookstores especially, restraint is the most expensive ingredient. The Earnalism is built around the same principle: fewer titles, deeper readings, a longer relationship with each book.\n\nTrust accrues like compound interest. Each careful decision becomes the next reader's reason to return.",
        "category": "Brand",
        "pull_quote": "A premium brand is not loud — it is precise.",
        "cover_image_url": "https://images.unsplash.com/photo-1565357457446-4705a9445e54?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2NzB8MHwxfHNlYXJjaHwyfHxhbnRpcXVlJTIwYm9vayUyMHBhZ2VzJTIwbWFjcm8lMjBwaG90b2dyYXBoeXxlbnwwfHx8fDE3Nzc2MTcxNzd8MA&ixlib=rb-4.1.0&q=85",
        "is_published": False,
    },
    {
        "slug": "how-reading-shapes-better-founders",
        "title": "How Reading Shapes Better Founders",
        "excerpt": "The founders who endure are not always the loudest readers — they are the most patient ones.",
        "content": "Books slow the founder's mind into the right tempo. They argue with you, comfort you, and rearrange your assumptions while you sleep. Strategy decks fade in a quarter; a great chapter stays for a decade.\n\nReading is not a productivity hack. It is a posture — a way of returning to depth in a culture that rewards velocity. The founders who endure tend to read like they breathe: regularly, unhurriedly, and across worlds.",
        "category": "Self-Growth",
        "pull_quote": "Reading is not a productivity hack. It is a posture.",
        "cover_image_url": "https://images.unsplash.com/photo-1761237771835-1d2914546cea?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NTY2ODh8MHwxfHNlYXJjaHwzfHxjYWxtJTIwbWluaW1hbCUyMGFic3RyYWN0JTIwd2FybSUyMHRleHR1cmV8ZW58MHx8fHwxNzc3NjE3MTc3fDA&ixlib=rb-4.1.0&q=85",
        "is_published": True,
    },
]
