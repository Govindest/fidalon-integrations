# Test agent spending tools with Pydantic AI

A local Pydantic AI Agent invokes a registered function tool through the framework's TestModel. This lets developers exercise tool plumbing and failure handling without paying for inference or invoking a real resource provider.

## Install

Prerequisite: Python 3.12 and a copy of this examples repository. From the repository root:

```bash
cd python-frameworks
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install fidalon==0.2.1 pydantic-ai-slim==2.84.0
```

The example uses the slim package and no provider extra. No API key or live account is needed.

## Run

```bash
python demo.py pydantic-ai --provider search-content --scenario allowed
python demo.py pydantic-ai --provider search-content --scenario provider_timeout
python demo.py pydantic-ai --provider search-content --scenario unverified_report
```

The fictional allowed workflow produces `REPORTED`. The timeout yields `PROVIDER_UNCERTAIN`; the unverified expense yields `REPORT_UNVERIFIED`. A report of a claimed expense does not necessarily release budget.

The code in the repository registers the tool with `@agent.tool_plain`, disables non-test model requests, uses TestModel to call one predefined fictional tool, and returns its actual structured result. You can exercise that agent boundary directly:

```python
from pydantic_ai_example import run

result = run("search-content", "provider_timeout", "fictional-test-001")
assert result["status"] == "PROVIDER_UNCERTAIN"
assert result["report_attempted"] is False
assert result["simulation"] is True
assert result["paymentExecutionAllowed"] is False
print(result)
```

The TestModel calls the registered function deterministically. It is not a model-quality evaluation or actual model inference.

## What to verify

The local Agent loop, registered plain function tool, and TestModel were exercised in a distinct clean Python 3.12 environment. Its 18 cases cover all 12 scenarios against one fictional resource category, plus the allowed path across six other categories. All four framework examples share the same public Fidalon SDK and fictional workflow. Run the full suite with the [pinned dependency set](../../python-frameworks/requirements.txt) and `python verify.py`; it blocks Python socket connections and DNS lookup and disables telemetry.

See [source](../../python-frameworks/pydantic_ai_example.py), [verification notes](../../python-frameworks/VERIFICATION.md), [official function tools documentation](https://pydantic.dev/docs/ai/tools-toolsets/tools/), and [official testing guide](https://pydantic.dev/docs/ai/guides/testing/).

The local examples passed all 72 four-framework integration checks, including 18 for this framework. The three CLI commands and embedded Python example on this page also executed successfully in a separate minimal clean environment.

## Scope

The sample is a standalone function-tool example, not a published Pydantic AI Harness capability. All prices and provider outcomes are fictional. No inference provider, merchant, or bank receives a request. This is not a production-safety or financial-enforcement demonstration. A client can bypass the check if it independently holds payment credentials. The framework name indicates code compatibility only. No partnership, listing, or endorsement is implied.
