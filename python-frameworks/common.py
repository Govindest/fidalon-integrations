"""Shared fictional provider adapter. No model or provider APIs."""
from pathlib import Path
import sys
import os
from typing import Literal

# These examples produce fictional data locally. Disable framework telemetry.
os.environ["LANGSMITH_TRACING"] = "false"
os.environ["LANGCHAIN_TRACING_V2"] = "false"
os.environ["CREWAI_DISABLE_TELEMETRY"] = "true"
os.environ["CREWAI_DISABLE_TRACKING"] = "true"
os.environ["CREWAI_TRACING_ENABLED"] = "false"
os.environ["OTEL_SDK_DISABLED"] = "true"

# Import the repository's single shared spending-control example.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "resource-examples"))
from spend_guard import run_demo

Provider = Literal["research-search", "compute-job", "model-inference", "actor-run", "browser-session", "web-extraction", "search-content"]
Scenario = Literal["allowed", "denied", "approval", "check_timeout", "provider_timeout", "report_timeout", "overage", "expired", "malformed_check", "unverified_report", "malformed_report", "unknown_cost"]


def mock_resource(provider: Provider, scenario: Scenario, request_id: str) -> dict:
    """Run a fictional spending-control case with an in-memory intercepted SDK transport."""
    return run_demo(provider, scenario, request_id)
