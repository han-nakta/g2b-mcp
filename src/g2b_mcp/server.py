"""Public-safe G2B MCP server.

By default this module serves packaged JSON artifacts only. Optional v0.3 live
read tools are enabled only with an explicit flag/environment opt-in and return
bounded, sanitized summaries. The public server does not read operator caches or
expose raw rows, credentials, or authenticated URLs.
"""
from __future__ import annotations

import argparse
import datetime as dt
import getpass
import http.client
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Callable

try:  # Optional at import time so artifact tests can run without MCP installed.
    from mcp.server.fastmcp import FastMCP
except Exception:  # pragma: no cover - depends on optional runtime dependency
    FastMCP = None  # type: ignore[assignment,misc]

SENSITIVE_FIELD_PATTERNS = {
    "contact_or_email": re.compile(r"(email|e[-_]?mail|mail)", re.I),
    "contact_or_phone": re.compile(r"(tel|phone|fax|mobile|전화|팩스)", re.I),
    "officer_or_contact_person": re.compile(r"(officer|manager|담당|contact|ofcl|chrg)", re.I),
    "representative_person": re.compile(r"(rprsnt|representative|대표자|대표)", re.I),
    "address": re.compile(r"(address|addr|adrs|주소)", re.I),
    "business_registration_identifier": re.compile(r"(bizno|bizrno|사업자|business.*number|empno)", re.I),
}
SENSITIVE_VALUE_PATTERNS = [
    re.compile(r"https?://[^\s'\"<>]+", re.I),
    re.compile(r"(?:serviceKey|ServiceKey|api[_-]?key|token)=[^&\s'\"<>]+", re.I),
    re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    re.compile(r"(?<!\d)0\d{1,2}[-. ]?\d{3,4}[-. ]?\d{4}(?!\d)"),
    re.compile(r"(?<!\d)\d{3}[- ]?\d{2}[- ]?\d{5}(?!\d)"),
]

PUBLIC_SAFE_NOTICE = {
    "mode": "public_safe_artifact_server",
    "no_live_fetch": True,
    "no_raw_rows": True,
    "no_credentials": True,
    "privacy_boundary": "Returns catalog/schema/status/evidence summaries only. Sensitive-capable field names are summarized by category/count where practical.",
}

LIVE_PRIVACY_NOTICE = {
    "no_credentials": True,
    "key_exposed": False,
    "no_authenticated_url": True,
    "no_raw_rows": True,
    "sanitized_items_only": True,
}

MAX_LIVE_RESPONSE_BYTES = 10 * 1024 * 1024
# Per-attempt timeout for upstream calls. Hosted deployments lower it (G2B_FETCH_TIMEOUT) so a
# slow upstream cannot hold a serverless function open for minutes.
LIVE_FETCH_TIMEOUT_SECONDS = float(os.environ.get("G2B_FETCH_TIMEOUT", "20"))
# Seconds to wait before each retry of a transient network failure (connection
# reset, timeout, HTTP 429/5xx). Upstream result errors are never retried.
LIVE_FETCH_RETRY_DELAYS: tuple[float, ...] = (1.0, 2.0)
# The G2B list/search operations used by the search tools reject windows longer
# than 7 calendar days (inclusive) with resultCode 07 "입력범위값 초과 에러".
MAX_SEARCH_WINDOW_DAYS = 7
# Upstream result codes that mean "request succeeded" (00) or "no data" (03).
UPSTREAM_OK_CODES = {"00"}
UPSTREAM_NO_DATA_CODES = {"03"}
DEFAULT_API_KEY_ENV_FILE = Path.home() / ".config" / "g2b-mcp" / ".env"


def artifact_dir() -> Path:
    """Return artifact directory, preferring explicit env override."""
    env = os.environ.get("G2B_ARTIFACT_DIR")
    candidates = []
    if env:
        candidates.append(Path(env))
    here = Path(__file__).resolve()
    candidates.extend([
        Path.cwd() / "artifacts",
        here.parent / "artifacts",  # wheel-installed artifact location
        here.parents[2] / "artifacts",  # editable checkout from src/g2b_mcp/server.py
        here.parents[3] / "artifacts" if len(here.parents) > 3 else here.parents[2] / "artifacts",
    ])
    for candidate in candidates:
        if candidate.exists():
            return candidate
    return candidates[0]


_ARTIFACT_CACHE: dict[tuple[str, int, int], Any] = {}


def load_artifact(name: str) -> Any:
    """Load a packaged JSON artifact, cached per process (keyed by path, mtime and size).

    The 2.4MB catalog is read on every tool call; parsing it each time costs ~25ms of CPU.
    Callers must treat the returned object as read-only.
    """
    path = artifact_dir() / name
    stat = path.stat()
    key = (str(path), stat.st_mtime_ns, stat.st_size)
    cached = _ARTIFACT_CACHE.get(key)
    if cached is None:
        cached = json.loads(path.read_text(encoding="utf-8"))
        for old in [k for k in _ARTIFACT_CACHE if k[0] == key[0]]:
            del _ARTIFACT_CACHE[old]
        _ARTIFACT_CACHE[key] = cached
    return cached


def _parse_simple_env_line(line: str) -> tuple[str, str] | None:
    stripped = line.strip()
    if not stripped or stripped.startswith("#") or "=" not in stripped:
        return None
    key, value = stripped.split("=", 1)
    key = key.strip()
    value = value.strip().strip('"').strip("'")
    if not key or not re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", key):
        return None
    return key, value


def load_env_file(path: str | Path | None = None, override: bool = False) -> dict[str, str]:
    """Load a local env file without returning secret values.

    Process environment variables win by default. Return values are status-only
    markers so callers/tests can verify behavior without exposing credentials.
    """
    env_path = Path(path).expanduser() if path else DEFAULT_API_KEY_ENV_FILE
    if not env_path.exists():
        return {}
    loaded: dict[str, str] = {}
    for line in env_path.read_text(encoding="utf-8", errors="ignore").splitlines():
        parsed = _parse_simple_env_line(line)
        if not parsed:
            continue
        key, value = parsed
        allowed_key = key == "G2B_SERVICE_KEY" or (key.startswith("G2B_") and key.endswith("_API_KEY"))
        if not allowed_key:
            continue
        if override or not os.environ.get(key):
            os.environ[key] = value
        loaded[key] = "loaded"
    return loaded


def setup_api_key_env_file(api_key: str, path: str | Path | None = None, env_name: str = "G2B_SERVICE_KEY") -> dict[str, Any]:
    """Persist a user-owned API key in a local 0600 env file without echoing it."""
    if env_name != "G2B_SERVICE_KEY" and not (env_name.startswith("G2B_") and env_name.endswith("_API_KEY")):
        raise ValueError("env_name must be G2B_SERVICE_KEY or a G2B_*_API_KEY variable")
    value = str(api_key or "").strip()
    if not value:
        raise ValueError("API key must not be empty")
    env_path = Path(path).expanduser() if path else DEFAULT_API_KEY_ENV_FILE
    env_path.parent.mkdir(parents=True, exist_ok=True)
    lines: list[str] = []
    replaced = False
    if env_path.exists():
        for line in env_path.read_text(encoding="utf-8", errors="ignore").splitlines():
            parsed = _parse_simple_env_line(line)
            if parsed and parsed[0] == env_name:
                lines.append(f"{env_name}={value}")
                replaced = True
            else:
                lines.append(line)
    if not replaced:
        lines.append(f"{env_name}={value}")
    # Create with 0600 from the start so the key is never readable under a looser default mode.
    fd = os.open(env_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines).rstrip("\n") + "\n")
    os.chmod(env_path, 0o600)  # also tightens a pre-existing file created with a looser mode
    return {
        "saved": True,
        "env_file": str(env_path),
        "env_name": env_name,
        "file_mode": "0600",
        "key_exposed": False,
        "next_step": f"Run: g2b-mcp --mode stdio --enable-live-fetch --api-key-env-file {env_path}",
    }


