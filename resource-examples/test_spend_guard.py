from unittest import TestCase, main
from unittest.mock import patch
from spend_guard import CASES, SCENARIOS, FixtureClient, run_demo, _run_case, _mock_resource


EXPECTED = {
    "allowed": ("REPORTED", True, 2),
    "denied": ("DENIED", False, 1),
    "approval": ("REQUIRES_APPROVAL", False, 1),
    "check_timeout": ("CHECK_UNCERTAIN", False, 1),
    "provider_timeout": ("PROVIDER_UNCERTAIN", True, 1),
    "report_timeout": ("REPORT_UNCERTAIN", True, 2),
    "overage": ("OVERAGE_REPORTED", True, 2),
    "expired": ("EXPIRED", False, 1),
    "malformed_check": ("CHECK_UNCERTAIN", False, 1),
    "unverified_report": ("REPORT_UNVERIFIED", True, 2),
    "malformed_report": ("REPORT_UNCERTAIN", True, 2),
    "unknown_cost": ("PROVIDER_UNCERTAIN", True, 1),
}


class TestGuard(TestCase):
    def test_all_providers_and_scenarios_without_network(self):
        # Abort if any fixture attempts to create a socket/HTTP opener.
        with patch("socket.socket", side_effect=AssertionError("network forbidden")), \
             patch("urllib.request.build_opener", side_effect=AssertionError("HTTP forbidden")):
            for provider in CASES:
                for scenario in SCENARIOS:
                    with self.subTest(provider=provider, scenario=scenario):
                        result = run_demo(provider, scenario, request_id=f"{provider}-{scenario}")
                        status, invoked, count = EXPECTED[scenario]
                        self.assertEqual(result["status"], status)
                        self.assertIs(result["simulation"], True)
                        self.assertIs(result["paymentExecutionAllowed"], False)
                        self.assertIs(result["provider_invoked"], invoked)
                        self.assertEqual(len(result["sdk_paths"]), count)
                        self.assertLessEqual(result["sdk_paths"].count("/api/spend/report"), 1)
                        self.assertEqual(result["report_attempted"], count == 2)

    def test_subcent_reporting_and_distinct_units(self):
        case = CASES["model-inference"]
        client = FixtureClient(case, "allowed")
        result = _run_case(case, "allowed", "test-subcent", client,
                           lambda: _mock_resource(case, "allowed"))
        self.assertEqual(result["status"], "REPORTED")
        check, report = client.calls
        self.assertEqual(check[1]["amountCents"], 1)
        self.assertEqual(check[1]["idempotencyKey"], "test-subcent")
        self.assertEqual(report[1]["checkId"], result["check_id"])
        self.assertEqual(report[1]["paidMicros"], 625)
        self.assertNotIn("paidCents", report[1])

    def test_refused_operation_never_invoked(self):
        case = CASES["research-search"]
        for scenario in ("denied", "approval", "expired", "check_timeout", "malformed_check"):
            client = FixtureClient(case, scenario)
            with patch("spend_guard._mock_resource", side_effect=AssertionError("not authorized")):
                result = _run_case(case, scenario, "test-refused", client,
                                   lambda: _mock_resource(case, scenario))
                self.assertFalse(result["provider_invoked"])

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            run_demo("unknown")
        with self.assertRaises(ValueError):
            run_demo("research-search", "unknown")
        with self.assertRaises(ValueError):
            run_demo("compute-job", request_id="")


if __name__ == "__main__":
    main()
