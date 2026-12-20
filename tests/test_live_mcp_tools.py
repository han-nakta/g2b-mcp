import json
import os
import sys
import unittest
import urllib.error
import urllib.parse
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from g2b_mcp import server


class _FakeResponse:
    def __init__(self, payload: dict):
        self.payload = json.dumps(payload).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    def read(self, size: int = -1):
        return self.payload if size < 0 else self.payload[:size]


class LiveMcpToolTests(unittest.TestCase):
    def setUp(self):
        self.env = {
            "G2B_ARTIFACT_DIR": str(ROOT / "artifacts"),
            "G2B_ENABLE_LIVE_FETCH": "",
            "G2B_SERVICE_KEY": "",
            "G2B_BID_PUBLIC_INFO_API_KEY": "",
        }
        self.env_patcher = patch.dict(os.environ, self.env, clear=False)
        self.env_patcher.start()
        self.delay_patcher = patch.object(server, "LIVE_FETCH_RETRY_DELAYS", (0.0, 0.0))
        self.delay_patcher.start()

    def tearDown(self):
        self.delay_patcher.stop()
        self.env_patcher.stop()

    def _enable_live(self):
        os.environ["G2B_ENABLE_LIVE_FETCH"] = "1"
        os.environ["G2B_SERVICE_KEY"] = "TOPSECRET"

    def _call_bid_goods(self):
        return server.g2b_call_operation_summary(
            "bid_public_info",
            "getBidPblancListInfoThng02",
            {"inqryDiv": "1", "inqryBgnDt": "202406010000", "inqryEndDt": "202406012359"},
        )

    def test_check_api_key_default_disabled_and_unconfigured_without_exposure(self):
        result = server.g2b_check_api_key()
        self.assertFalse(result["configured"])
        self.assertFalse(result["live_fetch_enabled"])
        self.assertFalse(result["key_exposed"])
        self.assertNotIn("key", result)

    def test_call_operation_disabled_live_returns_structured_error_without_network(self):
        os.environ["G2B_SERVICE_KEY"] = "TOPSECRET"
        with patch("urllib.request.urlopen") as urlopen:
            result = server.g2b_call_operation_summary(
                "bid_public_info",
                "getBidPblancListInfoThng02",
                {"inqryDiv": "1", "inqryBgnDt": "202406010000", "inqryEndDt": "202406012359"},
            )
        self.assertEqual(result["error"]["code"], "LIVE_FETCH_DISABLED")
        self.assertEqual(result["marker"], "[FAILED] LIVE_FETCH_DISABLED")
        self.assertFalse(result["privacy"]["live_fetch_enabled"])
        self.assertNotIn("TOPSECRET", repr(result))
        urlopen.assert_not_called()

    def test_call_operation_enabled_but_missing_key_returns_structured_error(self):
        os.environ["G2B_ENABLE_LIVE_FETCH"] = "1"
        with patch("urllib.request.urlopen") as urlopen:
            result = server.g2b_call_operation_summary(
                "bid_public_info",
                "getBidPblancListInfoThng02",
                {"inqryDiv": "1", "inqryBgnDt": "202406010000", "inqryEndDt": "202406012359"},
            )
        self.assertEqual(result["error"]["code"], "API_KEY_NOT_CONFIGURED")
        self.assertEqual(result["marker"], "[FAILED] API_KEY_NOT_CONFIGURED")
        self.assertFalse(result["privacy"]["key_exposed"])
        urlopen.assert_not_called()

    def test_validate_operation_params_reports_missing_unknown_auth_and_caps(self):
        result = server.g2b_validate_operation_params(
            "bid_public_info",
            "getBidPblancListInfoThng02",
            {"ServiceKey": "SECRET", "bogus": "x", "numOfRows": 500},
        )
        self.assertFalse(result["valid"])
        self.assertEqual(result["marker"], "[FAILED] INVALID_PARAMS")
        self.assertIn("inqryDiv", result["missing_required_non_auth_params"])
        self.assertIn("bogus", result["unknown_params"])
        self.assertEqual(result["auth_param_policy"]["ServiceKey"], "ignored_from_params_use_env")
        self.assertEqual(result["hints"]["numOfRows_max_for_live_summary"], 10)
        self.assertNotIn("SECRET", repr(result))

    def test_safe_request_preview_redacts_env_key_and_never_full_authenticated_url(self):
        os.environ["G2B_SERVICE_KEY"] = "TOPSECRET"
        result = server.g2b_build_safe_request_preview(
            "bid_public_info",
            "getBidPblancListInfoThng02",
            {"ServiceKey": "SHOULD_NOT_APPEAR", "inqryDiv": "1", "numOfRows": 100},
        )
        self.assertTrue(result["credential_configured"])
        self.assertEqual(result["sanitized_params"]["ServiceKey"], "[REDACTED_FROM_ENV]")
        self.assertNotIn("TOPSECRET", repr(result))
        self.assertNotIn("SHOULD_NOT_APPEAR", repr(result))
        self.assertNotIn("url", result)

    def test_mocked_urllib_response_is_summarized_and_sanitized(self):
        os.environ["G2B_ENABLE_LIVE_FETCH"] = "1"
        os.environ["G2B_SERVICE_KEY"] = "TOPSECRET"
        payload = {
            "response": {
                "header": {"resultCode": "00", "resultMsg": "OK"},
                "body": {
                    "totalCount": 1,
                    "items": [
                        {
                            "bidNtceNm": "Laptop purchase",
                            "dminsttNm": "Seoul Office",
                            "ntceInsttOfclNm": "Private Officer",
                            "ntceInsttOfclTelNo": "redacted phone fixture",
                            "ntceInsttOfclEmailAdrs": "redacted email fixture",
                            "opengDt": "202406011200",
                            "bidClseDt": "202406051200",
                            "presmptPrce": "12345678",
                        }
                    ],
                },
            }
        }
        with patch("urllib.request.urlopen", return_value=_FakeResponse(payload)) as urlopen:
            result = server.g2b_call_operation_summary(
                "bid_public_info",
                "getBidPblancListInfoThng02",
                {"inqryDiv": "1", "inqryBgnDt": "202406010000", "inqryEndDt": "202406012359"},
                num_rows=50,
            )
        self.assertEqual(result["result_code"], "00")
        self.assertEqual(result["total_count"], 1)
        self.assertEqual(result["item_count"], 1)
        self.assertIn("bidNtceNm", result["field_names"])
        serialized = repr(result)
        self.assertNotIn("TOPSECRET", serialized)
        self.assertNotIn("redacted phone fixture", serialized)
        self.assertNotIn("redacted email fixture", serialized)
        self.assertNotIn("Private Officer", serialized)
        self.assertLessEqual(result["request"]["sanitized_params"]["numOfRows"], 10)
        self.assertIn("next_queries", result)
        urlopen.assert_called_once()

    def test_notice_and_opening_dates_are_reported_separately(self):
        os.environ["G2B_ENABLE_LIVE_FETCH"] = "1"
        os.environ["G2B_SERVICE_KEY"] = "TOPSECRET"
        notice, opening = {"bidNtceDt": "2026-12-15 09:00:00"}, {"opengDt": "2026-12-22 15:00:00"}
        # The result must not depend on the order in which the API returns the two fields.
        items = [{**notice, **opening}, {**opening, **notice}, opening]
        payload = {"response": {"header": {"resultCode": "00", "resultMsg": "OK"}, "body": {"totalCount": 3, "items": items}}}
        searches = {
            "bid_notices": lambda: server.g2b_search_bid_notices("laptop", "20261214", "20261220"),
            "successful_bids": lambda: server.g2b_search_successful_bids("laptop", "20261214", "20261220"),
        }
        both = {"notice_date": "2026-12-15 09:00:00", "opening_date": "2026-12-22 15:00:00"}
        for name, search in searches.items():
            with self.subTest(search=name), patch("urllib.request.urlopen", return_value=_FakeResponse(payload)):
                result = search()
                self.assertEqual(result["result_code"], "00", result)
                self.assertEqual(result["sanitized_items"], [both, both, {"opening_date": "2026-12-22 15:00:00"}])

    def test_business_division_and_contract_method_are_reported_separately(self):
        division, method = {"bsnsDivNm": "물품"}, {"cntrctCnclsMthdNm": "일반경쟁"}
        both = {"procurement_type": "물품", "contract_method": "일반경쟁"}
        self.assertEqual(server._sanitize_item({**division, **method}), both)
        self.assertEqual(server._sanitize_item({**method, **division}), both)
        self.assertEqual(server._sanitize_item(method), {"contract_method": "일반경쟁"})

    def _payload(self, items, code="00"):
        return {"response": {"header": {"resultCode": code, "resultMsg": "-"}, "body": {"totalCount": len(items), "items": items}}}

    def test_summaries_keep_lookup_identifiers_and_reference_fields_without_names(self):
        item = {
            "bidNtceNo": "R26BK00000001", "dtilPrdctClsfcNo": "4321150701", "prdctClsfcNoNm": "노트북컴퓨터",
            "nobidRsn": "x" * 500, "prcbdrNm": "Private Company", "ceoNm": "Private Person", "bidprcAmt": "23456789",
        }
        safe = server._sanitize_item(item)
        self.assertEqual(safe["bidNtceNo"], "R26BK00000001")
        # A 10-digit product code looks like a business registration number; it must still come back.
        self.assertEqual(safe["dtilPrdctClsfcNo"], "4321150701")
        self.assertEqual(safe["prdctClsfcNoNm"], "노트북컴퓨터")
        self.assertEqual(len(safe["nobidRsn"]), server.MAX_SUMMARY_VALUE_CHARS)
        self.assertNotIn("Private", repr(safe))
        self.assertNotIn("23456789", repr(safe))

    def test_identifier_fields_still_redact_urls_and_the_key(self):
        os.environ["G2B_SERVICE_KEY"] = "TOPSECRET"
        safe = server._sanitize_item({"bidNtceNo": "TOPSECRET", "untyCntrctNo": "https://example.test/x"})
        self.assertNotIn("TOPSECRET", repr(safe))
        self.assertNotIn("example.test", repr(safe))

    def test_no_field_is_both_shown_and_sensitive(self):
        for name in server.SAFE_IDENTIFIER_FIELDS + server.SAFE_REFERENCE_FIELDS:
            self.assertEqual(server._sensitive_categories([name]), {}, name)

    def test_validate_does_not_report_auto_filled_parameters_as_missing(self):
        result = server.g2b_validate_operation_params("bid_public_info", "getBidPblancListInfoThng02", {"inqryDiv": "1"})
        self.assertEqual(result["missing_required_non_auth_params"], [])
        self.assertTrue(result["valid"])

    def test_dropped_parameters_and_call_hints_are_reported(self):
        self._enable_live()
        with patch("urllib.request.urlopen", return_value=_FakeResponse(self._payload([], code="08"))):
            result = server.g2b_call_operation_summary(
                "shopping_mall_prdct_info",
                "getSpcifyPrdlstPrcureInfoList",
                {"inqryDiv": "1", "inqryPrdctDiv": "1", "bogusFilter": "x"},
            )
        self.assertEqual(result["error"]["code"], "UPSTREAM_ERROR")
        self.assertEqual(result["ignored_params"], ["bogusFilter"])
        self.assertIn("prdctClsfcNoNm", result["call_hints"][0])

    def test_slow_operation_gets_a_longer_timeout_and_is_not_retried(self):
        self._enable_live()
        with patch("urllib.request.urlopen", side_effect=TimeoutError()) as urlopen:
            result = server.g2b_call_operation_summary("bid_public_info", "getBidPblancIncntvRgnListInfo02", {"inqryDiv": "1"})
        self.assertEqual(urlopen.call_count, 1)
        self.assertEqual(urlopen.call_args.kwargs["timeout"], 55)
        self.assertEqual(result["error"]["reason"], "timeout")
        self.assertIn("1-day", result["call_hints"][0])

    def test_search_tools_query_foreign_procurement_and_reject_unknown_categories(self):
        self._enable_live()
        searches = (server.g2b_search_bid_notices, server.g2b_search_successful_bids, server.g2b_search_contracts)
        for search in searches:
            with self.subTest(search=search.__name__):
                with patch("urllib.request.urlopen", return_value=_FakeResponse(self._payload([]))):
                    result = search("", "20261214", "20261220", category="외자")
                self.assertEqual(result["category"], "foreign")
                self.assertIn("Frgcpt", result["operation"])
                with patch("urllib.request.urlopen") as urlopen:
                    result = search("", "20261214", "20261220", category="laptops")
                self.assertEqual(result["error"]["code"], "INVALID_CATEGORY")
                urlopen.assert_not_called()
        with patch("urllib.request.urlopen") as urlopen:
            result = server.g2b_procurement_research("market scan", "", "20261214", "20261220", category="laptops")
        self.assertEqual(result["error"]["code"], "INVALID_CATEGORY")
        urlopen.assert_not_called()

    def test_search_reports_which_parameter_the_keyword_filtered(self):
        self._enable_live()
        expected = {"goods": "prdctClsfcNoNm", "services": "cntrctNm", "works": "cnstwkNm", "foreign": "prdctClsfcNoNm"}
        for category, name in expected.items():
            with self.subTest(category=category), patch("urllib.request.urlopen", return_value=_FakeResponse(self._payload([]))):
                result = server.g2b_search_contracts("word", "20261214", "20261220", category=category)
                self.assertEqual(result["keyword_param"], name)

    def test_estimated_price_and_budget_are_reported_as_separate_bands(self):
        item = {"presmptPrce": "5000000", "asignBdgtAmt": "50000000"}
        for ordered in (item, dict(reversed(list(item.items())))):
            self.assertEqual(
                server._sanitize_item(ordered),
                {"estimated_price_band": server._amount_band("5000000"), "budget_band": server._amount_band("50000000")},
            )

    def test_no_operation_returns_two_fields_with_the_same_summary_key(self):
        # Two fields may share a key (cntrctNm / cnstwkNm) only if no response contains both.
        catalog = json.loads((Path(__file__).resolve().parents[1] / "artifacts" / "catalog.json").read_text(encoding="utf-8"))
        checked = 0
        for service in catalog["services"]:
            for operation in service["operations"]:
                names = {field["name"] for field in operation.get("sample_output_fields") or []}
                summary_keys = {**server.SAFE_ITEM_ALIASES, **server.AMOUNT_BAND_FIELDS}
                keys = [key for name, key in summary_keys.items() if name in names]
                checked += bool(keys)
                self.assertEqual(len(keys), len(set(keys)), f"{operation['operation']}: {keys}")
        self.assertGreater(checked, 0)

    def test_contract_search_summarizes_contract_without_company_or_contact_details(self):
        os.environ["G2B_ENABLE_LIVE_FETCH"] = "1"
        os.environ["G2B_SERVICE_KEY"] = "TOPSECRET"
        item = {
            "cntrctNm": "Laptop supply",
            "cntrctInsttNm": "Seoul Office",
            "cntrctCnclsDate": "2026-12-14",
            "cntrctDate": "2026-12-15",
            "bsnsDivNm": "물품",
            "cntrctCnclsMthdNm": "수의계약",
            "thtmCntrctAmt": "23456789",
            "totCntrctAmt": "0",
            "corpList": "[1^Private Company^Private Person]",
            "dminsttList": "[1^Office^Private Officer]",
            "cntrctInsttOfclNm": "Private Officer",
        }
        payload = {"response": {"header": {"resultCode": "00", "resultMsg": "OK"}, "body": {"totalCount": 1, "items": [item]}}}
        with patch("urllib.request.urlopen", return_value=_FakeResponse(payload)):
            result = server.g2b_search_contracts(start_date="20261214", end_date="20261218")
        self.assertEqual(
            result["sanitized_items"],
            [
                {
                    "contract_name": "Laptop supply",
                    "contract_org": "Seoul Office",
                    "contract_date": "2026-12-14",
                    "procurement_type": "물품",
                    "contract_method": "수의계약",
                    "contract_amount_band": "10m_to_100m_krw",
                }
            ],
        )
        self.assertNotIn("Private", repr(result))
        self.assertNotIn("23456789", repr(result))

    def test_construction_contract_name_and_foreign_currency_amount(self):
        self.assertEqual(server._sanitize_item({"cnstwkNm": "Road works"}), {"contract_name": "Road works"})
        won = {"thtmCntrctAmt": "23456789", "thtmCntrctAmtCrncy": "KRW"}
        self.assertEqual(server._sanitize_item(won), {"contract_amount_band": "10m_to_100m_krw"})
        # The bands are in won, so an amount in another currency must not be given one.
        self.assertEqual(server._sanitize_item({**won, "thtmCntrctAmtCrncy": "USD"}), {})

    def test_oversized_live_response_is_rejected_as_fetch_failure(self):
        os.environ["G2B_ENABLE_LIVE_FETCH"] = "1"
        os.environ["G2B_SERVICE_KEY"] = "TOPSECRET"
        response = _FakeResponse({})
        response.payload = b"x" * (server.MAX_LIVE_RESPONSE_BYTES + 1)
        with patch("urllib.request.urlopen", return_value=response):
            result = server.g2b_call_operation_summary(
                "bid_public_info",
                "getBidPblancListInfoThng02",
                {"inqryDiv": "1", "inqryBgnDt": "202406010000", "inqryEndDt": "202406012359"},
                num_rows=5,
            )
        self.assertEqual(result["error"]["code"], "LIVE_FETCH_FAILED")
        self.assertNotIn("TOPSECRET", repr(result))

    def test_successful_response_values_are_redacted_before_output(self):
        os.environ["G2B_ENABLE_LIVE_FETCH"] = "1"
        os.environ["G2B_SERVICE_KEY"] = "TOPSECRET"
        email_fixture = "buyer" + "@" + "example.test"
        phone_fixture = "010" + "-1234-" + "5678"
        payload = {
            "response": {
                "header": {
                    "resultCode": "00",
                    "resultMsg": f"OK https://example.test?ServiceKey=TOPSECRET contact {phone_fixture}",
                },
                "body": {
                    "totalCount": 1,
                    "items": [
                        {
                            "bidNtceNm": f"Laptop purchase contact {phone_fixture} email {email_fixture}",
                            "dminsttNm": "Seoul Office",
                            "bidwinnrAdrs": "Private Address",
                            "fnlSucsfCorpBizrno": "123-45-67890",
                            "opengDt": "202406011200",
                        }
                    ],
                },
            }
        }
        with patch("urllib.request.urlopen", return_value=_FakeResponse(payload)):
            result = server.g2b_call_operation_summary(
                "bid_public_info",
                "getBidPblancListInfoThng02",
                {"inqryDiv": "1", "inqryBgnDt": "202406010000", "inqryEndDt": "202406012359"},
            )
        serialized = repr(result)
        self.assertNotIn("TOPSECRET", serialized)
        self.assertNotIn("ServiceKey=", serialized)
        self.assertNotIn(phone_fixture, serialized)
        self.assertNotIn(email_fixture, serialized)
        self.assertNotIn("Private Address", serialized)
        self.assertNotIn("123-45-67890", serialized)

    def test_live_network_exception_does_not_expose_key_or_authenticated_url(self):
        os.environ["G2B_ENABLE_LIVE_FETCH"] = "1"
        os.environ["G2B_SERVICE_KEY"] = "TOPSECRET"
        with patch("urllib.request.urlopen", side_effect=RuntimeError("boom https://example.test?ServiceKey=TOPSECRET")):
            result = server.g2b_call_operation_summary(
                "bid_public_info",
                "getBidPblancListInfoThng02",
                {"inqryDiv": "1", "inqryBgnDt": "202406010000", "inqryEndDt": "202406012359"},
            )
        self.assertEqual(result["error"]["code"], "LIVE_FETCH_FAILED")
        serialized = repr(result)
        self.assertNotIn("TOPSECRET", serialized)
        self.assertNotIn("ServiceKey=", serialized)
        self.assertNotIn("https://example.test", serialized)

    def test_search_bid_notices_category_mapping_uses_goods_operation(self):
        os.environ["G2B_ENABLE_LIVE_FETCH"] = "1"
        os.environ["G2B_SERVICE_KEY"] = "TOPSECRET"
        payload = {"response": {"header": {"resultCode": "00", "resultMsg": "OK"}, "body": {"totalCount": 0, "items": []}}}
        with patch("urllib.request.urlopen", return_value=_FakeResponse(payload)):
            result = server.g2b_search_bid_notices("", "20240601", "20240602", category="goods", limit=25)
        self.assertEqual(result["service"], "bid_public_info")
        self.assertEqual(result["operation"], "getBidPblancListInfoThng02")
        self.assertEqual(result["category"], "goods")
        self.assertEqual(result["marker"], "[NOT_FOUND] ZERO_RESULTS")
        self.assertIn("next_queries", result)
        self.assertLessEqual(result["request"]["sanitized_params"]["numOfRows"], 10)
        self.assertNotIn("TOPSECRET", repr(result))

    def test_search_successful_bids_and_contracts_are_specialized_safe_tools(self):
        os.environ["G2B_ENABLE_LIVE_FETCH"] = "1"
        os.environ["G2B_SERVICE_KEY"] = "TOPSECRET"
        payload = {
            "response": {
                "header": {"resultCode": "00", "resultMsg": "OK"},
                "body": {
                    "totalCount": 1,
                    "items": [{"bidNtceNm": "Laptop", "dminsttNm": "Seoul Office", "fnlSucsfCorpBizrno": "123-45-67890"}],
                },
            }
        }
        with patch("urllib.request.urlopen", return_value=_FakeResponse(payload)) as urlopen:
            bids = server.g2b_search_successful_bids("laptop", "20240601", "20240602", category="goods", limit=25)
            contracts = server.g2b_search_contracts("laptop", "20240601", "20240602", category="goods", limit=25)
        self.assertEqual(bids["service"], "scsbid_info")
        self.assertEqual(bids["operation"], "getScsbidListSttusThngPPSSrch")
        self.assertEqual(contracts["service"], "cntrct_info")
        self.assertEqual(contracts["operation"], "getCntrctInfoListThngPPSSrch")
        for result in (bids, contracts):
            self.assertEqual(result["category"], "goods")
            self.assertIn("next_queries", result)
            self.assertLessEqual(result["request"]["sanitized_params"]["numOfRows"], 10)
            serialized = repr(result)
            self.assertNotIn("TOPSECRET", serialized)
            self.assertNotIn("123-45-67890", serialized)
        self.assertEqual(urlopen.call_count, 2)

    def test_procurement_research_router_aliases_and_unknown_not_found(self):
        os.environ["G2B_ENABLE_LIVE_FETCH"] = "1"
        os.environ["G2B_SERVICE_KEY"] = "TOPSECRET"
        payload = {"response": {"header": {"resultCode": "00", "resultMsg": "OK"}, "body": {"totalCount": 0, "items": []}}}
        with patch("urllib.request.urlopen", return_value=_FakeResponse(payload)) as urlopen:
            result = server.g2b_procurement_research("입찰 공고 찾아줘", "laptop", "20240601", "20240602")
        self.assertEqual(result["routed_task"], "bid_notices")
        self.assertEqual(result["service"], "bid_public_info")
        self.assertIn("next_queries", result)
        self.assertEqual(urlopen.call_count, 1)

        unknown = server.g2b_procurement_research("totally unrelated task", "laptop")
        self.assertEqual(unknown["marker"], "[NOT_FOUND] UNKNOWN_TASK")
        self.assertIn("market_scan", unknown["suggestions"])

    def test_procurement_research_market_scan_composes_three_safe_results(self):
        os.environ["G2B_ENABLE_LIVE_FETCH"] = "1"
        os.environ["G2B_SERVICE_KEY"] = "TOPSECRET"
        payload = {
            "response": {
                "header": {"resultCode": "00", "resultMsg": "OK"},
                "body": {"totalCount": 1, "items": [{"bidNtceNm": "Laptop", "dminsttNm": "Seoul Office", "fnlSucsfCorpBizrno": "123-45-67890"}]},
            }
        }
        with patch("urllib.request.urlopen", return_value=_FakeResponse(payload)) as urlopen:
            result = server.g2b_procurement_research("market scan", "laptop", "20240601", "20240602", limit=5)
        self.assertEqual(result["routed_task"], "market_scan")
        self.assertEqual([step["task"] for step in result["workflow_steps"]], ["bid_notices", "successful_bids", "contracts"])
        self.assertEqual(set(result["results"]), {"bid_notices", "successful_bids", "contracts"})
        self.assertIn("next_queries", result)
        self.assertTrue(result["privacy"]["no_raw_rows"])
        self.assertNotIn("123-45-67890", repr(result))
        self.assertEqual(urlopen.call_count, 3)

    def test_procurement_research_market_scan_disabled_has_marker_and_no_network(self):
        os.environ["G2B_SERVICE_KEY"] = "TOPSECRET"
        with patch("urllib.request.urlopen") as urlopen:
            result = server.g2b_procurement_research("시장 기회 스캔", "laptop", "20240601", "20240602")
        self.assertEqual(result["routed_task"], "market_scan")
        self.assertEqual(result["marker"], "[FAILED] LIVE_FETCH_DISABLED")
        self.assertEqual(result["results"]["bid_notices"]["marker"], "[FAILED] LIVE_FETCH_DISABLED")
        urlopen.assert_not_called()

    def test_procurement_research_sanitizes_user_controlled_echoes_and_preview_params(self):
        os.environ["G2B_ENABLE_LIVE_FETCH"] = "1"
        os.environ["G2B_SERVICE_KEY"] = "TOPSECRET"
        email_fixture = "buyer" + "@" + "example.test"
        phone_fixture = "010" + "-1234" + "-5678"
        biz_fixture = "123" + "-45" + "-67890"
        sensitive_query = f"{email_fixture} {phone_fixture} {biz_fixture}"
        payload = {"response": {"header": {"resultCode": "00", "resultMsg": "OK"}, "body": {"totalCount": 0, "items": []}}}
        with patch("urllib.request.urlopen", return_value=_FakeResponse(payload)):
            result = server.g2b_procurement_research("market scan", sensitive_query, "20240601", "20240602", limit=2)
        preview = server.g2b_build_safe_request_preview(
            "bid_public_info",
            "getBidPblancListInfoThng02",
            {"inqryDiv": "1", "inqryBgnDt": "202406010000", "inqryEndDt": "202406022359", "bidNtceNm": sensitive_query},
        )
        serialized = repr({"research": result, "preview": preview})
        self.assertNotIn(email_fixture, serialized)
        self.assertNotIn(phone_fixture, serialized)
        self.assertNotIn(biz_fixture, serialized)
        self.assertIn("[REDACTED]", serialized)

    # --- upstream error envelopes -------------------------------------------------

    def test_nkoneps_error_envelope_is_upstream_error_not_zero_results(self):
        self._enable_live()
        payload = {"nkoneps.com.response.ResponseError": {"header": {"resultCode": "07", "resultMsg": "입력범위값 초과 에러"}}}
        with patch("urllib.request.urlopen", return_value=_FakeResponse(payload)):
            result = self._call_bid_goods()
        self.assertEqual(result["marker"], "[FAILED] UPSTREAM_ERROR")
        self.assertEqual(result["error"]["code"], "UPSTREAM_ERROR")
        self.assertEqual(result["error"]["upstream_result_code"], "07")
        self.assertEqual(result["result_code"], "07")
        self.assertEqual(result["result_msg"], "입력범위값 초과 에러")
        self.assertNotIn("TOPSECRET", repr(result))

    def test_gateway_xml_error_envelope_is_upstream_error(self):
        self._enable_live()
        response = _FakeResponse({})
        response.payload = (
            "<OpenAPI_ServiceResponse><cmmMsgHeader><errMsg>SERVICE ERROR</errMsg>"
            "<returnAuthMsg>SERVICE_KEY_IS_NOT_REGISTERED_ERROR</returnAuthMsg>"
            "<returnReasonCode>30</returnReasonCode></cmmMsgHeader></OpenAPI_ServiceResponse>"
        ).encode("utf-8")
        with patch("urllib.request.urlopen", return_value=response):
            result = self._call_bid_goods()
        self.assertEqual(result["error"]["code"], "UPSTREAM_ERROR")
        self.assertEqual(result["error"]["upstream_result_code"], "30")
        self.assertEqual(result["result_msg"], "SERVICE_KEY_IS_NOT_REGISTERED_ERROR")

    def test_response_without_result_code_or_items_is_unexpected(self):
        self._enable_live()
        with patch("urllib.request.urlopen", return_value=_FakeResponse({"something": "else"})):
            result = self._call_bid_goods()
        self.assertEqual(result["marker"], "[FAILED] UNEXPECTED_RESPONSE")
        self.assertEqual(result["error"]["code"], "UNEXPECTED_RESPONSE")

    def test_no_data_code_is_zero_results_without_error(self):
        self._enable_live()
        payload = {"response": {"header": {"resultCode": "03", "resultMsg": "NODATA_ERROR"}, "body": {"totalCount": 0}}}
        with patch("urllib.request.urlopen", return_value=_FakeResponse(payload)):
            result = self._call_bid_goods()
        self.assertEqual(result["marker"], "[NOT_FOUND] ZERO_RESULTS")
        self.assertNotIn("error", result)

    # --- retries ------------------------------------------------------------------

    def test_transient_network_error_is_retried(self):
        self._enable_live()
        payload = {"response": {"header": {"resultCode": "00", "resultMsg": "OK"}, "body": {"totalCount": 1, "items": [{"bidNtceNm": "Laptop"}]}}}
        side_effect = [ConnectionResetError("reset"), urllib.error.URLError("timeout"), _FakeResponse(payload)]
        with patch("urllib.request.urlopen", side_effect=side_effect) as urlopen:
            result = self._call_bid_goods()
        self.assertEqual(urlopen.call_count, 3)
        self.assertEqual(result["result_code"], "00")
        self.assertEqual(result["attempts"], 3)
        self.assertNotIn("error", result)

    def test_retries_are_bounded_and_failure_reports_attempts(self):
        self._enable_live()
        with patch("urllib.request.urlopen", side_effect=ConnectionResetError("reset ServiceKey=TOPSECRET")) as urlopen:
            result = self._call_bid_goods()
        self.assertEqual(urlopen.call_count, 1 + len(server.LIVE_FETCH_RETRY_DELAYS))
        self.assertEqual(result["error"]["code"], "LIVE_FETCH_FAILED")
        self.assertEqual(result["error"]["attempts"], 3)
        self.assertNotIn("TOPSECRET", repr(result))

    def test_client_http_error_and_non_network_errors_are_not_retried(self):
        self._enable_live()
        http_400 = urllib.error.HTTPError("https://example.test", 400, "Bad Request", {}, None)  # type: ignore[arg-type]
        for error in (http_400, RuntimeError("boom")):
            with patch("urllib.request.urlopen", side_effect=error) as urlopen:
                result = self._call_bid_goods()
            self.assertEqual(urlopen.call_count, 1)
            self.assertEqual(result["error"]["code"], "LIVE_FETCH_FAILED")

    def test_server_http_error_is_retried(self):
        self._enable_live()
        http_503 = urllib.error.HTTPError("https://example.test", 503, "Unavailable", {}, None)  # type: ignore[arg-type]
        payload = {"response": {"header": {"resultCode": "00", "resultMsg": "OK"}, "body": {"totalCount": 0, "items": []}}}
        with patch("urllib.request.urlopen", side_effect=[http_503, _FakeResponse(payload)]) as urlopen:
            result = self._call_bid_goods()
        self.assertEqual(urlopen.call_count, 2)
        self.assertEqual(result["result_code"], "00")

    # --- search date window -------------------------------------------------------

    def test_search_window_over_seven_days_is_rejected_without_network(self):
        self._enable_live()
        searches = (server.g2b_search_bid_notices, server.g2b_search_successful_bids, server.g2b_search_contracts)
        with patch("urllib.request.urlopen") as urlopen:
            for search in searches:
                result = search("", "20261125", "20261202", "goods", 5)
                self.assertEqual(result["marker"], "[FAILED] INVALID_DATE_RANGE")
                self.assertEqual(result["error"]["max_window_days"], 7)
                self.assertIn("next_queries", result)
            reversed_window = server.g2b_search_bid_notices("", "20261202", "20261201")
            missing_dates = server.g2b_search_contracts("", "", "")
        urlopen.assert_not_called()
        self.assertEqual(reversed_window["error"]["code"], "INVALID_DATE_RANGE")
        self.assertEqual(missing_dates["error"]["code"], "INVALID_DATE_RANGE")

    def test_search_window_of_exactly_seven_days_is_sent(self):
        self._enable_live()
        payload = {"response": {"header": {"resultCode": "00", "resultMsg": "OK"}, "body": {"totalCount": 0, "items": []}}}
        with patch("urllib.request.urlopen", return_value=_FakeResponse(payload)) as urlopen:
            result = server.g2b_search_contracts("", "20261126", "20261202", "goods", 5)
        urlopen.assert_called_once()
        self.assertNotIn("error", result)
        params = result["request"]["sanitized_params"]
        self.assertEqual((params["inqryBgnDate"], params["inqryEndDate"]), ("20261126", "20261202"))

    # --- keyword filtering --------------------------------------------------------

    def test_bid_notice_keyword_uses_pps_search_operation_and_sends_title_filter(self):
        self._enable_live()
        payload = {"response": {"header": {"resultCode": "00", "resultMsg": "OK"}, "body": {"totalCount": 0, "items": []}}}
        for category, operation in (
            ("goods", "getBidPblancListInfoThngPPSSrch02"),
            ("services", "getBidPblancListInfoServcPPSSrch02"),
            ("works", "getBidPblancListInfoCnstwkPPSSrch02"),
        ):
            with patch("urllib.request.urlopen", return_value=_FakeResponse(payload)) as urlopen:
                result = server.g2b_search_bid_notices("노트북", "20261126", "20261202", category, 5)
            request = urlopen.call_args.args[0]
            query = urllib.parse.parse_qs(urllib.parse.urlsplit(request.full_url).query)
            self.assertEqual(result["operation"], operation)
            self.assertTrue(request.full_url.split("?")[0].endswith("/" + operation))
            self.assertEqual(query["bidNtceNm"], ["노트북"])
            self.assertEqual(result["request"]["sanitized_params"]["bidNtceNm"], "노트북")
            self.assertNotIn("keyword_note", result)

    def test_successful_bid_and_contract_keywords_are_sent(self):
        self._enable_live()
        payload = {"response": {"header": {"resultCode": "00", "resultMsg": "OK"}, "body": {"totalCount": 0, "items": []}}}
        cases = (
            (server.g2b_search_successful_bids, "goods", "bidNtceNm"),
            (server.g2b_search_contracts, "goods", "prdctClsfcNoNm"),
            (server.g2b_search_contracts, "services", "cntrctNm"),
            (server.g2b_search_contracts, "works", "cnstwkNm"),
        )
        for search, category, param in cases:
            with patch("urllib.request.urlopen", return_value=_FakeResponse(payload)) as urlopen:
                result = search("노트북", "20261126", "20261202", category, 5)
            query = urllib.parse.parse_qs(urllib.parse.urlsplit(urlopen.call_args.args[0].full_url).query)
            self.assertEqual(query[param], ["노트북"], (search.__name__, category))
            self.assertNotIn("keyword_note", result)


if __name__ == "__main__":
    unittest.main()