def g2b_api_key_setup_instructions() -> dict[str, Any]:
    """Return safe local setup instructions; never asks for or returns a key."""
    return {
        "recommended_cli": "g2b-mcp --setup-api-key",
        "default_env_file": str(DEFAULT_API_KEY_ENV_FILE),
        "server_command": "g2b-mcp --mode stdio --enable-live-fetch",
        "env_name": "G2B_SERVICE_KEY",
        "safety": {
            "hidden_prompt": True,
            "file_mode": "0600",
            "key_exposed": False,
            "do_not_commit": True,
            "mcp_tool_will_not_collect_key": True,
        },
        "privacy": _live_privacy(),
    }


def _services() -> list[dict[str, Any]]:
    return load_artifact("catalog.json").get("services", [])


def _find_service(service: str) -> dict[str, Any]:
    wanted = service.strip()
    for svc in _services():
        if wanted in {svc.get("slug"), svc.get("service_no"), svc.get("name_en"), svc.get("name_ko")}:
            return svc
    raise KeyError(f"Unknown G2B service: {service}")


def _find_operation(service: dict[str, Any], operation: str) -> dict[str, Any]:
    wanted = operation.strip()
    for op in service.get("operations", []) or []:
        if wanted in {op.get("operation"), op.get("name_ko"), op.get("endpoint")}:
            return op
    raise KeyError(f"Unknown operation for {service.get('slug')}: {operation}")


def _sensitive_categories(fields: list[str]) -> dict[str, int]:
    counts = {name: 0 for name in SENSITIVE_FIELD_PATTERNS}
    for field in fields:
        for category, pattern in SENSITIVE_FIELD_PATTERNS.items():
            if pattern.search(str(field)):
                counts[category] += 1
    return {k: v for k, v in counts.items() if v}


def _field_name(field: Any) -> str:
    if isinstance(field, dict):
        return str(field.get("name") or field.get("field") or field.get("id") or "")
    return str(field)


def _safe_service_summary(svc: dict[str, Any]) -> dict[str, Any]:
    return {
        "service_no": svc.get("service_no", ""),
        "slug": svc.get("slug", ""),
        "name_ko": svc.get("name_ko", ""),
        "name_en": svc.get("name_en", ""),
        "operation_count": len(svc.get("operations", []) or []),
        "catalog_status": svc.get("catalog_status", ""),
        "formats": svc.get("formats", []),
        "api_key_env": svc.get("api_key_env", ""),
        "availability": svc.get("availability", "available"),
        "provider_notices": svc.get("provider_notices", []),
        "provider_docs": _provider_docs_summary(svc),
    }


def _provider_docs_summary(svc: dict[str, Any]) -> dict[str, Any]:
    docs = svc.get("provider_docs") or {}
    portal = docs.get("data_go_kr") or {}
    reference = docs.get("reference_doc") or {}
    if not portal and not reference:
        return {}
    return {
        "data_go_kr_url": portal.get("url", ""),
        "data_go_kr_updated": portal.get("updated", ""),
        "reference_doc": reference.get("file_name", ""),
        "reference_doc_latest_revision": reference.get("latest_revision", {}),
        "documented_operations_not_in_catalog": svc.get("documented_operations_not_in_catalog", []),
    }


def _safe_operation_summary(op: dict[str, Any], include_fields: bool = False) -> dict[str, Any]:
    response_fields = [_field_name(f) for f in (op.get("sample_output_fields", []) or [])]
    sensitive = _sensitive_categories(response_fields)
    safe = {
        "operation": op.get("operation", ""),
        "name_ko": op.get("name_ko", ""),
        "endpoint": op.get("endpoint", ""),
        "status": op.get("status", ""),
        "auth_param": op.get("auth_param", ""),
        "date_format": op.get("date_format", ""),
        "request_param_count": len(op.get("request_params", []) or []),
        "response_field_count": len(response_fields),
        "sensitive_field_count": sum(sensitive.values()),
        "sensitive_field_categories": sensitive,
        "daily_traffic_limit": op.get("daily_traffic_limit", ""),
        "query_windows": op.get("query_windows", []),
        "call_hints": op.get("call_hints", []),
        "notes": op.get("notes", ""),
    }
    if include_fields:
        safe["request_params"] = op.get("request_params", []) or []
        safe["safe_response_field_names"] = [f for f in response_fields if f and not _sensitive_categories([f])]
    return safe


def _live_fetch_enabled() -> bool:
    return os.environ.get("G2B_ENABLE_LIVE_FETCH", "").strip().lower() in {"1", "true", "yes", "on"}


def _catalog_api_key_envs(svc: dict[str, Any] | None = None) -> list[str]:
    envs = ["G2B_SERVICE_KEY"]
    if svc and svc.get("api_key_env"):
        envs.append(str(svc["api_key_env"]))
    return list(dict.fromkeys(envs))


def _configured_api_key(svc: dict[str, Any] | None = None) -> tuple[str | None, str | None]:
    for env_name in _catalog_api_key_envs(svc):
        value = os.environ.get(env_name, "")
        if value:
            return env_name, value
    return None, None


def _credential_values_for_redaction() -> list[str]:
    values = []
    for env_name, value in os.environ.items():
        if not value:
            continue
        if env_name == "G2B_SERVICE_KEY" or (env_name.startswith("G2B_") and env_name.endswith("_API_KEY")):
            values.append(value)
            try:
                values.append(urllib.parse.quote(value, safe=""))
            except Exception:
                pass
    return sorted(set(values), key=len, reverse=True)


def _redact_sensitive_text(value: Any) -> Any:
    if not isinstance(value, str):
        return value
    redacted = value
    for secret in _credential_values_for_redaction():
        if secret:
            redacted = redacted.replace(secret, "[REDACTED]")
    for pattern in SENSITIVE_VALUE_PATTERNS:
        redacted = pattern.sub("[REDACTED]", redacted)
    return redacted


def _safe_value(value: Any) -> Any:
    if isinstance(value, str):
        return _redact_sensitive_text(value)
    if isinstance(value, (int, float, bool)) or value is None:
        return value
    return _redact_sensitive_text(str(value))


def _safe_mapping(values: dict[str, Any]) -> dict[str, Any]:
    return {str(key): _safe_value(value) for key, value in (values or {}).items()}


def _live_privacy() -> dict[str, Any]:
    return {**LIVE_PRIVACY_NOTICE, "live_fetch_enabled": _live_fetch_enabled()}

def _failure_marker(code: str, kind: str = "FAILED") -> str:
    return f"[{kind}] {code}"

def _next_queries(kind: str, query: str = "", start_date: str = "", end_date: str = "", category: str = "goods") -> list[dict[str, Any]]:
    base = {
        "query": _safe_value(query),
        "start_date": _safe_value(start_date),
        "end_date": _safe_value(end_date),
        "category": _safe_value(category),
    }
    if kind == "bid_notices":
        return [
            {"task": "successful_bids", **base, "why": "Check award outcomes for the same topic/date window."},
            {"task": "contracts", **base, "why": "Check resulting contract summaries for the same topic/date window."},
            {"task": "market_scan", **base, "why": "Run the consolidated notice→award→contract workflow."},
        ]
    if kind == "successful_bids":
        return [
            {"task": "contracts", **base, "why": "Trace awards into contract summaries."},
            {"task": "bid_notices", **base, "why": "Broaden back to originating notices."},
        ]
    if kind == "contracts":
        return [
            {"task": "bid_notices", **base, "why": "Find upstream/current notices in the same market."},
            {"task": "successful_bids", **base, "why": "Compare award status before contract summaries."},
            {"task": "market_scan", **base, "why": "Review notices, awards, and contracts together."},
        ]
    if kind == "market_scan":
        return [
            {"task": "bid_notices", **base, "why": "Focus on active/open opportunities."},
            {"task": "successful_bids", **base, "why": "Focus on recent award outcomes."},
            {"task": "contracts", **base, "why": "Focus on contract history and spend bands."},
        ]
    return []

