# Spending controls in a CrewAI Flow

A deterministic CrewAI Flow calls a native BaseTool, which validates its input schema and returns a JSON representation of a local fictional spending-control workflow. This is an example of attaching a financial-control step to a workflow without running a model or orchestrating a cloud crew.

## Install

Prerequisite: Python 3.12 and a copy of this examples repository. From the repository root:

```bash
cd python-frameworks
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install fidalon==0.2.1 crewai==1.15.54
```

The code explicitly disables framework telemetry and tracing before importing CrewAI. No LLM, provider credential, account enrollment, or platform deployment is needed.

## Run

```bash
python demo.py crewai --provider actor-run --scenario allowed
python demo.py crewai --provider actor-run --scenario approval
python demo.py crewai --provider actor-run --scenario report_timeout
```

Observe `REPORTED` for the allowed fixture, `REQUIRES_APPROVAL` for approval with no mock resource call, and `REPORT_UNCERTAIN` when the expense observation exists but the fictional report acknowledgement is missing.

The native tool can also be called directly. The Flow wrapper in the repository runs it from a start method and parses its JSON in a listener:

```python
import json
from crewai_example import FidalonDemoTool, run

tool = FidalonDemoTool()
record = json.loads(tool.run(
    provider="actor-run",
    scenario="denied",
    request_id="fictional-tool-001",
))
assert record["status"] == "DENIED"
assert record["provider_invoked"] is False

flow_record = run("actor-run", "allowed", "fictional-flow-001")
assert flow_record["status"] == "REPORTED"
assert flow_record["paymentExecutionAllowed"] is False
print(flow_record)
```

This runs a real CrewAI Flow without a configured model. During the mocked allowed path, the adapter calls the public Fidalon SDK and records a fictional observation in integer microdollars. The Python framework itself does not authorize or move funds.

## What to verify

The BaseTool and deterministic Flow kickoff were exercised in a separate clean Python 3.12 environment. The 18 cases cover all 12 scenarios on one fictional resource category and the allowed path on six others. The full four-framework suite can also be run with the [shared pinned dependencies](../../python-frameworks/requirements.txt) and `python verify.py`. The test blocks Python socket connections and DNS lookup and disables telemetry.

See [source](../../python-frameworks/crewai_example.py), [verification notes](../../python-frameworks/VERIFICATION.md), [official custom tool guide](https://docs.crewai.com/v1.15.54/en/learn/create-custom-tools), and [Flow guide](https://docs.crewai.com/v1.15.54/en/concepts/flows).

The local examples passed all 72 four-framework integration checks, including 18 for this framework. The three CLI commands and embedded Python example on this page also executed successfully in a separate minimal clean environment.

## Scope

This code shows a deterministic Flow, not a production crew or deployed CrewAI application. Resource operations and financial amounts are fictional. It cannot enforce financial limits on agents operating outside the example's checked path, verify live provider evidence, or resolve actual settlement. The framework name describes code compatibility; no company partnership, endorsement, or official listing is implied.
