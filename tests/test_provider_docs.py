"""Catalog facts taken from the provider documentation (docs/api-sources) and their use in live tools."""

import json
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

import datetime as dt

import apply_api_sources_to_catalog as apply_sources
from api_source_privacy import REDACTED, scrub
from g2b_mcp import server

CATALOG = json.loads((ROOT / "artifacts" / "catalog.json").read_text(encoding="utf-8"))
OK_PAYLOAD = {"response": {"header": {"resultCode": "00", "resultMsg": "OK"}, "body": {"totalCount": 0, "items": []}}}


class _FakeResponse:
    def __init__(self, payload: dict):
        self.payload = json.dumps(payload).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def read(self, size: int = -1):
        return self.payload


def _op(slug: str, name: str) -> dict:
    svc = next(s for s in CATALOG["services"] if s["slug"] == slug)
    return next(o for o in svc["operations"] if o["operation"] == name)


class CatalogProviderDocsTests(unittest.TestCase):
    def test_every_service_links_its_provider_documents(self):
        for svc in CATALOG["services"]:
            with self.subTest(service=svc["slug"]):
                docs = svc["provider_docs"]
                self.assertTrue(docs["data_go_kr"]["url"].startswith("https://www.data.go.kr/data/"))
                self.assertTrue(docs["reference_doc"]["file_name"].endswith(".docx"))
                for path in docs["local_copies"].values():
                    if path:
                        self.assertTrue((ROOT / path).exists(), path)
                self.assertIn(svc["availability"], {"available", "suspended"})

    def test_query_windows_reference_real_request_params(self):
        for svc in CATALOG["services"]:
            for op in svc["operations"]:
                names = {p.get("name") for p in op.get("request_params", [])}
                for window in op.get("query_windows", []):
                    with self.subTest(operation=op["operation"], params=window["params"]):
                        self.assertTrue(set(window["params"]) <= names)
                        self.assertTrue(window.get("max_days") or window.get("max_months"))
                        self.assertTrue(window["source"])

    def test_notice_based_windows(self):
        self.assertEqual(_op("bid_public_info", "getBidPblancListInfoThngPPSSrch02")["query_windows"][0]["max_days"], 7)
        self.assertEqual(_op("cntrct_info", "getCntrctInfoListThngPPSSrch")["query_windows"][0]["max_days"], 7)
        self.assertEqual(_op("prvt_bid_ntce", "getPrvtBidPblancListInfoThng")["query_windows"][0]["max_days"], 7)
        self.assertEqual(_op("pub_data_opn_std", "getDataSetOpnStdCntrctInfo")["query_windows"][0]["max_days"], 1)
        stat = next(s for s in CATALOG["services"] if s["slug"] == "pub_prcrmnt_stat_info")
        self.assertEqual(stat["availability"], "suspended")

    def test_live_probe_results_applied(self):
        probe = json.loads((ROOT / "docs" / "api-sources" / "live-window-probe.json").read_text(encoding="utf-8"))
        stamp = probe["probed_at"]
        searched = _op("bid_public_info", "getBidPblancListInfoThngPPSSrch02")["query_windows"][0]
        self.assertEqual((searched["max_days"], searched["verified_live"]), (7, stamp))
        order = _op("order_plan_sttus", "getOrderPlanSttusListThngPPSSrch")["query_windows"]
        self.assertTrue(all(w.get("verified_live") == stamp for w in order))
        # documented 7 days, live 1 day: live value wins, documented value kept
        opn_bid = _op("pub_data_opn_std", "getDataSetOpnStdBidPblancInfo")["query_windows"][0]
        self.assertEqual((opn_bid["max_days"], opn_bid["documented_max_days"]), (1, 7))
        self.assertTrue(opn_bid["source"].startswith("live probe"))
        # no documented limit, live 07 at 367 days: new window
        new = _op("hrcsp_ssstndrd_info", "getPublicPrcureThngInfoThng")["query_windows"][0]
        self.assertEqual(new["max_days"], 366)
        self.assertTrue(new["source"].startswith("live probe"))
        # suspended service: probe recorded for reference only
        self.assertNotIn("query_windows", _op("pub_prcrmnt_stat_info", "getRgnLmtSttus"))
        self.assertTrue(any(e["service"] == "pub_prcrmnt_stat_info" for e in probe["results"]))

    def test_live_probe_file_holds_codes_only(self):
        text = (ROOT / "docs" / "api-sources" / "live-window-probe.json").read_text(encoding="utf-8")
        self.assertNotRegex(text, r"(?i)servicekey|https?://")
        for entry in json.loads(text)["results"]:
            for result in entry["results"].values():
                self.assertLessEqual(set(result), {"code", "total"})

    def test_collected_sources_contain_no_contact_values(self):
        pattern = r"(?<!\d)0\d{1,2}[-. ]?\d{3,4}[-. ]?\d{4}(?!\d)"
        for path in (ROOT / "docs" / "api-sources").rglob("*.json"):
            with self.subTest(path=path.name):
                self.assertNotRegex(path.read_text(encoding="utf-8"), pattern)

    def test_scrub_drops_response_samples_and_sensitive_request_samples(self):
        data = {
            "request_params": [
                {"name": "inqryBgnDt", "sample": "202611260000"},
                {"name": "ofclTelNo", "name_ko": "담당자전화번호", "sample": "x"},
            ],
            "response_fields": [{"name": "dminsttNm", "sample": "Seoul"}],
            "note": "call " + "02" + "-1234-" + "5678",
        }
        out = scrub(data)
        self.assertEqual(out["request_params"][0]["sample"], "202611260000")
        self.assertNotIn("sample", out["request_params"][1])
        self.assertNotIn("sample", out["response_fields"][0])
        self.assertEqual(out["note"], f"call {REDACTED}")


