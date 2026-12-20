#!/usr/bin/env python3
"""Generate per-service API reference markdown (docs/api-reference/<slug>.md).

Merges ``artifacts/catalog.json`` (what the MCP uses) with the parsed provider reference
documents (docs/api-sources/reference-docs) so each operation lists its request
parameters, response fields, query window and live-check status in one place.

Sample values are never written (they come from real rows). Response fields whose
names match the MCP's sensitive-field patterns are flagged; the MCP never returns them.

Usage:
    python3 scripts/generate_api_reference.py [--out docs/api-reference]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from g2b_mcp.server import (  # noqa: E402
    AMOUNT_BAND_FIELDS,
    SAFE_IDENTIFIER_FIELDS,
    SAFE_ITEM_ALIASES,
    SAFE_REFERENCE_FIELDS,
    SENSITIVE_FIELD_PATTERNS,
)

CATALOG = ROOT / "artifacts" / "catalog.json"
REFERENCE_DIR = ROOT / "docs" / "api-sources" / "reference-docs"
SENSITIVE_LABELS = {
    "contact_or_email": "이메일",
    "contact_or_phone": "전화/팩스",
    "officer_or_contact_person": "담당자",
    "representative_person": "대표자",
    "address": "주소",
    "business_registration_identifier": "사업자/등록번호",
}


def cell(value: Any, limit: int = 400) -> str:
    text = re.sub(r"\s+", " ", str(value if value is not None else "").replace("\r", "")).strip()
    text = text.replace("|", "\\|")
    return text if len(text) <= limit else text[: limit - 1] + "…"


def sensitive_labels(name: str) -> list[str]:
    return [SENSITIVE_LABELS[key] for key, pattern in SENSITIVE_FIELD_PATTERNS.items() if pattern.search(name)]


# Free-text descriptions of composite fields that embed person/company details.
EMBEDDED_PERSON_TEXT = re.compile(r"담당자성명|담당자명|대표자명|사업자등록번호|전화번호|팩스번호|담당자")


def field_remark(name: str, description: str) -> str:
    notes = []
    if name in SAFE_ITEM_ALIASES:
        notes.append(f"MCP 요약 노출(`{SAFE_ITEM_ALIASES[name]}`)")
    elif name in AMOUNT_BAND_FIELDS:
        notes.append(f"MCP 요약 노출(`{AMOUNT_BAND_FIELDS[name]}`, 금액대만)")
    elif name in SAFE_IDENTIFIER_FIELDS or name in SAFE_REFERENCE_FIELDS:
        notes.append(f"MCP 요약 노출(`{name}`)")
    labels = sensitive_labels(name)
    if labels:
        notes.append("민감: " + "/".join(labels))
    elif "^" in description and EMBEDDED_PERSON_TEXT.search(description):
        notes.append("민감: 목록 안에 담당자/대표자/연락처 포함")
    return "; ".join(notes)


def heading_anchor(operation: str, name_ko: str) -> str:
    """GitHub anchor of the heading "### `operation` — name" (punctuation dropped, spaces to hyphens)."""
    slug = re.sub(r"[^0-9a-z가-힣\s-]", "", name_ko.lower())
    return operation.lower() + "--" + re.sub(r"\s", "-", slug)


def window_text(window: dict[str, Any]) -> str:
    size = f"{window['max_days']}일" if window.get("max_days") else f"{window.get('max_months')}개월"
    note = "" if not window.get("verified_live") else " (실측 확인)"
    if window.get("documented_max_days") or window.get("documented_max_months"):
        doc = window.get("documented_max_days")
        doc_text = f"{doc}일" if doc else f"{window.get('documented_max_months')}개월"
        note += f" — 문서값 {doc_text}와 다름"
    return f"`{window['params'][0]}`~`{window['params'][1]}` 최대 {size}{note}"


def load_reference(public_data_pk: str) -> dict[str, dict[str, Any]]:
    path = REFERENCE_DIR / f"{public_data_pk}.json"
    if not path.exists():
        return {}
    ops: dict[str, dict[str, Any]] = {}
    for op in json.loads(path.read_text(encoding="utf-8")).get("operations", []):
        name = op.get("operation", "")
        ops[name] = op
        ops.setdefault(name + "02", op)  # 입찰공고 reference doc omits the 02 suffix
    return ops


def merge_request_params(op: dict[str, Any], ref_op: dict[str, Any] | None) -> list[dict[str, Any]]:
    ref = {p["name"].lower(): p for p in (ref_op or {}).get("request_params", [])}
    rows = []
    for param in op.get("request_params", []) or []:
        name = param.get("name", "")
        extra = ref.get(name.lower(), {})
        description = param.get("description") or ""
        if len(extra.get("description", "")) > len(description):
            description = extra["description"]
        rows.append({
            "name": name,
            "name_ko": param.get("name_ko") or extra.get("name_ko", ""),
            "required": bool(param.get("required")),
            "size": extra.get("size") or param.get("length") or "",
            "description": description,
        })
    return rows


def merge_response_fields(op: dict[str, Any], ref_op: dict[str, Any] | None) -> list[dict[str, Any]]:
    ref = {p["name"].lower(): p for p in (ref_op or {}).get("response_fields", [])}
    rows = []
    for field in op.get("sample_output_fields", []) or []:
        name = field.get("name", "") if isinstance(field, dict) else str(field)
        extra = ref.get(name.lower(), {})
        description = (field.get("description") if isinstance(field, dict) else "") or extra.get("description", "")
        rows.append({
            "name": name,
            "name_ko": (field.get("name_ko") if isinstance(field, dict) else "") or extra.get("name_ko", ""),
            "size": (field.get("length") if isinstance(field, dict) else "") or extra.get("size", ""),
            "required": (field.get("occurrence") == "1") if isinstance(field, dict) and field.get("occurrence") in {"0", "1"} else extra.get("required", False),
            "description": description,
        })
    return rows


def live_check_text(op: dict[str, Any]) -> str:
    check = op.get("live_response_check") or {}
    result = check.get("result", "")
    labels = {
        "exact_match_no_extra_fields": "응답 필드가 카탈로그와 일치",
        "fields_added_from_live": "실제 응답에서 필드 추가",
        "not_verified": "실응답 미확인 (조회 결과 0건)",
    }
    if not result:
        return "미확인"
    return f"{labels.get(result, result)} ({check.get('date', '')})"


def operation_section(op: dict[str, Any], ref_op: dict[str, Any] | None) -> list[str]:
    requests = merge_request_params(op, ref_op)
    responses = merge_response_fields(op, ref_op)
    lines = [
        f"### `{op['operation']}` — {op.get('name_ko', '')}",
        "",
        f"- 호출 주소: `{op.get('endpoint', '')}`",
    ]
    if ref_op and ref_op.get("description"):
        lines.append(f"- 설명: {cell(ref_op['description'], 700)}")
    windows = op.get("query_windows", [])
    lines.append("- 조회기간 제한: " + ("; ".join(window_text(w) for w in windows) if windows else "확인된 제한 없음"))
    traffic = [f"일일 {op['daily_traffic_limit']:,}회"] if isinstance(op.get("daily_traffic_limit"), int) else []
    if ref_op and ref_op.get("max_tps"):
        traffic.append(f"초당 최대 {ref_op['max_tps']}")
    if traffic:
        lines.append("- 트래픽: " + ", ".join(traffic))
    if op.get("default_params"):
        lines.append("- 기본 파라미터: " + ", ".join(f"`{k}={v}`" for k, v in op["default_params"].items()))
    lines.append(f"- 실응답 확인: {live_check_text(op)}")
    if op.get("notes"):
        lines.append(f"- 참고: {cell(op['notes'], 500)}")
    for hint in op.get("call_hints", []):
        lines.append(f"- 호출 조건: {cell(hint, 500)}")
    lines += ["", "**요청변수**", "", "| 이름 | 국문명 | 필수 | 크기 | 설명 |", "|---|---|---|---|---|"]
    for row in requests:
        if row["name"].lower() == "servicekey":
            row["description"] = "공공데이터포털에서 발급받은 인증키 (MCP는 환경변수에서만 읽음)"
        lines.append(f"| `{row['name']}` | {cell(row['name_ko'])} | {'필수' if row['required'] else '선택'} | {cell(row['size'])} | {cell(row['description'])} |")
    lines += ["", f"**응답항목** ({len(responses)}개)", "", "| 이름 | 국문명 | 크기 | 설명 | 비고 |", "|---|---|---|---|---|"]
    for row in responses:
        lines.append(
            f"| `{row['name']}` | {cell(row['name_ko'])} | {cell(row['size'])} | {cell(row['description'])} | "
            f"{field_remark(row['name'], row['description'])} |"
        )
    lines.append("")
    return lines


def service_document(svc: dict[str, Any]) -> str:
    docs = svc.get("provider_docs", {})
    portal = docs.get("data_go_kr", {})
    ref_pk = portal.get("public_data_pk", "")
    ref_ops = load_reference(ref_pk) if ref_pk else {}
    ref_doc = docs.get("reference_doc", {})
    revision = ref_doc.get("latest_revision") or {}
    lines = [
        f"# {svc['name_ko']} (`{svc['slug']}`)",
        "",
        "`scripts/generate_api_reference.py`로 생성한 문서입니다. 직접 수정하지 마세요.",
        "",
        f"- 서비스 번호: {svc.get('service_no', '')} · 엔드포인트: `{svc['base_url']}`",
        f"- 오퍼레이션 {len(svc['operations'])}개 · 형식 {'/'.join(svc.get('formats', []))} · 방식 {svc.get('method', 'GET')} · 상태 {svc.get('availability', '')}",
        f"- 업무 구분: {svc.get('business_area', '')} · 단계: {svc.get('stage', '')}",
        f"- 승인: 개발 {svc.get('approval', {}).get('development', '')} / 운영 {svc.get('approval', {}).get('production', '')}",
    ]
    if portal:
        lines.append(f"- 공공데이터포털: [{ref_pk}]({portal.get('url', '')}) · 수정일 {portal.get('updated', '')}")
    if ref_doc.get("file_name"):
        lines.append(f"- 참고문서: {ref_doc['file_name']}" + (f" (최근 개정 {revision.get('version', '')} {revision.get('date', '')} {revision.get('change_type', '')})" if revision else ""))
    hub = docs.get("data_g2b_hub", {})
    if hub:
        lines.append(f"- 조달데이터허브: 서비스번호 {hub.get('oapi_srvc_no', '')} · 갱신일자 {hub.get('updated', '')}")
    lines.append(f"- 인증키: 환경변수 `G2B_SERVICE_KEY` (또는 `{svc.get('api_key_env', '')}`)")
    for notice in svc.get("provider_notices", []):
        lines.append(f"- 공지: {cell(notice, 600)}")
    extra = svc.get("documented_operations_not_in_catalog", [])
    if extra:
        lines.append("- 문서에는 있으나 승인 목록(카탈로그)에 없는 오퍼레이션: " + ", ".join(f"`{name}`" for name in extra))
    lines += ["", "## 오퍼레이션 목록", "", "| 오퍼레이션 | 이름 | 조회기간 | 요청변수 | 응답항목 |", "|---|---|---|---|---|"]
    for op in svc["operations"]:
        windows = op.get("query_windows", [])
        window = "; ".join(f"{w['max_days']}일" if w.get("max_days") else f"{w.get('max_months')}개월" for w in windows) or "-"
        anchor = heading_anchor(op["operation"], op.get("name_ko", ""))
        lines.append(
            f"| [`{op['operation']}`](#{anchor}) | {cell(op.get('name_ko', ''))} | {window} | "
            f"{len(op.get('request_params', []))} | {len(op.get('sample_output_fields', []))} |"
        )
    lines += ["", "## 오퍼레이션 상세", ""]
    for op in svc["operations"]:
        lines += operation_section(op, ref_ops.get(op["operation"]))
    return "\n".join(lines).rstrip() + "\n"


def index_document(catalog: dict[str, Any]) -> str:
    lines = [
        "# 조달청 OpenAPI 서비스별 레퍼런스",
        "",
        "서비스마다 오퍼레이션별 요청변수, 응답항목, 조회기간 제한, 실응답 확인 여부를 정리했습니다.",
        "`scripts/generate_api_reference.py`가 `artifacts/catalog.json`과 `docs/api-sources/`에서 생성합니다.",
        "",
        "| 서비스 | 슬러그 | 오퍼레이션 | 상태 |",
        "|---|---|---|---|",
    ]
    for svc in catalog["services"]:
        lines.append(f"| [{svc['name_ko']}]({svc['slug']}.md) | `{svc['slug']}` | {len(svc['operations'])} | {svc.get('availability', '')} |")
    lines += [
        "",
        "## 읽는 방법",
        "",
        "- **필수/선택**: 카탈로그의 필수 표시입니다. 제공기관 문서는 조건부 필수 항목(예: `inqryDiv` 값에 따라 날짜 필수)을 선택으로 표기하므로 설명 열을 함께 확인하세요.",
        "- **조회기간 제한**: 요청 한 번에 허용되는 최대 범위입니다. `실측 확인`은 2026-12-08 실호출로 확인한 값입니다.",
        "- **비고 열**: MCP 라이브 도구는 요약에 쓰는 소수의 필드(공고명, 기관명, 일자, 계약방법, 금액대)만 내보내고 나머지 응답항목은 모두 제외합니다. `MCP 요약 노출`은 그 필드를, `민감`은 담당자·연락처·주소·사업자번호 등이 담긴 항목을 표시합니다.",
        "- 실제 응답 샘플 값은 개인정보가 섞여 있어 싣지 않았습니다.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=ROOT / "docs" / "api-reference")
    args = parser.parse_args()
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    args.out.mkdir(parents=True, exist_ok=True)
    for svc in catalog["services"]:
        (args.out / f"{svc['slug']}.md").write_text(service_document(svc), encoding="utf-8")
    (args.out / "README.md").write_text(index_document(catalog), encoding="utf-8")
    print(f"wrote {len(catalog['services'])} service documents to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
