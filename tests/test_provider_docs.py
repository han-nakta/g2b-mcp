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
            ("order_plan_sttus", "getOrderPlanSttusListThngPPSSrch", {"orderBgnYm": "202610", "orderEndYm": "202611"}),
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
            ("order_plan_sttus", "getOrderPlanSttusListThng", {"orderBgnYm": "202601", "orderEndYm": "202612"}),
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


if __name__ == "__main__":
    unittest.main()