def _attach_next_queries(result: dict[str, Any], kind: str, query: str = "", start_date: str = "", end_date: str = "", category: str = "goods") -> dict[str, Any]:
    result.setdefault("next_queries", _next_queries(kind, query, start_date, end_date, category))
    return result


def _operation_param_names(op: dict[str, Any]) -> set[str]:
    return {str(p.get("name")) for p in op.get("request_params", []) or [] if p.get("name")}


def _auth_param_name(op: dict[str, Any]) -> str:
    return str(op.get("auth_param") or "ServiceKey")


AUTO_FILLED_PARAMS = {"numofrows", "pageno", "type"}


def _ignored_params(op: dict[str, Any], params: dict[str, Any]) -> list[str]:
    """Caller-supplied names this operation does not accept (they are not sent upstream)."""
    allowed = _operation_param_names(op)
    auth_like = {_auth_param_name(op).lower(), "servicekey", "service_key", "api_key", "apikey"}
    return [str(_safe_value(k)) for k in params or {} if k not in allowed and k.lower() not in auth_like | AUTO_FILLED_PARAMS]


def _coerce_num_rows(value: Any, default: int = 10) -> int:
    try:
        num = int(value)
    except (TypeError, ValueError):
        num = default
    return max(1, min(num, 10))


def _clean_params_for_operation(op: dict[str, Any], params: dict[str, Any], num_rows: int | None = None) -> dict[str, Any]:
    allowed = _operation_param_names(op)
    auth = _auth_param_name(op)
    cleaned: dict[str, Any] = {}
    for key, value in (params or {}).items():
        if key == auth or key.lower() in {"servicekey", "service_key", "api_key", "apikey"}:
            continue
        if key in allowed:
            cleaned[key] = value
    if "pageNo" in allowed:
        cleaned.setdefault("pageNo", 1)
    if "numOfRows" in allowed:
        cleaned["numOfRows"] = _coerce_num_rows(num_rows if num_rows is not None else cleaned.get("numOfRows", 10))
    if "type" in allowed:
        cleaned.setdefault("type", "json")
    return cleaned


def g2b_check_api_key(service: str = "") -> dict[str, Any]:
    """Check whether a user-owned API key is configured without exposing it."""
    svc = _find_service(service) if service else None
    env_name, _value = _configured_api_key(svc)
    return {
        "configured": bool(env_name),
        "configured_env": env_name or "",
        "live_fetch_enabled": _live_fetch_enabled(),
        "key_exposed": False,
        "preferred_env": "G2B_SERVICE_KEY",
        "fallback_envs_considered": [e for e in _catalog_api_key_envs(svc) if e != "G2B_SERVICE_KEY"],
        "privacy": _live_privacy(),
    }


def g2b_validate_operation_params(service: str, operation: str, params: dict[str, Any]) -> dict[str, Any]:
    """Validate params against packaged catalog only; never performs network I/O."""
    svc = _find_service(service)
    op = _find_operation(svc, operation)
    params = params or {}
    auth = _auth_param_name(op)
    allowed = _operation_param_names(op)
    auth_like = {auth, "ServiceKey", "serviceKey", "service_key", "api_key", "apikey"}
    missing = [
        str(p.get("name"))
        for p in op.get("request_params", []) or []
        if p.get("required")
        and p.get("name") not in auth_like
        and str(p.get("name")).lower() not in AUTO_FILLED_PARAMS
        and p.get("name") not in params
    ]
    unknown = [k for k in params if k not in allowed and k not in auth_like]
    auth_policy = {k: "ignored_from_params_use_env" for k in params if k in auth_like}
    return {
        "service": svc.get("slug", service),
        "operation": op.get("operation", operation),
        "valid": not missing and not unknown,
        "marker": "" if not missing and not unknown else _failure_marker("INVALID_PARAMS"),
        "missing_required_non_auth_params": missing,
        "unknown_params": unknown,
        "auth_param_policy": auth_policy or {auth: "read_from_env_never_from_params"},
        "hints": {
            "numOfRows_max_for_live_summary": 10,
            "pageNo_default": 1,
            "auth_source": "environment_only",
            "preferred_api_key_env": "G2B_SERVICE_KEY",
            "service_specific_fallback_env": svc.get("api_key_env", ""),
            "call_hints": op.get("call_hints", []),
        },
        "privacy": _live_privacy(),
    }


def g2b_build_safe_request_preview(service: str, operation: str, params: dict[str, Any]) -> dict[str, Any]:
    """Build a sanitized request preview without key values or a full authenticated URL."""
    svc = _find_service(service)
    op = _find_operation(svc, operation)
    env_name, _value = _configured_api_key(svc)
    cleaned = _clean_params_for_operation(op, params or {})
    sanitized = _safe_mapping(cleaned)
    auth = _auth_param_name(op)
    if env_name:
        sanitized[auth] = "[REDACTED_FROM_ENV]"
    return {
        "service": svc.get("slug", service),
        "operation": op.get("operation", operation),
        "endpoint": op.get("endpoint", ""),
        "method": svc.get("method") or "GET",
        "sanitized_params": sanitized,
        "credential_configured": bool(env_name),
        "credential_source": env_name or "",
        "warning": "Preview omits key value and never returns a full authenticated URL.",
        "privacy": _live_privacy(),
    }


def _build_live_url(endpoint: str, params: dict[str, Any], auth_param: str, api_key: str) -> str:
    query = {**params, auth_param: api_key}
    return endpoint + "?" + urllib.parse.urlencode(query)


def _parse_json_or_xml(raw: bytes) -> dict[str, Any]:
    text = raw.decode("utf-8", errors="replace")
    try:
        parsed = json.loads(text)
        return parsed if isinstance(parsed, dict) else {"data": parsed}
    except json.JSONDecodeError:
        pass
    root = ET.fromstring(text)

    def elem_to_obj(elem: ET.Element) -> Any:
        children = list(elem)
        if not children:
            return elem.text or ""
        grouped: dict[str, Any] = {}
        for child in children:
            value = elem_to_obj(child)
            if child.tag in grouped:
                if not isinstance(grouped[child.tag], list):
                    grouped[child.tag] = [grouped[child.tag]]
                grouped[child.tag].append(value)
            else:
                grouped[child.tag] = value
        return grouped

    return {root.tag: elem_to_obj(root)}


def _body_items(body: Any) -> list[dict[str, Any]]:
    if not isinstance(body, dict):
        return []
    items = body.get("items", [])
    if isinstance(items, dict) and "item" in items:
        items = items["item"]
    if isinstance(items, dict):
        items = [items]
    if not isinstance(items, list):
        return []
    return [i for i in items if isinstance(i, dict)]


def _amount_band(value: Any) -> str:
    try:
        amount = float(str(value).replace(",", ""))
    except (TypeError, ValueError):
        return ""
    if amount < 10_000_000:
        return "under_10m_krw"
    if amount < 100_000_000:
        return "10m_to_100m_krw"
    if amount < 1_000_000_000:
        return "100m_to_1b_krw"
    return "over_1b_krw"


