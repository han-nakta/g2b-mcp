#!/usr/bin/env python3
"""Convert a data.g2b.go.kr 오픈API capture into sanitized per-service JSON.

``scripts/collect_g2b_hub.js`` browses 조달데이터허브 > 데이터이용안내 > 오픈API 목록/상세
in a real browser and stores the JSON each screen loads (one ``hub_<oapiSrvcNo>.json``
per service). This script normalizes those captures into
``docs/api-sources/data-g2b-hub/<oapiSrvcNo>.json`` and drops sample response values
(see scripts/api_source_privacy.py).

Several capture directories can be given (for example a repair run that re-collected
services with incomplete operations); for each operation the most complete capture wins.

Usage:
    python3 scripts/convert_g2b_hub_capture.py CAPTURE_DIR [CAPTURE_DIR ...] --out docs/api-sources/data-g2b-hub
"""

from __future__ import annotations

import argparse
import html
import json
import re
from pathlib import Path
from typing import Any

from api_source_privacy import scrub


def _u(value: Any) -> str:
    return html.unescape(html.unescape(str(value or ""))).strip()


def _operation_name(label: str) -> tuple[str, str]:
    match = re.match(r"^(.*)\(([A-Za-z0-9_]+)\)\s*$", label)
    return (match.group(1).strip(), match.group(2)) if match else (label, "")


def _messages(rows: list[dict[str, Any]] | None) -> list[dict[str, str]]:
    return [
        {
            "code": _u(r.get("oapiErrNo")),
            "name": _u(r.get("oapiErrNm")),
            "category": _u(r.get("oapiErrGbn")),
            "description": _u(r.get("oapiErrDscr")),
            "action": _u(r.get("oapiErrPrcsMthdCn")),
        }
        for r in rows or []
    ]


def _completeness(fn: dict[str, Any]) -> int:
    keys = ("info", "selectOapiFtreDmndVrbl", "selectOapiFtreOtptRslt", "selectOapiFtreExmUrl", "selectOapiFtreMsge")
    return sum(fn.get(k) is not None for k in keys)


