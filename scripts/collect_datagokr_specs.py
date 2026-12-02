#!/usr/bin/env python3
"""Collect 조달청 OpenAPI documentation published on data.go.kr (공공데이터포털).

For every 조달청 OpenAPI listed on data.go.kr this script saves one JSON file with:

- the detail page's 기본 정보 / 이용 조건 key-value table (관리부서, 수정일, 트래픽 등),
- the service description (including notices such as 조회기간 변경),
- the 참고문서 file names,
- the embedded Swagger 2.0 spec (operations, request parameters, response fields),

plus a shared ``gateway_error_codes.json`` with the portal's gateway error table.

Only public documentation pages are read; no API key is used and nothing is sent
besides plain GET requests for those pages.

Usage:
    python3 scripts/collect_datagokr_specs.py --out docs/api-sources/data-go-kr
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from api_source_privacy import scrub

BASE = "https://www.data.go.kr"
LIST_URL = BASE + "/tcs/dss/selectDataSetList.do"
DETAIL_URL = BASE + "/data/{pk}/openapi.do"
USER_AGENT = "g2b-mcp-doc-collector/1.0"


def fetch(url: str, tries: int = 6) -> str:
    last: Exception | None = None
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=40) as resp:
                return resp.read().decode("utf-8", errors="replace")
        except Exception as exc:  # network resets are common through proxies
            last = exc
            time.sleep(2 + 2 * attempt)
    raise RuntimeError(f"failed to fetch {url}: {last}")


def _text(fragment: str) -> str:
    fragment = re.sub(r"<script.*?</script>", " ", fragment, flags=re.S)
    fragment = re.sub(r"<br\s*/?>", "\n", fragment)
    text = html.unescape(re.sub(r"<[^>]+>", " ", fragment))
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.splitlines()]
    return "\n".join(line for line in lines if line)


def list_services(org: str = "조달청", pages: int = 5) -> list[dict[str, str]]:
    found: dict[str, str] = {}
    for page in range(1, pages + 1):
        query = urllib.parse.urlencode({
            "dType": "API", "keyword": org, "orgFullName": org, "size": 10, "currentPage": page, "sType": "detail",
        })
        body = fetch(LIST_URL + "?" + query)
        rows = re.findall(r'href="/data/(\d+)/openapi\.do"[^>]*>(.*?)</a>', body, re.S)
        if not rows:
            break
        for pk, title in rows:
            found.setdefault(pk, _text(title))
    return [{"public_data_pk": pk, "title": title} for pk, title in found.items()]


def parse_detail(page: str) -> dict[str, Any]:
    info: dict[str, str] = {}
    for key, value in re.findall(r'<strong class="key">(.*?)</strong>\s*<div class="value">(.*?)</div>\s*</li>', page, re.S):
        info[_text(key)] = _text(value)
    info.pop("관리부서 전화번호", None)  # contact value: excluded by the data boundary
    reference_docs = [n for n in (_text(name) for name in re.findall(r'<div class="file-name">(.*?)</div>', page, re.S)) if n and n != "[ ]"]
    swagger: dict[str, Any] | None = None
    match = re.search(r"const swaggerJson = `(.*?)`;", page, re.S)
    if match and match.group(1).strip():
        swagger = json.loads(match.group(1))
    title = re.search(r"<title>(.*?)</title>", page, re.S)
    return {
        "title": _text(title.group(1)).split("|")[0].strip() if title else "",
        "info": info,
        "description": info.get("설명", ""),
        "reference_docs": reference_docs,
        "swagger": swagger,
    }


def parse_gateway_errors(page: str) -> list[dict[str, str]]:
    tables = re.findall(r"<table class=\"tbl col data data_type2\">(.*?)</table>", page, re.S)
    rows: list[dict[str, str]] = []
    for table in tables:
        cap = re.search(r"<caption>(.*?)</caption>", table, re.S)
        caption = _text(cap.group(1)) if cap else ""
        for tr in re.findall(r"<tr>(.*?)</tr>", table, re.S):
            cells = [_text(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
            if len(cells) == 3:
                rows.append({"table": caption, "message": cells[0], "code": cells[1], "description": cells[2]})
    return rows


def summarize_swagger(swagger: dict[str, Any] | None) -> list[dict[str, Any]]:
    if not swagger:
        return []
    ops = []
    for path, methods in (swagger.get("paths") or {}).items():
        shared = methods.get("parameters", []) or []  # Swagger 2.0 path-level parameters
        for method, spec in methods.items():
            if not isinstance(spec, dict):
                continue
            params = [
                {k: p.get(k) for k in ("name", "description", "required", "type", "default") if k in p}
                for p in [*shared, *(spec.get("parameters", []) or [])]
            ]
            item = (((((spec.get("responses") or {}).get("200") or {}).get("schema") or {}).get("properties") or {}).get("body") or {})
            item = ((item.get("properties") or {}).get("items") or {}).get("properties", {}).get("item", {}).get("properties", {})
            ops.append({
                "operation": path.lstrip("/"),
                "method": method.upper(),
                "summary": spec.get("summary", ""),
                "description": spec.get("description", ""),
                "request_params": params,
                "response_fields": [{"name": k, "description": v.get("description", "")} for k, v in item.items()],
            })
    return ops


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=Path("docs/api-sources/data-go-kr"))
    parser.add_argument("--org", default="조달청")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    fetched_at = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    services = list_services(args.org)
    index = []
    gateway_errors: list[dict[str, str]] = []
    for svc in services:
        url = DETAIL_URL.format(pk=svc["public_data_pk"])
        page = fetch(url)
        detail = parse_detail(page)
        if not gateway_errors:
            gateway_errors = parse_gateway_errors(page)
        operations = summarize_swagger(detail["swagger"])
        record = {
            "source": "data.go.kr",
            "source_url": url,
            "fetched_at": fetched_at,
            "public_data_pk": svc["public_data_pk"],
            "title": detail["title"] or svc["title"],
            "endpoint_base": ("https://" + detail["swagger"]["host"] + (detail["swagger"].get("basePath") or "")) if detail["swagger"] else "",
            "info": detail["info"],
            "description": detail["description"],
            "reference_docs": detail["reference_docs"],
            "operation_count": len(operations),
            "operations": operations,
            "swagger": detail["swagger"],
        }
        record = scrub(record)
        (args.out / f"{svc['public_data_pk']}.json").write_text(json.dumps(record, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        index.append({k: record[k] for k in ("public_data_pk", "title", "endpoint_base", "operation_count", "source_url")} | {
            "updated": detail["info"].get("수정일", ""),
            "traffic": detail["info"].get("신청 가능 트래픽", ""),
            "reference_docs": detail["reference_docs"],
        })
        print(svc["public_data_pk"], record["title"], len(operations), "operations")
        time.sleep(0.5)
    (args.out / "gateway_error_codes.json").write_text(json.dumps({"source": "data.go.kr 오픈API 에러코드 안내", "fetched_at": fetched_at, "codes": gateway_errors}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (args.out / "index.json").write_text(json.dumps({"source": "data.go.kr", "org": args.org, "fetched_at": fetched_at, "services": index}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