# Response fields the live tools surface in summaries (field name -> summary key); everything else is dropped.
SAFE_ITEM_ALIASES = {
    "bidNtceNm": "title",
    "ntceInsttNm": "notice_org",
    "dminsttNm": "demand_org",
    "bidNtceDt": "notice_date",
    "opengDt": "opening_date",
    "bidClseDt": "close_date",
    "bsnsDivNm": "procurement_type",
    "cntrctCnclsMthdNm": "contract_method",
    "cntrctNm": "contract_name",
    "cnstwkNm": "contract_name",  # construction contracts return this instead of cntrctNm
    "cntrctInsttNm": "contract_org",
    "cntrctCnclsDate": "contract_date",
}
# Amount fields reported only as coarse bands (field name -> summary key). Two fields may share a key
# only if no response contains both.
AMOUNT_BAND_FIELDS = {
    "presmptPrce": "estimated_price_band",
    "asignBdgtAmt": "budget_band",
    "bdgtAmt": "budget_band",
    "bssamt": "base_price_band",
    "thtmCntrctAmt": "contract_amount_band",
}
# Public lookup identifiers, passed through under their own names so they can be sent back as
# request parameters (several detail operations accept nothing else).
SAFE_IDENTIFIER_FIELDS = (
    "bidNtceNo", "bidNtceOrd", "bidClsfcNo", "rbidNo", "bfSpecRgstNo", "orderPlanUntyNo", "prcrmntReqNo",
    "untyCntrctNo", "dcsnCntrctNo", "cntrctRefNo", "shopngCntrctNo", "dlvrReqNo", "dlvrReqChgOrd", "opninNo",
    "prdctClsfcNo", "dtilPrdctClsfcNo", "prdctIdntNo", "bfchgPrdctClsfcNo", "afchgPrdctClsfcNo",
    "indstrytyCd", "dminsttCd",
)
# Non-personal descriptive fields (product, industry, region, status and date values), also passed
# through under their own names. No person or company names, contacts, URLs or exact amounts.
SAFE_REFERENCE_FIELDS = (
    "prdctClsfcNoNm", "prdctClsfcNoEngNm", "dtilPrdctClsfcNoNm", "prdctIdntNoNm", "krnPrdctNm",
    "bfchgPrdctClsfcNoNm", "afchgPrdctClsfcNm", "afchgPrdctClsfcNoNm",
    "attrNm", "attrVal", "attrUnit", "prdnm", "spec", "unit", "prdctUnit", "prdctQty", "uprcDivNm",
    "cnsttyClsfcNm", "cnstwkDivNm", "cnstwkDivCdNm", "qtyCalcCtyclNm", "netRsceCd", "rsceNm", "rsceSpecNm",
    "lvlRsceClsfcNm1", "splyJrsdctRgnNm",
    "lcnsLmtNm", "prtcptPsblRgnNm", "IncntvRgnNm", "JntcontrctDutyRgnNm", "rgnDutyJntcontrctRt",
    "subsiCnsttyNm", "indstrytyNm", "indstrytyStatsNm", "rgnNm", "cnstrtsiteRgnNm",
    "opengRsltDivNm", "opengRank", "bidprcrt", "nobidRsn", "prearngPrceDcsnMthdNm",
    "chgDivNm", "atchDocDivNm", "eorderDocDivNm", "corpBsnsDivNm", "mnfctDivNm", "mnfctYn", "useYn",
    "dlvrReqNm", "dlvrDaynum",
    "rgstDt", "chgDt", "chgDate", "dltDt", "inptDt", "pblctDate", "nticeDt", "vldPrdExprtDt",
)
MAX_SUMMARY_VALUE_CHARS = 200
_IDENTIFIER_VALUE = re.compile(r"[A-Za-z0-9-]{1,40}")


def _safe_identifier(value: Any) -> Any:
    """Pass plain public identifiers through; a 10-digit product code must not be read as a business number."""
    text = str(value).strip()
    if _IDENTIFIER_VALUE.fullmatch(text) and not any(secret in text for secret in _credential_values_for_redaction()):
        return text
    return _safe_value(value)


def _sanitize_item(item: dict[str, Any]) -> dict[str, Any]:
    safe: dict[str, Any] = {}
    safe_aliases = SAFE_ITEM_ALIASES
    amount_fields = AMOUNT_BAND_FIELDS
    for key, value in item.items():
        if _sensitive_categories([key]):
            continue
        if key in safe_aliases and value not in (None, ""):
            safe[safe_aliases[key]] = _safe_value(value)
        elif key in amount_fields:
            # Foreign-procurement contracts give the currency in "<field>Crncy"; the bands are in won.
            currency = str(item.get(f"{key}Crncy") or "KRW").strip().upper()
            band = _amount_band(value) if currency == "KRW" else ""
            if band:
                safe[amount_fields[key]] = band
        elif key in SAFE_IDENTIFIER_FIELDS and value not in (None, ""):
            safe[key] = _safe_identifier(value)
        elif key in SAFE_REFERENCE_FIELDS and value not in (None, ""):
            safe[key] = str(_safe_value(value))[:MAX_SUMMARY_VALUE_CHARS]
    return safe


def _response_envelope(payload: dict[str, Any]) -> dict[str, Any]:
    """Return the dict holding header/body across G2B response shapes.

    Normal responses use ``{"response": {...}}``. Error responses arrive as
    ``{"nkoneps.com.response.ResponseError": {"header": ...}}`` and data.go.kr
    gateway errors as ``{"OpenAPI_ServiceResponse": {"cmmMsgHeader": ...}}``.
    """
    response = payload.get("response")
    if isinstance(response, dict):
        return response
    for value in payload.values():
        if isinstance(value, dict) and ("header" in value or "cmmMsgHeader" in value):
            return value
    return payload


def _summarize_payload(payload: dict[str, Any], request_preview: dict[str, Any]) -> dict[str, Any]:
    response = _response_envelope(payload)
    header_obj = response.get("header") or response.get("cmmMsgHeader") or {}
    header: dict[str, Any] = header_obj if isinstance(header_obj, dict) else {}
    body_obj = response.get("body", {})
    body: dict[str, Any] = body_obj if isinstance(body_obj, dict) else {}
    items = _body_items(body)
    field_names = sorted({str(k) for item in items for k in item.keys() if not _sensitive_categories([str(k)])})
    sanitized_items = [_sanitize_item(item) for item in items[:3]]
    result_code = header.get("resultCode") or header.get("result_code") or header.get("returnReasonCode") or ""
    result_msg = header.get("resultMsg") or header.get("result_msg") or header.get("returnAuthMsg") or header.get("errMsg") or ""
    return {
        "result_code": str(result_code),
        "result_msg": _safe_value(result_msg),
        "total_count": body.get("totalCount") or body.get("total_count") or 0,
        "item_count": len(items),
        "field_names": field_names[:50],
        "sanitized_items": sanitized_items,
        "request": request_preview,
        "privacy": _live_privacy(),
    }


def _window_date(value: Any, unit: str) -> dt.date | None:
    digits = re.sub(r"\D", "", str(value or ""))
    try:
        if unit == "month":
            return dt.date(int(digits[:4]), int(digits[4:6]), 1) if len(digits) >= 6 else None
        return dt.datetime.strptime(digits[:8], "%Y%m%d").date() if len(digits) >= 8 else None
    except ValueError:
        return None


def _add_months(day: dt.date, months: int) -> dt.date:
    month_index = day.month - 1 + months
    year, month = day.year + month_index // 12, month_index % 12 + 1
    for last_day in (31, 30, 29, 28):
        try:
            return dt.date(year, month, min(day.day, last_day))
        except ValueError:
            continue
    return day