def convert(capture: dict[str, Any]) -> dict[str, Any]:
    detail = capture.get("detail", {})
    srvc = detail.get("oapiSrvc", {})
    row = capture.get("service_list_row", {})
    files = [
        {"file_name": _u(f.get("orgnlAtchFileNm")), "uploaded": _u(f.get("inptDt"))}
        for f in (capture.get("attachments") or {}).get("dlUntyAtchFileL", []) or []
    ]
    operations = []
    all_messages: list[list[dict[str, str]]] = []
    for fn in capture.get("functions", []):
        info = fn.get("info") or {}
        name_ko, operation = _operation_name(_u(info.get("oapiFtreNm") or fn.get("oapiFtreNm")))
        sample = fn.get("selectOapiFtreExmUrl") or {}
        sample_url = re.sub(r"<[^>]+>", "", _u(sample.get("oapiFtreUseExmUrl"))).replace("REST(URL) :", "").strip()
        messages = _messages(fn.get("selectOapiFtreMsge"))
        all_messages.append(messages)
        operations.append({
            "seq": fn.get("oapiFtreSqno"),
            "operation": operation,
            "name_ko": name_ko or _u(fn.get("oapiFtreNm")),
            "description": _u(info.get("oapiFtreDscr")),
            "daily_traffic_dev": info.get("dayMaxCangPsbltyNocs"),
            "url": _u(info.get("oapiFtreUrl")),
            "request_params": [
                {
                    "name": _u(p.get("engOapiFtrePritmNm")),
                    "name_ko": _u(p.get("oapiFtrePritmNm")),
                    "type": _u(p.get("oapiFtrePritmColTypeCd")),
                    "required": "필수" in _u(p.get("oapiFtrePritmColTypeCd")),
                    "length": p.get("oapiFtrePritmColLngt"),
                    "sample": _u(p.get("exmDtaVal")),
                    "description": _u(p.get("pritmDscr")),
                }
                for p in fn.get("selectOapiFtreDmndVrbl") or []
            ],
            "response_fields": [
                {"name": _u(p.get("engOapiFtrePritmNm")), "name_ko": _u(p.get("oapiFtrePritmNm")), "description": _u(p.get("pritmDscr"))}
                for p in fn.get("selectOapiFtreOtptRslt") or []
            ],
            "sample_request": re.sub(r"ServiceKey=[^&\s]*", "ServiceKey=인증키", sample_url),
            "messages": messages,
            "capture_complete": all(fn.get(k) is not None for k in ("info", "selectOapiFtreDmndVrbl", "selectOapiFtreOtptRslt")),
        })
    shared = all_messages[0] if all_messages and all(m == all_messages[0] for m in all_messages) else None
    if shared is not None:
        for op in operations:
            op.pop("messages")
    return {
        "source": "data.g2b.go.kr 조달데이터허브 > 데이터이용안내 > 오픈API 목록/상세",
        "source_url": "https://data.g2b.go.kr/",
        "oapi_srvc_no": srvc.get("oapiSrvcNo") or row.get("oapiSrvcNo"),
        "service": {
            "name": _u(srvc.get("oapiSrvcNm") or row.get("oapiSrvcNm")),
            "name_en": _u(srvc.get("engOapiSrvcNm")),
            "formats": _u(srvc.get("oapiFileExtnSeNm") or row.get("oapiFileExtnSeNm")),
            "service_type": _u(srvc.get("oapiSrvcMthoNm")),
            "registered": _u(srvc.get("pbldtPrtlRegYmd")),
            "updated": _u(srvc.get("pbldtPrtlUpdtYmd")),
            "approval": {"development": _u(srvc.get("dvlpAprvYn")), "production": _u(srvc.get("operAprvYn"))},
            "business_area": _u(row.get("prcmBsneAreaNm")),
            "stage": _u(row.get("bsneClsfNm")),
            "description": _u(srvc.get("srvcDscr")),
            "reference_docs": files,
        },
        "messages": shared or [],
        "operation_count": len(operations),
        "operations": operations,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("capture_dirs", type=Path, nargs="+")
    parser.add_argument("--out", type=Path, default=Path("docs/api-sources/data-g2b-hub"))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    index = []
    captures: dict[str, dict[str, Any]] = {}
    for capture_dir in args.capture_dirs:
        for path in sorted(capture_dir.glob("hub_*.json")):
            capture = json.loads(path.read_text(encoding="utf-8"))
            key = path.stem
            if key not in captures:
                captures[key] = capture
                continue
            merged = {f["oapiFtreSqno"]: f for f in captures[key]["functions"]}
            for fn in capture["functions"]:
                old = merged.get(fn["oapiFtreSqno"])
                if old is None or _completeness(fn) > _completeness(old):
                    merged[fn["oapiFtreSqno"]] = fn
            captures[key]["functions"] = [merged[k] for k in sorted(merged)]
    for key in sorted(captures):
        record = scrub(convert(captures[key]))
        no = record["oapi_srvc_no"]
        (args.out / f"{no}.json").write_text(json.dumps(record, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        incomplete = [op["operation"] or op["name_ko"] for op in record["operations"] if not op["capture_complete"]]
        index.append({
            "oapi_srvc_no": no,
            "name": record["service"]["name"],
            "updated": record["service"]["updated"],
            "operation_count": record["operation_count"],
            "reference_docs": [d["file_name"] for d in record["service"]["reference_docs"]],
            "incomplete_operations": incomplete,
        })
        print(no, record["service"]["name"], record["operation_count"], "operations", "incomplete:", incomplete)
    (args.out / "index.json").write_text(json.dumps({"source": "data.g2b.go.kr", "services": index}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
