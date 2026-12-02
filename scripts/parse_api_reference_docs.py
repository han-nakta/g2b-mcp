#!/usr/bin/env python3
"""Parse 조달청 "OpenAPI참고자료" .docx guides into structured JSON.

The guides are the 참고문서 attached to each 조달청 OpenAPI on data.go.kr (the same
files are attached on data.g2b.go.kr 오픈API 상세). Each guide has a revision
history table, a service information table, an operation list, and for every
operation an information table, a request table, a response table and a sample.

Usage (requires python-docx):
    python3 scripts/parse_api_reference_docs.py DOCX_DIR --out docs/api-sources/reference-docs

DOCX files are expected to be named ``<data.go.kr publicDataPk>__<anything>``.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

import docx  # type: ignore[import-not-found]

from api_source_privacy import scrub

LIMIT_PATTERN = re.compile(r"최대\s*(\d+)\s*(일|개월|달|년|주)")


def _rows(table: Any) -> list[list[str]]:
    rows: list[list[str]] = []
    for row in table.rows:
        cells: list[str] = []
        prev = None
        for cell in row.cells:
            if cell._tc is prev:  # merged cells repeat; keep the first
                continue
            prev = cell._tc
            cells.append(re.sub(r"[ \t]+", " ", cell.text).strip())
        rows.append(cells)
    return rows


def _clean(value: str) -> str:
    return re.sub(r"\s+", " ", value.replace("[", "").replace("]", "")).strip()


def _field_rows(rows: list[list[str]]) -> list[dict[str, Any]]:
    fields = []
    for cells in rows[1:]:
        if len(cells) < 6 or not cells[0]:
            continue
        description = cells[5]
        field: dict[str, Any] = {
            "name": cells[0],
            "name_ko": cells[1],
            "size": cells[2],
            "required": cells[3] == "1",
            "sample": cells[4],
            "description": description,
        }
        limits = [f"{n}{unit}" for n, unit in LIMIT_PATTERN.findall(description)]
        if limits:
            field["range_limits"] = sorted(set(limits))
        fields.append(field)
    return fields


def parse(path: Path) -> dict[str, Any]:
    document = docx.Document(str(path))
    result: dict[str, Any] = {"revision_history": [], "service": {}, "operation_list": [], "operations": []}
    current: dict[str, Any] | None = None
    for table in document.tables:
        rows = _rows(table)
        if not rows or not rows[0]:
            continue
        head = rows[0][0]
        if head.startswith("버") and len(rows[0]) >= 4 and "변경" in rows[0][1]:
            result["revision_history"] = [
                {"version": r[0], "date": r[1], "change_type": r[2], "reason": r[3]} for r in rows[1:] if len(r) >= 4 and any(r)
            ]
        elif head == "서비스 정보" or (head.startswith("서비스") and not result["service"] and len(rows) > 5):
            for r in rows:
                if len(r) >= 3:
                    result["service"][f"{r[0]} / {r[1]}"] = r[2] if len(r) == 3 else " | ".join(r[2:])
        elif head == "일련번호" and len(rows[0]) >= 4:
            result["operation_list"] = [
                {"no": r[0], "operation": r[2], "name_ko": r[3]} for r in rows[1:] if len(r) >= 4 and r[2]
            ]
        elif head == "오퍼레이션 정보":
            info: dict[str, str] = {}
            for r in rows:
                pairs = r[1:]
                for i in range(0, len(pairs) - 1, 2):
                    info[pairs[i]] = pairs[i + 1]
            current = {
                "no": info.get("오퍼레이션 번호", ""),
                "operation": info.get("오퍼레이션명(영문)", ""),
                "name_ko": info.get("오퍼레이션명(국문)", ""),
                "type": info.get("오퍼레이션 유형", ""),
                "description": info.get("오퍼레이션 설명", ""),
                "max_message_size": _clean(info.get("최대 메시지 사이즈", "")),
                "avg_response_time": _clean(info.get("평균 응답 시간", "")),
                "max_tps": _clean(info.get("초당 최대 트랜잭션", "")),
                "request_params": [],
                "response_fields": [],
                "sample_request": "",
            }
            result["operations"].append(current)
        elif head == "항목명(영문)" and current is not None:
            key = "request_params" if not current["request_params"] else "response_fields"
            if key == "response_fields" and current["response_fields"]:
                current["response_fields"].extend(_field_rows(rows))
            else:
                current[key] = _field_rows(rows)
        elif head.startswith("REST") and current is not None and len(rows) > 1:
            current["sample_request"] = re.sub(r"ServiceKey=[^&\s]+", "ServiceKey=인증키", rows[1][0])
    for op in result["operations"]:
        limits = sorted({lim for p in op["request_params"] for lim in p.get("range_limits", [])})
        if limits:
            op["request_range_limits"] = limits
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("docx_dir", type=Path)
    parser.add_argument("--out", type=Path, default=Path("docs/api-sources/reference-docs"))
    parser.add_argument("--index", type=Path, default=Path("docs/api-sources/data-go-kr/index.json"))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    names = {}
    if args.index.exists():
        for svc in json.loads(args.index.read_text(encoding="utf-8"))["services"]:
            names[svc["public_data_pk"]] = svc.get("reference_docs", [])
    for path in sorted(args.docx_dir.iterdir()):
        pk = path.name.split("__")[0]
        parsed = parse(path)
        record = scrub({
            "source": "data.go.kr 참고문서 (조달청 OpenAPI참고자료)",
            "public_data_pk": pk,
            "file_name": next((n for n in names.get(pk, []) if n.endswith(".docx")), path.name),
            **parsed,
        })
        (args.out / f"{pk}.json").write_text(json.dumps(record, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(pk, record["file_name"], len(parsed["operations"]), "operations")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