def _window_limit_text(window: dict[str, Any]) -> str:
    if window.get("max_days"):
        return f"{window['max_days']} calendar day(s)"
    return f"{window.get('max_months')} month(s)"


def _query_window_violation(op: dict[str, Any], params: dict[str, Any]) -> dict[str, Any] | None:
    """Check the provider's documented maximum date range (catalog ``query_windows``)."""
    for window in op.get("query_windows", []) or []:
        begin_name, end_name = window.get("params", ["", ""])
        unit = window.get("unit", "day")
        start = _window_date(params.get(begin_name), unit)
        end = _window_date(params.get(end_name), unit)
        if start is None or end is None:
            continue  # absent or malformed values are left to the API's own validation
        if end < start:
            reason = f"{end_name} must not be earlier than {begin_name}."
        elif unit == "month":
            # YYYYMM pairs: the provider limits the month difference (live probe 2026-12-08:
            # "최대 1년" accepts 202512-202612 and rejects 202511-202612).
            diff = (end.year - start.year) * 12 + end.month - start.month
            if diff <= int(window.get("max_months") or 0):
                continue
            reason = f"{end_name} is {diff} months after {begin_name}."
        elif window.get("max_days"):
            span = (end - start).days + 1
            if span <= int(window["max_days"]):
                continue
            reason = f"{begin_name}-{end_name} spans {span} calendar days (start and end inclusive)."
        else:
            if end <= _add_months(start, int(window.get("max_months") or 0)):
                continue
            reason = f"{begin_name}-{end_name} is longer than {window.get('max_months')} month(s)."
        return {
            "code": "INVALID_DATE_RANGE",
            "message": f"{reason} This operation accepts at most {_window_limit_text(window)} per request; split longer ranges into several calls.",
            "params": [begin_name, end_name],
            "max_days": window.get("max_days"),
            "max_months": window.get("max_months"),
            "limit_source": window.get("source", ""),
        }
    return None


def _result_code_info(code: str) -> dict[str, Any]:
    """Describe an upstream result code using the provider's published code tables."""
    rows = [r for r in load_artifact("catalog.json").get("result_codes", []) or [] if str(r.get("code")) == code]
    rows.sort(key=lambda r: 0 if "data.g2b.go.kr" in str(r.get("source")) else 1)
    if not rows:
        return {}
    row = rows[0]
    return {k: row.get(k, "") for k in ("name", "category", "description", "action", "source")}


def _attach_service_notice(result: dict[str, Any], svc: dict[str, Any]) -> dict[str, Any]:
    if svc.get("availability") == "suspended":
        result["service_availability"] = "suspended"
        result["service_notice"] = (svc.get("provider_notices") or [""])[0]
    return result


def _fetch_live_payload(req: urllib.request.Request, timeout: float | None = None) -> dict[str, Any]:
    with urllib.request.urlopen(req, timeout=timeout or LIVE_FETCH_TIMEOUT_SECONDS) as response:
        body = response.read(MAX_LIVE_RESPONSE_BYTES + 1)
    if len(body) > MAX_LIVE_RESPONSE_BYTES:
        raise ValueError("live response exceeds size limit")
    return _parse_json_or_xml(body)


def _is_timeout_error(exc: BaseException) -> bool:
    reason = getattr(exc, "reason", None)
    return isinstance(exc, TimeoutError) or isinstance(reason, TimeoutError) or getattr(exc, "code", None) == 504


def _with_call_notes(result: dict[str, Any], op: dict[str, Any], ignored: list[str]) -> dict[str, Any]:
    """Tell the caller which inputs were dropped and, when nothing came back, how this operation is called."""
    if ignored:
        result["ignored_params"] = ignored
    if op.get("call_hints") and (result.get("error") or not result.get("item_count")):
        result["call_hints"] = op["call_hints"]
    return result


def _is_retryable_fetch_error(exc: BaseException) -> bool:
    """Retry only transient transport failures, never parse/size/upstream errors."""
    if isinstance(exc, urllib.error.HTTPError):
        return exc.code == 429 or exc.code >= 500
    # URLError, ConnectionResetError, TimeoutError and socket errors are OSError subclasses.
    return isinstance(exc, (OSError, http.client.HTTPException))


def g2b_call_operation_summary(service: str, operation: str, params: dict[str, Any], num_rows: int = 10) -> dict[str, Any]:
    """Call one operation only in explicit live mode and return a sanitized summary."""
    svc = _find_service(service)
    op = _find_operation(svc, operation)
    preview = g2b_build_safe_request_preview(service, operation, {**(params or {}), "numOfRows": num_rows})
    if not _live_fetch_enabled():
        return {
            "marker": _failure_marker("LIVE_FETCH_DISABLED"),
            "error": {"code": "LIVE_FETCH_DISABLED", "message": "Start with --enable-live-fetch to permit bounded live reads."},
            "request": preview,
            "privacy": _live_privacy(),
            "next_queries": _next_queries("market_scan"),
        }
    env_name, api_key = _configured_api_key(svc)
    if not api_key:
        return {
            "marker": _failure_marker("API_KEY_NOT_CONFIGURED"),
            "error": {"code": "API_KEY_NOT_CONFIGURED", "message": "Set G2B_SERVICE_KEY or the service-specific catalog env locally."},
            "request": preview,
            "privacy": _live_privacy(),
            "next_queries": _next_queries("market_scan"),
        }
    cleaned = _clean_params_for_operation(op, params or {}, num_rows=num_rows)
    ignored = _ignored_params(op, params or {})
    preview = g2b_build_safe_request_preview(service, operation, cleaned)
    violation = _query_window_violation(op, cleaned)
    if violation is not None:
        return _attach_service_notice(_with_call_notes({
            "marker": _failure_marker("INVALID_DATE_RANGE"),
            "error": violation,
            "request": preview,
            "service": svc.get("slug", service),
            "operation": op.get("operation", operation),
            "privacy": _live_privacy(),
            "next_queries": _next_queries("market_scan"),
        }, op, ignored), svc)
    url = _build_live_url(str(op.get("endpoint", "")), cleaned, _auth_param_name(op), api_key)
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "g2b-mcp/0.3-live-alpha"})
    slow_timeout = float(op.get("fetch_timeout_seconds") or 0)
    timeout = max(LIVE_FETCH_TIMEOUT_SECONDS, slow_timeout)
    max_attempts = 1 + len(LIVE_FETCH_RETRY_DELAYS)
    attempts = 0
    while True:
        attempts += 1
        try:
            payload = _fetch_live_payload(req, timeout)
            break
        except Exception as exc:
            timed_out = _is_timeout_error(exc)
            # A slow operation that used its full time budget is not tried again.
            if attempts < max_attempts and _is_retryable_fetch_error(exc) and not (timed_out and slow_timeout):
                time.sleep(LIVE_FETCH_RETRY_DELAYS[attempts - 1])
                continue
            return _attach_service_notice(_with_call_notes({
                "marker": _failure_marker("LIVE_FETCH_FAILED"),
                "error": {
                    "code": "LIVE_FETCH_FAILED",
                    "message": "Live G2B request failed. Credential values, authenticated URLs, and upstream bodies are intentionally redacted.",
                    "attempts": attempts,
                    "reason": "timeout" if timed_out else "request_failed",
                },
                "request": preview,
                "privacy": _live_privacy(),
                "next_queries": _next_queries("market_scan"),
            }, op, ignored), svc)
    summary = _summarize_payload(payload, preview)
    summary.update({"service": svc.get("slug", service), "operation": op.get("operation", operation)})
    if attempts > 1:
        summary["attempts"] = attempts
    result_code = str(summary.get("result_code") or "")
    if result_code and result_code not in UPSTREAM_OK_CODES | UPSTREAM_NO_DATA_CODES:
        summary["marker"] = _failure_marker("UPSTREAM_ERROR")
        summary["error"] = {
            "code": "UPSTREAM_ERROR",
            "message": "G2B API returned an error result code; see upstream_result_code/upstream_result_msg.",
            "upstream_result_code": _safe_value(result_code),
            "upstream_result_msg": summary.get("result_msg", ""),
        }
        info = _result_code_info(result_code)
        if info:
            summary["error"]["upstream_error_info"] = info
        if result_code == "07" and op.get("query_windows"):
            summary["error"]["hint"] = "Documented maximum range: " + "; ".join(
                f"{'-'.join(w.get('params', []))} {_window_limit_text(w)}" for w in op["query_windows"]
            )
    elif not result_code and not summary.get("item_count"):
        summary["marker"] = _failure_marker("UNEXPECTED_RESPONSE")
        summary["error"] = {
            "code": "UNEXPECTED_RESPONSE",
            "message": "G2B API response had no result code and no items; treated as a failure rather than zero results.",
        }
    else:
        try:
            if int(summary.get("total_count") or 0) == 0 or int(summary.get("item_count") or 0) == 0:
                summary["marker"] = _failure_marker("ZERO_RESULTS", kind="NOT_FOUND")
        except (TypeError, ValueError):
            pass
    if env_name:
        summary["credential_source"] = env_name
    summary.setdefault("next_queries", _next_queries("market_scan"))
    return _attach_service_notice(_with_call_notes(summary, op, ignored), svc)


