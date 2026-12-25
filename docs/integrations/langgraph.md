# Route uncertain spending outcomes with LangGraph

Use a compiled LangGraph StateGraph to make review an explicit outcome of a spending-control workflow. The example separates a successfully reported fictional expense from all other statuses, including a denial, expired check, approval requirement, ambiguous provider response, and observed overage.

## Install

Prerequisite: Python 3.12 and a copy of this examples repository. From the repository root:

```bash
cd python-frameworks
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install fidalon==0.2.1 langchain==1.7.1 langgraph==1.3.6
```

The graph reuses the LangChain tool adapter rather than implementing another spending engine. Installation uses ordinary PyPI downloads; the demo does not use an LLM or remote provider.

## Run

```bash
python demo.py langgraph --provider compute-job --scenario allowed
python demo.py langgraph --provider compute-job --scenario approval
python demo.py langgraph --provider compute-job --scenario report_timeout
```

The allowed case returns `REPORTED` with route `fictional-report-recorded`. Approval returns `REQUIRES_APPROVAL` and no mock resource call. The report timeout returns `REPORT_UNCERTAIN` and `stop-and-review`, with the observation and request identity retained in the result. No retry is scheduled.

Invoke the real compiled graph:

```python
from langgraph_example import build_graph

graph = build_graph()
state = graph.invoke({
    "provider": "compute-job",
    "scenario": "provider_timeout",
    "request_id": "fictional-graph-001",
})
assert state["result"]["status"] == "PROVIDER_UNCERTAIN"
assert state["route"] == "stop-and-review"
assert state["result"]["paymentExecutionAllowed"] is False
print(state)
```

The graph evaluates the shared spending workflow using the public SDK with intercepted transport. It chooses one of two terminal nodes:

```text
START -> evaluate -> recorded     -> END
                 -> needs_review -> END
```

The recorded node is reached only for a `REPORTED` status. All other statuses terminate on the review branch. This is graph routing, not persistent recovery infrastructure.

## What to verify

The actual StateGraph compile/invoke and conditional routing were exercised in a separate clean Python 3.12 environment. Eighteen cases cover 12 scenarios on one fictional resource category, plus the allowed path on six other categories. Conditional routing is asserted for every scenario. The full `python verify.py` suite (all four pinned framework dependencies installed) blocks Python sockets and DNS lookup and disables tracing and telemetry.

See [source](../../python-frameworks/langgraph_example.py), [tool adapter](../../python-frameworks/langchain_example.py), [requirements](../../python-frameworks/requirements.txt), [verification notes](../../python-frameworks/VERIFICATION.md), and the [official Graph API guide](https://docs.langchain.com/oss/python/langgraph/use-graph-api).

The local examples passed all 72 four-framework integration checks, including 18 for this framework. The three CLI commands and embedded Python example on this page also executed successfully in a separate minimal clean environment.

## Scope

All outcomes and amounts are fictional. No model, metered external provider, or bank is contacted. A terminal graph node is not proof of payment settlement. The example has no persistent idempotency store or live retry policy; it illustrates a conservative review branch. A spending check alone cannot prevent use of independently held payment credentials. The framework name identifies a compatible library, not an endorsed or official integration.
