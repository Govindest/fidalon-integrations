# Spending-control tools with LangChain

This example uses a native LangChain function tool to run an offline spending-control workflow. It is useful when an agent is about to request a metered resource such as search results or an inference result.

The developer supplies a proposed whole-cent cost and a clearly identified request. The shared teaching adapter calls the public Fidalon SDK's spending check. It invokes a local mock only when the fictional check is allowed and reports the observed cost in integer microdollars when it has a matching observation.

## Install

Prerequisite: Python 3.12 and a copy of this examples repository. From the repository root:

```bash
cd python-frameworks
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install fidalon==0.2.1 langchain==1.7.1
```

The dependencies are downloaded from PyPI. Running the example needs no model, provider key, Fidalon credentials, or live funds.

## Run

```bash
python demo.py langchain --provider research-search --scenario allowed
python demo.py langchain --provider research-search --scenario denied
python demo.py langchain --provider model-inference --scenario provider_timeout
```

The first result has `status: REPORTED` and `provider_invoked: true`. The second is `DENIED`, without a mock resource call. The third is `PROVIDER_UNCERTAIN` and does not fabricate a report that the resource cost zero.

To call the registered LangChain tool directly from your application:

```python
from langchain_example import fidalon_demo

result = fidalon_demo.invoke({
    "provider": "research-search",
    "scenario": "allowed",
    "request_id": "fictional-001",
})
assert result["status"] == "REPORTED"
assert result["simulation"] is True
assert result["paymentExecutionAllowed"] is False
print(result)
```

The allowlisted provider names identify locally simulated resource types, not vendor API integrations. The typed function is registered with LangChain's `@tool` API. The output is a normal structured dictionary.

## What to verify

The native tool invocation was exercised in a clean Python 3.12 environment. Its 18-case coverage comprises all 12 defined decision/outcome scenarios against one fictional resource category and the allowed path against the six remaining categories. The complete four-framework regression program can be run by installing the [shared pinned dependencies](../../python-frameworks/requirements.txt), then running `python verify.py` in `python-frameworks`. The test runner blocks Python socket connections and DNS lookup and disables telemetry.

See [source](../../python-frameworks/langchain_example.py), [shared spending workflow](../../resource-examples/spend_guard.py), [verification notes](../../python-frameworks/VERIFICATION.md), and the [official LangChain tool documentation](https://docs.langchain.com/oss/python/langchain/tools).

The local examples passed all 72 four-framework integration checks, including 18 for this framework. The three CLI commands and embedded Python example on this page also executed successfully in a separate minimal clean environment.

## Scope

All results are fictional, including prices and observations. This example does not connect to or purchase from any resource provider, move funds, establish payment finality, or enforce policy on an agent that bypasses the check. A claimed expense is not proof of settlement. The test does not certify the application, framework, or service for live financial execution. The framework name describes compatibility; there is no partnership, endorsement, or official listing implied.