def _probe_entry(unit: str, codes: dict[int, str], op: str = "getX", pair=("inqryBgnDt", "inqryEndDt")) -> dict:
    ok = [k for k, v in codes.items() if v in {"00", "03"}]
    bad = [k for k, v in codes.items() if v == "07"]
    return {
        "service": "svc", "operation": op, "pair": list(pair), "unit": unit,
        "results": {str(k): {"code": v, "total": 0} for k, v in codes.items()},
        "max_ok": max(ok) if ok else None, "min_rejected": min(bad) if bad else None,
        "other_codes": sorted({v for v in codes.values() if v not in {"00", "03", "07"}}),
    }


class LiveProbeMergeTests(unittest.TestCase):
    DAY = dt.date(2026, 12, 8)

    def _window(self, **limit) -> dict:
        return {"params": ["inqryBgnDt", "inqryEndDt"], "unit": "day", "source": "doc", **limit}

    def test_verdicts(self):
        seven = self._window(max_days=7)
        self.assertEqual(apply_sources.live_verdict(_probe_entry("day", {7: "00", 8: "07"}), seven, self.DAY)["status"], "match")
        verdict = apply_sources.live_verdict(_probe_entry("day", {7: "07", 1: "00", 2: "07"}), seven, self.DAY)
        self.assertEqual((verdict["status"], verdict["live_max"]), ("mismatch", 1))
        month = self._window(max_months=1)
        codes = {7: "00", 8: "00", 31: "00", 32: "07"}
        self.assertEqual(apply_sources.live_verdict(_probe_entry("day", codes), month, self.DAY)["status"], "match")
        self.assertEqual(apply_sources.live_verdict(_probe_entry("day", {7: "08", 1: "08"}), seven, self.DAY)["status"], "undetermined")
        no_limit = {7: "00", 8: "00", 31: "00", 32: "00", 366: "00", 367: "00"}
        self.assertEqual(apply_sources.live_verdict(_probe_entry("day", no_limit), None, self.DAY)["status"], "no_limit_seen")
        year = {7: "00", 8: "00", 31: "00", 32: "00", 366: "00", 367: "07"}
        self.assertEqual(apply_sources.live_verdict(_probe_entry("day", year), None, self.DAY)["status"], "new")
        self.assertEqual(apply_sources.live_verdict(_probe_entry("day", no_limit), self._window(max_months=36), self.DAY)["status"],
                         "limit_not_reached")
        # YYYYMM pairs: "최대 12개월" is a month difference, so 13 inclusive months pass and 14 fail
        year_ym = {"params": ["orderBgnYm", "orderEndYm"], "unit": "month", "max_months": 12, "source": "doc"}
        months = _probe_entry("month", {1: "00", 2: "00", 12: "00", 13: "00", 14: "07"}, pair=("orderBgnYm", "orderEndYm"))
        self.assertEqual(apply_sources.live_verdict(months, year_ym, self.DAY)["status"], "match")

    def test_apply_live_marks_replaces_and_adds_windows(self):
        svc = {"slug": "svc", "availability": "available"}
        op = {"operation": "getX"}
        probe = {("svc", "getX", "inqryBgnDt"): _probe_entry("day", {7: "07", 1: "00", 2: "07"})}
        out = apply_sources.apply_live(svc, op, [self._window(max_days=7)], probe, self.DAY)
        self.assertEqual(out[0]["max_days"], 1)
        self.assertEqual(out[0]["documented_max_days"], 7)
        self.assertEqual(out[0]["verified_live"], "2026-12-08")
        self.assertIn("live probe", out[0]["source"])
        probe = {("svc", "getX", "inqryBgnDt"): _probe_entry("day", {7: "00", 8: "00", 31: "00", 32: "00", 366: "00", 367: "07"})}
        out = apply_sources.apply_live(svc, op, [], probe, self.DAY)
        self.assertEqual(out, [{"params": ["inqryBgnDt", "inqryEndDt"], "unit": "day", "max_days": 366,
                                "source": "live probe 2026-12-08: 7일 00, 8일 00, 31일 00, 32일 00, 366일 00, 367일 07",
                                "verified_live": "2026-12-08"}])
        gap = {("svc", "getX", "inqryBgnDt"): _probe_entry("day", {7: "00", 8: "00", 31: "00", 32: "00", 366: "NET_ERR", 367: "07"})}
        out = apply_sources.apply_live(svc, op, [], gap, self.DAY)
        self.assertEqual(out[0]["max_days"], 366)  # upper bound: never block a range the API might accept
        self.assertIn("정확한 최대값 미확인", out[0]["source"])
        suspended = {"slug": "svc", "availability": "suspended"}
        self.assertEqual(apply_sources.apply_live(suspended, op, [], probe, self.DAY), [])


