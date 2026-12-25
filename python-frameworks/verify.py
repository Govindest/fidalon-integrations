"""Run every framework using the real library tool/flow/agent APIs.

All network traffic is blocked inside this test process; a remote provider,
telemetry service, or model connection fails rather than leaving the machine.
"""
import importlib
from unittest.mock import patch
from demo import FRAMEWORKS
from common import Provider
from typing import get_args

CASES = {
    "allowed": "REPORTED",
    "denied": "DENIED",
    "approval": "REQUIRES_APPROVAL",
    "check_timeout": "CHECK_UNCERTAIN",
    "provider_timeout": "PROVIDER_UNCERTAIN",
    "report_timeout": "REPORT_UNCERTAIN",
    "overage": "OVERAGE_REPORTED",
    "expired": "EXPIRED",
    "malformed_check": "CHECK_UNCERTAIN",
    "unverified_report": "REPORT_UNVERIFIED",
    "malformed_report": "REPORT_UNCERTAIN",
    "unknown_cost": "PROVIDER_UNCERTAIN",
}


def deny_network(*args, **kwargs):
    raise RuntimeError("Network disabled for this fictional integration smoke test")


def main():
    count = 0
    with patch("socket.socket.connect", deny_network), patch("socket.socket.connect_ex", deny_network), patch("socket.getaddrinfo", deny_network):
        for framework, module in FRAMEWORKS.items():
            run = importlib.import_module(module).run
            for scenario, expected in CASES.items():
                result = run("research-search", scenario, f"fictional-{framework}-{scenario}")
                assert result["status"] == expected, (framework, scenario, result)
                assert result["simulation"] is True
                assert result["paymentExecutionAllowed"] is False
                if scenario in ("denied", "approval", "check_timeout", "expired", "malformed_check"):
                    assert result["provider_invoked"] is False
                if framework == "langgraph":
                    assert result["route"] == ("fictional-report-recorded" if scenario == "allowed" else "stop-and-review")
                count += 1
                print(f"PASS {framework} research-search {scenario}: {expected}", flush=True)
            for provider in get_args(Provider):
                if provider == "research-search":
                    continue
                result = run(provider, "allowed", f"fictional-{framework}-{provider}")
                assert result["status"] == "REPORTED", (framework, provider, result)
                assert result["simulation"] is True
                assert result["paymentExecutionAllowed"] is False
                assert result["provider_invoked"] is True
                count += 1
                print(f"PASS {framework} {provider} allowed: REPORTED", flush=True)
    print(f"PASS all {count} checks; no network, credentials, or model calls.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Do not disable test assertions")
    main()
