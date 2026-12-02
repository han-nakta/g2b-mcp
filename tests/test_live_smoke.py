import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from g2b_mcp import live_smoke


class LiveSmokeTests(unittest.TestCase):
    def test_case_summary_requires_explicit_upstream_ok_code(self):
        ok = live_smoke._case_summary("c", {"result_code": "00", "total_count": 0, "item_count": 0})
        no_data = live_smoke._case_summary("c", {"result_code": "03"})
        missing_code = live_smoke._case_summary("c", {"result_code": "", "marker": "[NOT_FOUND] ZERO_RESULTS"})
        upstream = live_smoke._case_summary(
            "c",
            {"result_code": "07", "error": {"code": "UPSTREAM_ERROR", "upstream_result_code": "07"}},
        )
        self.assertEqual(ok["status"], "pass")
        self.assertEqual(no_data["status"], "pass")
        self.assertEqual(missing_code["status"], "error")
        self.assertEqual(upstream["status"], "error")
        self.assertEqual(upstream["upstream_result_code"], "07")

    def test_days_over_search_window_is_rejected(self):
        argv = ["g2b-live-smoke", "--env-file", "/nonexistent", "--days", "14"]
        with patch.object(sys, "argv", argv), patch("sys.stderr"):
            with self.assertRaises(SystemExit) as ctx:
                live_smoke.main()
        self.assertEqual(ctx.exception.code, 2)

    def test_privacy_scan_includes_secrets_from_process_environment(self):
        with patch.dict(os.environ, {"G2B_SERVICE_KEY": "ENVONLYSECRET"}, clear=False):
            secrets = live_smoke._env_secret_values()
        self.assertEqual(secrets.get("G2B_SERVICE_KEY"), "ENVONLYSECRET")
        scan = live_smoke._privacy_scan('{"x": "ENVONLYSECRET"}', secrets)
        self.assertFalse(scan["passed"])
        self.assertEqual(scan["secret_exact_leak_names"], ["G2B_SERVICE_KEY"])


if __name__ == "__main__":
    unittest.main()