def _date_yyyymmddhhmm(value: str, end: bool = False) -> str:
    digits = re.sub(r"\D", "", str(value))
    if len(digits) == 8:
        return digits + ("2359" if end else "0000")
    return digits[:12]


def _date_yyyymmdd(value: str) -> str:
    digits = re.sub(r"\D", "", str(value))
    return digits[:8]


SEARCH_CATEGORIES = {
    "goods": ("Thng", {"goods", "good", "thng", "물품"}),
    "services": ("Servc", {"services", "service", "servc", "용역"}),
    "works": ("Cnstwk", {"works", "work", "construction", "cnstwk", "공사"}),
    "foreign": ("Frgcpt", {"foreign", "frgcpt", "외자"}),
}


def _category_operation_suffix(category: str) -> tuple[str, str]:
    """Return (category, operation suffix); the suffix is empty for an unknown category."""
    normalized = (category or "goods").strip().lower()
    for name, (suffix, aliases) in SEARCH_CATEGORIES.items():
        if normalized in aliases:
            return name, suffix
    return normalized, ""


def _category_error(category: str) -> dict[str, Any]:
    supported = ", ".join(SEARCH_CATEGORIES)
    return {
        "marker": _failure_marker("INVALID_CATEGORY"),
        "error": {"code": "INVALID_CATEGORY", "message": f"category must be one of: {supported}."},
        "input_category": _safe_value(category),
        "privacy": _live_privacy(),
    }


def _date_window_params_for_allowed(allowed: set[str], start_date: str, end_date: str) -> dict[str, Any]:
    params: dict[str, Any] = {}
    if "inqryBgnDt" in allowed:
        params["inqryBgnDt"] = _date_yyyymmddhhmm(start_date)
    if "inqryEndDt" in allowed:
        params["inqryEndDt"] = _date_yyyymmddhhmm(end_date, end=True)
    if "inqryBgnDate" in allowed:
        params["inqryBgnDate"] = _date_yyyymmdd(start_date)
    if "inqryEndDate" in allowed:
        params["inqryEndDate"] = _date_yyyymmdd(end_date)
    return params


def _add_first_supported_keyword(params: dict[str, Any], allowed: set[str], keyword: str, candidates: list[str]) -> str:
    """Put the keyword in the first parameter the operation accepts and return that name."""
    if not keyword:
        return ""
    for candidate in candidates:
        if candidate in allowed:
            params[candidate] = keyword
            return candidate
    return ""


def _search_window_error(start_date: str, end_date: str, max_days: int = MAX_SEARCH_WINDOW_DAYS) -> dict[str, Any] | None:
    """Validate a search window locally so invalid ranges never reach the API."""
    try:
        start = dt.datetime.strptime(_date_yyyymmdd(start_date), "%Y%m%d").date()
        end = dt.datetime.strptime(_date_yyyymmdd(end_date), "%Y%m%d").date()
    except ValueError:
        message = "start_date and end_date are required as YYYYMMDD."
    else:
        if end < start:
            message = "end_date must be on or after start_date."
        elif (end - start).days + 1 > max_days:
            message = (
                f"This G2B search API accepts at most {max_days} calendar days per request "
                "(start and end inclusive, e.g. 20261126-20261202); split longer ranges into several calls."
            )
        else:
            return None
    return {
        "marker": _failure_marker("INVALID_DATE_RANGE"),
        "error": {"code": "INVALID_DATE_RANGE", "message": message, "max_window_days": max_days},
        "start_date": _safe_value(start_date),
        "end_date": _safe_value(end_date),
        "privacy": _live_privacy(),
    }


def _run_search(
    kind: str,
    service: str,
    operation: str,
    keyword_operation: str,
    keyword_candidates: list[str],
    keyword: str,
    start_date: str,
    end_date: str,
    category: str,
    limit: int,
) -> dict[str, Any]:
    """Shared bounded search: validate window, pick operation, call, annotate."""
    normalized, suffix = _category_operation_suffix(category)
    if not suffix:
        return _category_error(category)
    operation = operation.format(suffix=suffix)
    keyword_operation = keyword_operation.format(suffix=suffix)
    if keyword:
        operation = keyword_operation
    op = _find_operation(_find_service(service), operation)
    day_windows = [w for w in op.get("query_windows", []) or [] if w.get("max_days")]
    max_days = min([int(w["max_days"]) for w in day_windows] or [MAX_SEARCH_WINDOW_DAYS])
    window_error = _search_window_error(start_date, end_date, max_days)
    if window_error is not None:
        result = window_error
        result.update({"service": service, "operation": operation})
    else:
        allowed = _operation_param_names(op)
        params: dict[str, Any] = {"inqryDiv": "1", "numOfRows": _coerce_num_rows(limit), "pageNo": 1, "type": "json"}
        params.update(_date_window_params_for_allowed(allowed, start_date, end_date))
        keyword_param = _add_first_supported_keyword(params, allowed, keyword, keyword_candidates)
        result = g2b_call_operation_summary(service, operation, params, num_rows=limit)
        result.setdefault("service", service)
        result.setdefault("operation", operation)
        if keyword_param:
            # e.g. goods and foreign contracts can only be filtered by product class name, not by title.
            result["keyword_param"] = keyword_param
        elif keyword:
            result["keyword_note"] = "No cataloged keyword parameter for this operation; searched by date window only."
    result["category"] = normalized
    return _attach_next_queries(result, kind, keyword, start_date, end_date, normalized)


def g2b_search_bid_notices(keyword: str, start_date: str, end_date: str, category: str = "goods", limit: int = 10) -> dict[str, Any]:
    """Small opt-in live bid notice search over goods/services/works/foreign notices.

    The window may span at most 7 calendar days. A keyword switches to the
    PPSSrch02 search operation, which filters by notice title (bidNtceNm).
    """
    return _run_search(
        "bid_notices",
        "bid_public_info",
        "getBidPblancListInfo{suffix}02",
        "getBidPblancListInfo{suffix}PPSSrch02",
        ["bidNtceNm", "ntceInsttNm", "dminsttNm", "prdctClsfcNoNm"],
        keyword,
        start_date,
        end_date,
        category,
        limit,
    )