class LiveWindowValidationTests(unittest.TestCase):
    def setUp(self):
        patcher = patch.dict(os.environ, {
            "G2B_ARTIFACT_DIR": str(ROOT / "artifacts"),
            "G2B_ENABLE_LIVE_FETCH": "1",
            "G2B_SERVICE_KEY": "TOPSECRET",
        })
        patcher.start()
        self.addCleanup(patcher.stop)
        delay = patch.object(server, "LIVE_FETCH_RETRY_DELAYS", (0.0, 0.0))
        delay.start()
        self.addCleanup(delay.stop)

    def test_generic_call_rejects_range_over_documented_window_without_network(self):
        cases = [
            ("cntrct_info", "getCntrctInfoListThng", {"inqryDiv": "1", "inqryBgnDt": "202611250000", "inqryEndDt": "202612022359"}),
            ("order_plan_sttus", "getOrderPlanSttusListThngPPSSrch", {"orderBgnYm": "202610", "orderEndYm": "202612"}),
            ("order_plan_sttus", "getOrderPlanSttusListThng", {"orderBgnYm": "202511", "orderEndYm": "202612"}),
            ("pub_data_opn_std", "getDataSetOpnStdCntrctInfo", {"cntrctCnclsBgnDate": "20261201", "cntrctCnclsEndDate": "20261202"}),
            ("thng_list_info", "getLsfgdNdPrdlstChghstlnfoSttus02", {"inqryBgnDt": "202611010000", "inqryEndDt": "202612022359"}),
        ]
        with patch("urllib.request.urlopen") as urlopen:
            for service, operation, params in cases:
                with self.subTest(operation=operation):
                    result = server.g2b_call_operation_summary(service, operation, params)
                    self.assertEqual(result["marker"], "[FAILED] INVALID_DATE_RANGE")
                    self.assertTrue(result["error"]["limit_source"])
        urlopen.assert_not_called()

    def test_generic_call_allows_range_within_documented_window(self):
        cases = [
            ("cntrct_info", "getCntrctInfoListThng", {"inqryDiv": "1", "inqryBgnDt": "202611260000", "inqryEndDt": "202612022359"}),
            ("order_plan_sttus", "getOrderPlanSttusListThng", {"orderBgnYm": "202512", "orderEndYm": "202612"}),
            ("order_plan_sttus", "getOrderPlanSttusListThngPPSSrch", {"orderBgnYm": "202611", "orderEndYm": "202612"}),
            ("thng_list_info", "getLsfgdNdPrdlstChghstlnfoSttus02", {"inqryBgnDt": "202611010000", "inqryEndDt": "202612012359"}),
        ]
        for service, operation, params in cases:
            with self.subTest(operation=operation):
                with patch("urllib.request.urlopen", return_value=_FakeResponse(OK_PAYLOAD)) as urlopen:
                    result = server.g2b_call_operation_summary(service, operation, params)
                urlopen.assert_called_once()
                self.assertNotIn("error", result)

    def test_upstream_range_error_explains_code_and_documented_window(self):
        payload = {"nkoneps.com.response.ResponseError": {"header": {"resultCode": "07", "resultMsg": "입력범위값 초과 에러"}}}
        with patch("urllib.request.urlopen", return_value=_FakeResponse(payload)):
            result = server.g2b_call_operation_summary("bid_public_info", "getBidPblancListInfoThng02", {"inqryDiv": "1"})
        error = result["error"]
        self.assertEqual(error["upstream_result_code"], "07")
        self.assertIn("입력범위값", error["upstream_error_info"]["name"])
        self.assertIn("7 calendar day", error["hint"])

    def test_suspended_service_results_carry_provider_notice(self):
        with patch("urllib.request.urlopen", return_value=_FakeResponse(OK_PAYLOAD)):
            result = server.g2b_call_operation_summary(
                "pub_prcrmnt_stat_info", "getTotlPubPrcrmntSttus", {"srchBssYear": "2025"}
            )
        self.assertEqual(result["service_availability"], "suspended")
        self.assertIn("중단", result["service_notice"])

    def test_catalog_tools_expose_provider_facts(self):
        services = {s["slug"]: s for s in server.g2b_list_services()["services"]}
        self.assertEqual(services["pub_prcrmnt_stat_info"]["availability"], "suspended")
        self.assertTrue(services["bid_public_info"]["provider_docs"]["data_go_kr_url"])
        described = server.g2b_describe_operation("cntrct_info", "getCntrctInfoListThngPPSSrch")
        self.assertEqual(described["operation"]["query_windows"][0]["max_days"], 7)


