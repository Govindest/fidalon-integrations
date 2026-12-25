# Python framework examples

Four small examples call the same spending-control workflow in the sibling
`resource-examples` directory. They use the published Fidalon Core Python SDK
`fidalon==0.2.1` and real framework libraries, but intercept SDK transport and
fake every resource operation. No provider integration, banking movement, or
inference occurs. The figures and provider requests are fictional, not prices,
real usage, or endorsements. No private engine is distributed.

## Start from a clean Python 3.12 environment

From the repository's `python-frameworks` directory:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python demo.py langchain --provider research-search
python demo.py langgraph --provider compute-job --scenario denied
python demo.py crewai --provider actor-run --scenario approval
python demo.py pydantic-ai --provider search-content --scenario provider_timeout
python verify.py
```

Install requires ordinary free PyPI downloads. Runtime requires no credentials.
For the exact transitive versions resolved on CPython 3.12.13 on macOS,
use `requirements.lock.txt` instead of `requirements.txt`; other OS and
Python combinations have not been certified. Avoid loading unrelated provider
credentials in the demonstration shell. The test runner enforces a local
Python socket block and the examples explicitly disable tracing and telemetry.
This is a demonstration boundary, not a general network sandbox.

## Files

- `common.py`: imports the shared fictional spending workflow.
- `langchain_example.py`: registered `@tool`, actual StructuredTool invocation.
- `langgraph_example.py`: compiled StateGraph, conditional routing from the
  workflow result. All non-REPORTED cases route to review, never a repeat purchase.
- `crewai_example.py`: schema-validated BaseTool with JSON result, run by an
  actual deterministic CrewAI Flow. No LLM, crew orchestration, or cloud agent
  is configured.
- `pydantic_ai_example.py`: plain function tool invoked through the actual
  Pydantic AI Agent loop and TestModel. Remote model calls disabled.
- `demo.py`: CLI wrapper with provider and scenario selection.
- `verify.py`: regression and integration smoke test.

The available fictional resource types are research-search, compute-job, model-inference, actor-run, browser-session, web-extraction and search-content. All use the same adapter and one request ID.
The check uses integer cents; the observed report can use integer microdollars.
The SDK never executes payments. A check alone cannot stop an agent that bypasses
it through independent credentials. A recorded expense is distinct from settled
funds. An unverified observation or uncertain outcome stays flagged for review.
These stateless examples are not a production idempotency store, real retry policy,
or live provider authorization guarantee.

## Documentation

See [installation guides](../docs/integrations/) and [test results](VERIFICATION.md).