def g2b_search_successful_bids(keyword: str = "", start_date: str = "", end_date: str = "", category: str = "goods", limit: int = 10) -> dict[str, Any]:
    """Small opt-in live successful-bid search over goods/services/works/foreign summaries (max 7-day window)."""
    return _run_search(
        "successful_bids",
        "scsbid_info",
        "getScsbidListSttus{suffix}PPSSrch",
        "getScsbidListSttus{suffix}PPSSrch",
        ["bidNtceNm", "ntceInsttNm", "dminsttNm", "prdctClsfcNoNm"],
        keyword,
        start_date,
        end_date,
        category,
        limit,
    )


def g2b_search_contracts(keyword: str = "", start_date: str = "", end_date: str = "", category: str = "goods", limit: int = 10) -> dict[str, Any]:
    """Small opt-in live contract search over goods/services/works/foreign summaries (max 7-day window)."""
    return _run_search(
        "contracts",
        "cntrct_info",
        "getCntrctInfoList{suffix}PPSSrch",
        "getCntrctInfoList{suffix}PPSSrch",
        ["cntrctNm", "cnstwkNm", "prdctClsfcNoNm", "insttNm"],
        keyword,
        start_date,
        end_date,
        category,
        limit,
    )


def _normalize_research_task(task: str) -> str:
    text = str(task or "").strip().lower()
    compact = re.sub(r"[\s_-]+", "", text)
    if compact in {"bidnotices", "notice", "notices", "bids", "bid", "bidnotice"} or re.search(r"공고|입찰|bid|notice", text, re.I):
        return "bid_notices"
    if compact in {"successfulbids", "awards", "award", "scsbid"} or re.search(r"낙찰|award|successful|success", text, re.I):
        return "successful_bids"
    if compact in {"contracts", "contract", "cntrct"} or re.search(r"계약|contract", text, re.I):
        return "contracts"
    if compact in {"marketscan", "scan", "market", "opportunity", "opportunities"} or re.search(r"시장|기회|market|scan|opportunit", text, re.I):
        return "market_scan"
    return ""


def g2b_procurement_research(task: str, query: str = "", start_date: str = "", end_date: str = "", category: str = "goods", limit: int = 5) -> dict[str, Any]:
    """Consolidated procurement research router for notices, awards, contracts, and market scans."""
    normalized_task = _normalize_research_task(task)
    normalized_category, suffix = _category_operation_suffix(category)
    safe_query = _safe_value(query)
    safe_task_input = _safe_value(task)
    safe_start_date = _safe_value(start_date)
    safe_end_date = _safe_value(end_date)
    safe_limit = _coerce_num_rows(limit, default=5)
    if not normalized_task:
        suggestions = ["bid_notices", "successful_bids", "contracts", "market_scan"]
        return {
            "marker": _failure_marker("UNKNOWN_TASK", kind="NOT_FOUND"),
            "error": {"code": "UNKNOWN_TASK", "message": "Supported tasks: bid_notices, successful_bids, contracts, market_scan."},
            "input_task": safe_task_input,
            "suggestions": suggestions,
            "next_queries": [{"task": item, "query": safe_query, "start_date": safe_start_date, "end_date": safe_end_date, "category": _safe_value(normalized_category)} for item in suggestions],
            "privacy": _live_privacy(),
        }
    if normalized_task == "bid_notices":
        result = g2b_search_bid_notices(query, start_date, end_date, normalized_category, safe_limit)
        result["routed_task"] = normalized_task
        return result
    if normalized_task == "successful_bids":
        result = g2b_search_successful_bids(query, start_date, end_date, normalized_category, safe_limit)
        result["routed_task"] = normalized_task
        return result
    if normalized_task == "contracts":
        result = g2b_search_contracts(query, start_date, end_date, normalized_category, safe_limit)
        result["routed_task"] = normalized_task
        return result

    if not suffix:
        return _category_error(category)

    workflow_steps = [
        {"step": 1, "task": "bid_notices", "tool": "g2b_search_bid_notices"},
        {"step": 2, "task": "successful_bids", "tool": "g2b_search_successful_bids"},
        {"step": 3, "task": "contracts", "tool": "g2b_search_contracts"},
    ]
    results = {
        "bid_notices": g2b_search_bid_notices(query, start_date, end_date, normalized_category, safe_limit),
        "successful_bids": g2b_search_successful_bids(query, start_date, end_date, normalized_category, safe_limit),
        "contracts": g2b_search_contracts(query, start_date, end_date, normalized_category, safe_limit),
    }
    first_marker = next((r.get("marker") for r in results.values() if r.get("marker")), "")
    return {
        "task": "market_scan",
        "routed_task": normalized_task,
        "query": safe_query,
        "start_date": safe_start_date,
        "end_date": safe_end_date,
        "category": _safe_value(normalized_category),
        "workflow_steps": workflow_steps,
        "results": results,
        "marker": first_marker,
        "next_queries": _next_queries("market_scan", query, start_date, end_date, normalized_category),
        "privacy": _live_privacy(),
    }


def g2b_list_services() -> dict[str, Any]:
    """List the 18 packaged G2B OpenAPI service summaries."""
    services = [_safe_service_summary(svc) for svc in _services()]
    return {"service_count": len(services), "services": services, "privacy": PUBLIC_SAFE_NOTICE}


def g2b_list_operations(service: str) -> dict[str, Any]:
    """List public-safe operation summaries for one service."""
    svc = _find_service(service)
    operations = [_safe_operation_summary(op) for op in svc.get("operations", []) or []]
    return {"service": _safe_service_summary(svc), "operation_count": len(operations), "operations": operations, "privacy": PUBLIC_SAFE_NOTICE}


def g2b_describe_operation(service: str, operation: str, include_fields: bool = False) -> dict[str, Any]:
    """Describe one operation without exposing credentials or raw rows."""
    svc = _find_service(service)
    op = _find_operation(svc, operation)
    return {"service": _safe_service_summary(svc), "operation": _safe_operation_summary(op, include_fields=include_fields), "privacy": PUBLIC_SAFE_NOTICE}


def g2b_graph_list_entities() -> dict[str, Any]:
    """List ontology/data-graph entities from the packaged dictionary."""
    artifact = load_artifact("entity_dictionary.json")
    entities = artifact.get("entities", {})
    compact = {
        name: {
            "description_ko": info.get("description_ko", ""),
            "candidate_field_count": info.get("candidate_field_count", 0),
        }
        for name, info in entities.items()
    }
    return {"entity_count": len(compact), "entities": compact, "privacy": PUBLIC_SAFE_NOTICE}


def g2b_graph_query_join_map(entity: str = "", source_service: str = "", target_service: str = "") -> dict[str, Any]:
    """Query packaged join-map candidates by entity/source/target."""
    join_map = load_artifact("join_map.json")
    mappings = join_map.get("mappings", [])
    if entity:
        mappings = [m for m in mappings if m.get("entity") == entity]
    if source_service:
        mappings = [m for m in mappings if m.get("source", {}).get("service") == source_service]
    if target_service:
        mappings = [m for m in mappings if m.get("target", {}).get("service") == target_service]
    return {"mapping_count": len(mappings), "mappings": mappings, "thresholds": join_map.get("thresholds", {}), "privacy": PUBLIC_SAFE_NOTICE}


def _relationship_graph() -> dict[str, Any]:
    return load_artifact("relationship_evidence_graph.json")


