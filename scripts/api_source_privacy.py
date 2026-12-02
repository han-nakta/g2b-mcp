"""Privacy scrubbing for collected API documentation (docs/api-sources).

Provider documents contain sample values copied from real rows (officer names, phone
numbers, business numbers). The repository data boundary excludes contact, person,
address and business-registration values, so every collector passes its output
through :func:`scrub` before writing:

- response-field sample values and whole sample response bodies are dropped;
- sample values of request fields whose name looks sensitive, or that hold a free-text
  name (``...Nm``: notice titles, organization names), are dropped, and ``xxxNm=`` values
  inside sample URLs are masked;
- any remaining phone/email/business-number-like text is replaced with ``[REDACTED]``.
"""

from __future__ import annotations

import re
from typing import Any

REDACTED = "[REDACTED]"
VALUE_PATTERNS = [
    re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    re.compile(r"(?<!\d)0\d{1,2}[-. ]?\d{3,4}[-. ]?\d{4}(?!\d)"),
    re.compile(r"(?<!\d)\d{3}-\d{2}-\d{5}(?!\d)"),
    re.compile(r"(?:serviceKey|ServiceKey)=(?!인증키|\[)[^&\s'\"<>]+"),
]
NAME_QUERY_VALUE = re.compile(r"\b([A-Za-z]+Nm)=[^&\s'\"<>]+")
SENSITIVE_NAME = re.compile(
    r"(email|mail|tel|phone|fax|mobile|전화|팩스|ofcl|officer|manager|담당|chrg|contact|rprsnt|representative|대표|ceo|"
    r"address|addr|adrs|주소|bizno|bizrno|사업자|empno|corpnm|업체명|bidwinnrnm|prcbdrnm|성명|이름)",
    re.I,
)
# Keys whose values are copied from real responses and are dropped outright.
DROP_KEYS = {"oapiFtreUseExmRsltCn", "sample_response", "example", "examples"}
# Sample-value keys, dropped when the surrounding field is a response field or has a sensitive name.
SAMPLE_KEYS = {"sample", "exmDtaVal"}
FIELD_NAME_KEYS = ("name", "name_ko", "engOapiFtrePritmNm", "oapiFtrePritmNm")


def scrub_text(value: str) -> str:
    for pattern in VALUE_PATTERNS:
        value = pattern.sub(REDACTED, value)
    return NAME_QUERY_VALUE.sub(lambda m: f"{m.group(1)}={REDACTED}", value)


def _is_sensitive_field(obj: dict[str, Any]) -> bool:
    if any(isinstance(obj.get(k), str) and SENSITIVE_NAME.search(obj[k]) for k in FIELD_NAME_KEYS):
        return True
    return any(isinstance(obj.get(k), str) and obj[k].endswith("Nm") for k in ("name", "engOapiFtrePritmNm"))


def scrub(obj: Any, response_context: bool = False) -> Any:
    """Return a scrubbed copy. ``response_context`` marks lists of response fields."""
    if isinstance(obj, dict):
        out: dict[str, Any] = {}
        drop_samples = response_context or _is_sensitive_field(obj)
        for key, value in obj.items():
            if key in DROP_KEYS:
                continue
            if key in SAMPLE_KEYS and drop_samples:
                continue
            child_response = response_context or key in {"response_fields", "selectOapiFtreOtptRslt", "responses"}
            out[key] = scrub(value, child_response)
        return out
    if isinstance(obj, list):
        return [scrub(v, response_context) for v in obj]
    if isinstance(obj, str):
        return scrub_text(obj)
    return obj