class CallFactsTests(unittest.TestCase):
    def test_call_fact_tables_name_real_operations_and_match_the_catalog(self):
        ops = {o["operation"]: o for s in CATALOG["services"] for o in s["operations"]}
        for table in (apply_sources.CALL_HINTS, apply_sources.SLOW_OPERATIONS, apply_sources.NOT_ACTUALLY_REQUIRED):
            self.assertEqual(sorted(set(table) - set(ops)), [])
        for name, hint in apply_sources.CALL_HINTS.items():
            self.assertEqual(ops[name]["call_hints"], [hint], name)
        for name, seconds in apply_sources.SLOW_OPERATIONS.items():
            self.assertEqual(ops[name]["fetch_timeout_seconds"], seconds, name)
        for name, params in apply_sources.NOT_ACTUALLY_REQUIRED.items():
            flags = {p["name"]: p.get("required") for p in ops[name]["request_params"]}
            self.assertEqual([p for p in params if flags[p]], [], name)

    def test_page_parameter_is_spelled_as_the_api_reads_it(self):
        for service in CATALOG["services"]:
            for operation in service["operations"]:
                self.assertNotIn("PageNo", [p["name"] for p in operation["request_params"]], operation["operation"])


class ApiReferenceDocsTests(unittest.TestCase):
    def test_every_service_and_operation_is_documented(self):
        for svc in CATALOG["services"]:
            path = ROOT / "docs" / "api-reference" / f"{svc['slug']}.md"
            with self.subTest(service=svc["slug"]):
                text = path.read_text(encoding="utf-8")
                for op in svc["operations"]:
                    self.assertIn(f"### `{op['operation']}`", text)

    def test_reference_docs_are_up_to_date_with_generator(self):
        import generate_api_reference as gen

        for svc in CATALOG["services"][:3]:
            path = ROOT / "docs" / "api-reference" / f"{svc['slug']}.md"
            self.assertEqual(path.read_text(encoding="utf-8"), gen.service_document(svc), svc["slug"])

    def test_remark_marks_summary_fields_and_embedded_person_lists(self):
        import generate_api_reference as gen

        self.assertIn("title", gen.field_remark("bidNtceNm", ""))
        self.assertIn("estimated_price_band", gen.field_remark("presmptPrce", ""))
        self.assertIn("민감", gen.field_remark("cntrctInsttOfclTelNo", ""))
        self.assertIn("민감", gen.field_remark("corpList", "업체목록 [순번^업체명^대표자명^사업자등록번호]"))
        self.assertEqual(gen.field_remark("cntrctPrd", "계약기간"), "")


if __name__ == "__main__":
    unittest.main()
