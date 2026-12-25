"""One offline resource example harness, using the public Fidalon 0.2.1 client.

The SDK builds real request payloads; the fixture replaces transport, not
authorization logic. There is no live provider path, local ledger, pricing
lookup, settlement, or private financial engine.
"""
from __future__ import annotations

import argparse
import json
from typing import Any, Callable

from fidalon import Fidalon, FidalonError

from cases import CASES, ResourceCase

SCENARIOS = (
    "allowed", "denied", "approval", "check_timeout", "provider_timeout",
    "report_timeout", "overage", "expired", "malformed_check", "unverified_report",
    "malformed_report", "unknown_cost",
)


class FixtureClient(Fidalon):
    """Scripted responses, following the installed SDK's own offline-demo pattern."""

    def __init__(self, case: ResourceCase, scenario: str):
        super().__init__("http://127.0.0.1", "sbk_fixture", "fictional-workspace", "fictional-agent")
        self.case = case
        self.scenario = scenario
        self.calls: list[tuple[str, dict]] = []

    def _request(self, method: str, path: str, payload=None):
        # No HTTP request is made. Do not change this to forward requests.
        if method != "POST" or not isinstance(payload, dict):
            raise AssertionError("fixture accepts only SDK POST objects")
        self.calls.append((path, payload.copy()))
        if path == "/api/spend/check":
            if self.scenario == "check_timeout":
                raise FidalonError("fictional check timeout", 0)
            decision = {"denied": "DENIED", "approval": "REQUIRES_APPROVAL",
                        "expired": "EXPIRED", "malformed_check": "UNKNOWN"}.get(
                        self.scenario, "ALLOWED")
            result = {"decision": decision, "checkId": "fixture-" + payload["idempotencyKey"],
                      "authorizedMaxCents": payload["amountCents"]}
        elif path == "/api/spend/report":
            if self.scenario == "report_timeout":
                raise FidalonError("fictional report timeout", 0)
            result = {
                "decision": "REPORTED" if self.scenario != "malformed_report" else "UNKNOWN",
                "checkId": payload["checkId"],
                "report": {"outcome": payload["outcome"], "paidMicros": payload["paidMicros"],
                           "verified": self.scenario != "unverified_report"},
            }
        else:
            raise AssertionError("unexpected SDK path")
        # The SDK uses this marker in its own offline example. The fixture
        # explicitly asserts simulation and no payment execution below as well.
        self._mark_simulation(result)
        return result


def _mock_resource(case: ResourceCase, scenario: str) -> dict:
    """Return fixture output, never import vendor SDKs or perform network calls."""
    if scenario == "provider_timeout":
        raise TimeoutError("fictional response lost; do not assume zero cost")
    observed = case.observed_micros
    if scenario == "overage":
        observed = case.estimate_cents * 10_000 + 1
    if scenario == "unknown_cost":
        observed = None
    return {"fictional": True, "units": case.units, "observed_micros": observed,
            "reference": f"fictional-{case.provider}-observation"}


def _simulation_response(value: Any) -> bool:
    """A non-simulation response is outside this example's scope; stop."""
    return (isinstance(value, dict) and value.get("simulation") is True
            and value.get("paymentExecutionAllowed") is False)


def _run_case(case: ResourceCase, scenario: str, request_id: str, client: FixtureClient,
              operation: Callable[[], dict]) -> dict:
    result = {
        "provider": case.provider, "request_id": request_id, "scenario": scenario,
        "simulation": True, "paymentExecutionAllowed": False, "provider_invoked": False,
        "check_id": None, "estimated_cents": case.estimate_cents,
        "observed_micros": None, "report_attempted": False,
        "operation": case.operation,
    }
    def finish(status: str, note: str):
        result.update(status=status, note=note, sdk_paths=[path for path, _ in client.calls])
        return result

    try:
        check = client.check_spend(case.estimate_cents, case.merchant, case.purpose,
                                  idempotency_key=request_id,
                                  metadata={"example": "fictional-resource"})
    except (FidalonError, ValueError, TimeoutError):
        return finish("CHECK_UNCERTAIN", "No known authorization; stop and preserve request ID.")
    if not _simulation_response(check) or not isinstance(check.get("checkId"), str) or not check["checkId"]:
        return finish("CHECK_UNCERTAIN", "Missing simulation/check identity; stop.")
    result["check_id"] = check["checkId"]
    if check.get("decision") in {"DENIED", "REQUIRES_APPROVAL", "EXPIRED"}:
        return finish(check["decision"], "No mock operation or expense report; approval is not assumed.")
    if check.get("decision") != "ALLOWED" or check.get("authorizedMaxCents") != case.estimate_cents:
        return finish("CHECK_UNCERTAIN", "Unexpected decision or authorization bound; stop.")

    result["provider_invoked"] = True  # only the local fixture closure is invoked
    try:
        observation = operation()
    except (TimeoutError, OSError, ValueError):
        return finish("PROVIDER_UNCERTAIN", "Outcome unknown. Do not auto-retry or fabricate a failed/canceled report.")
    if not isinstance(observation, dict) or observation.get("fictional") is not True:
        return finish("PROVIDER_UNCERTAIN", "Missing fictional observation; retain check.")
    cost = observation.get("observed_micros")
    reference = observation.get("reference")
    if type(cost) is not int or cost < 0 or not isinstance(reference, str) or not reference:
        return finish("PROVIDER_UNCERTAIN", "Actual cost or reference unknown; do not report zero.")
    result["observed_micros"] = cost
    result["report_attempted"] = True
    try:
        report = client.report_spend(check["checkId"], "paid", paid_micros=cost, reference=reference)
    except (FidalonError, ValueError, TimeoutError):
        return finish("REPORT_UNCERTAIN", "Keep observed evidence and check ID; do not execute again.")
    if not (_simulation_response(report) and report.get("decision") == "REPORTED"
            and report.get("checkId") == check["checkId"]
            and isinstance(report.get("report"), dict)
            and report["report"].get("outcome") == "paid"
            and report["report"].get("paidMicros") == cost):
        return finish("REPORT_UNCERTAIN", "Missing matching report acknowledgement; preserve observation.")
    # A report can be an unverified claim, not final release of budget.
    if report["report"].get("verified") is not True:
        return finish("REPORT_UNVERIFIED", "Recorded fictional claim, not proof or release of funds.")
    if cost > case.estimate_cents * 10_000:
        return finish("OVERAGE_REPORTED", "Fictional observed cost exceeded the estimate; escalate, do not hide the discrepancy.")
    return finish("REPORTED", "Fictional observed USD expense reported. No payment made.")


def run_demo(provider: str, scenario: str = "allowed", request_id: str = "fictional-demo") -> dict:
    """Runnable, deterministic teaching example. All arguments are fictional."""
    if provider not in CASES or scenario not in SCENARIOS:
        raise ValueError("unknown provider or scenario")
    if not isinstance(request_id, str) or not request_id or len(request_id) > 100:
        raise ValueError("request_id must be 1 to 100 characters")
    case = CASES[provider]
    client = FixtureClient(case, scenario)
    return _run_case(case, scenario, request_id, client, lambda: _mock_resource(case, scenario))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provider", choices=sorted(CASES) + ["all"])
    parser.add_argument("--scenario", default="allowed", choices=SCENARIOS)
    args = parser.parse_args()
    names = sorted(CASES) if args.provider == "all" else [args.provider]
    print(json.dumps([run_demo(name, args.scenario, f"demo-{name}-{args.scenario}") for name in names],
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