def g2b_graph_list_relationships(status: str = "", source: str = "", target: str = "") -> dict[str, Any]:
    """List packaged relationship-evidence graph edges."""
    graph = _relationship_graph()
    edges = graph.get("edges", [])
    if status:
        edges = [edge for edge in edges if edge.get("status") == status]
    if source:
        edges = [edge for edge in edges if edge.get("source") == source]
    if target:
        edges = [edge for edge in edges if edge.get("target") == target]
    return {"id": graph.get("id"), "status_values": graph.get("status_values", []), "edge_count": len(edges), "edges": edges, "privacy": graph.get("privacy", PUBLIC_SAFE_NOTICE)}


def g2b_graph_get_edge_evidence(edge_id: str) -> dict[str, Any]:
    """Return one relationship edge and its public-safe evidence."""
    graph = _relationship_graph()
    for edge in graph.get("edges", []):
        if edge.get("id") == edge_id:
            return {"id": graph.get("id"), "edge": edge, "privacy": graph.get("privacy", PUBLIC_SAFE_NOTICE)}
    raise KeyError(f"Unknown relationship edge: {edge_id}")


def g2b_graph_list_unresolved_edges() -> dict[str, Any]:
    """List unresolved/candidate relationship edges that need bounded follow-up."""
    graph = _relationship_graph()
    statuses = {"candidate", "lookup_candidate", "unresolved"}
    edges = [edge for edge in graph.get("edges", []) if edge.get("status") in statuses]
    return {"id": graph.get("id"), "edge_count": len(edges), "edges": edges, "privacy": graph.get("privacy", PUBLIC_SAFE_NOTICE)}


def g2b_dataset_status() -> dict[str, Any]:
    """Return packaged/public-safe dataset status when available.

    The public skeleton may not include live dataset state. In that case return a
    clear not-live marker instead of reading private operator cache.
    """
    path = artifact_dir() / "dataset_status.json"
    if not path.exists():
        return {
            "state": "not_packaged",
            "message": "No dataset_status.json is packaged in this public repo. Live/operator dataset state remains local-only.",
            "required_datasets": ["bid_notices", "successful_bids", "contracts"],
            "privacy": PUBLIC_SAFE_NOTICE,
        }
    data = json.loads(path.read_text(encoding="utf-8"))
    data.setdefault("privacy", PUBLIC_SAFE_NOTICE)
    return data


def g2b_ontology_list_nodes() -> dict[str, Any]:
    ontology = load_artifact("ontology_pack.json")
    nodes = ontology.get("nodes", {})
    return {"node_count": len(nodes), "nodes": nodes, "pack": ontology.get("pack", {}), "privacy": ontology.get("privacy", PUBLIC_SAFE_NOTICE)}


def g2b_ontology_list_edges(source: str = "", target: str = "", relationship: str = "") -> dict[str, Any]:
    ontology = load_artifact("ontology_pack.json")
    edges = ontology.get("edges", [])
    if source:
        edges = [edge for edge in edges if edge.get("source") == source]
    if target:
        edges = [edge for edge in edges if edge.get("target") == target]
    if relationship:
        edges = [edge for edge in edges if edge.get("relationship") == relationship]
    return {"edge_count": len(edges), "edges": edges, "pack": ontology.get("pack", {}), "privacy": ontology.get("privacy", PUBLIC_SAFE_NOTICE)}


def g2b_privacy_boundary() -> dict[str, Any]:
    """Explain what this public MCP server will and will not expose."""
    return {
        **PUBLIC_SAFE_NOTICE,
        "excluded": [
            "API key values and authenticated URLs",
            "raw G2B response rows and operator caches",
            "contacts, phone numbers, emails, addresses, business registration identifiers",
            "exact supplier/award-party operational detail beyond packaged evidence summaries",
            "live backfill or broad collection execution",
        ],
        "included": [
            "service and operation catalog metadata",
            "schema/request/response field summaries",
            "relationship evidence summaries",
            "ontology node/edge summaries",
            "dataset-state marker or public-safe packaged status",
        ],
    }


def _tool_functions() -> list[Callable[..., dict[str, Any]]]:
    return [
        g2b_list_services,
        g2b_list_operations,
        g2b_describe_operation,
        g2b_api_key_setup_instructions,
        g2b_check_api_key,
        g2b_validate_operation_params,
        g2b_build_safe_request_preview,
        g2b_call_operation_summary,
        g2b_procurement_research,
        g2b_search_bid_notices,
        g2b_search_successful_bids,
        g2b_search_contracts,
        g2b_graph_list_entities,
        g2b_graph_query_join_map,
        g2b_graph_list_relationships,
        g2b_graph_get_edge_evidence,
        g2b_graph_list_unresolved_edges,
        g2b_dataset_status,
        g2b_ontology_list_nodes,
        g2b_ontology_list_edges,
        g2b_privacy_boundary,
    ]


def create_mcp_server(
    host: str = "127.0.0.1",
    port: int = 8000,
    stateless_http: bool = True,
    *,
    auth_server_provider: Any = None,
    auth: Any = None,
    transport_security: Any = None,
    tool_wrapper: Callable[[Callable[..., Any]], Callable[..., Any]] | None = None,
):
    """Create a FastMCP server with public-safe G2B tools.

    The keyword-only arguments are used by the hosted (remote) deployment: OAuth provider and
    settings, DNS-rebinding/host settings, and a wrapper applied to every tool (rate limits).
    """
    if FastMCP is None:
        raise RuntimeError("mcp package is not installed; install with `pip install 'g2b-procurement-intelligence[mcp]'`")
    extra: dict[str, Any] = {}
    if auth_server_provider is not None:
        extra["auth_server_provider"] = auth_server_provider
    if auth is not None:
        extra["auth"] = auth
    if transport_security is not None:
        extra["transport_security"] = transport_security
    mcp = FastMCP(
        "g2b-procurement-intelligence",
        instructions="Public-safe G2B procurement catalog, evidence graph, ontology, and dataset status MCP server. Does not expose raw rows or credentials.",
        host=host,
        port=port,
        streamable_http_path="/mcp",
        stateless_http=stateless_http,
        json_response=True,
        **extra,
    )
    for func in _tool_functions():
        mcp.tool()(tool_wrapper(func) if tool_wrapper else func)
    return mcp


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run the public-safe G2B MCP server")
    parser.add_argument("--mode", choices=["stdio", "sse", "streamable-http", "http"], default="stdio")
    parser.add_argument("--host", default=os.environ.get("HOST", "127.0.0.1"))
    parser.add_argument("--port", type=int, default=int(os.environ.get("PORT", "8000")))
    parser.add_argument("--artifact-dir", default=os.environ.get("G2B_ARTIFACT_DIR", ""))
    parser.add_argument("--api-key-env-file", default=os.environ.get("G2B_API_KEY_ENV_FILE", str(DEFAULT_API_KEY_ENV_FILE)), help="Local 0600 env file for user-owned API keys")
    parser.add_argument("--setup-api-key", action="store_true", help="Prompt securely for a user-owned G2B API key and save it to --api-key-env-file")
    parser.add_argument("--enable-live-fetch", action="store_true", help="Opt in to bounded live reads using a user-owned key from environment")
    args = parser.parse_args(argv)
    if args.setup_api_key:
        secret = getpass.getpass("G2B/data.go.kr ServiceKey (input hidden): ")
        result = setup_api_key_env_file(secret, args.api_key_env_file)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    load_env_file(args.api_key_env_file)
    if args.artifact_dir:
        os.environ["G2B_ARTIFACT_DIR"] = args.artifact_dir
    if args.enable_live_fetch:
        os.environ["G2B_ENABLE_LIVE_FETCH"] = "1"
    transport = "streamable-http" if args.mode == "http" else args.mode
    server = create_mcp_server(host=args.host, port=args.port, stateless_http=(transport == "streamable-http"))
    server.run(transport=transport)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
