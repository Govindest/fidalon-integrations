"""Call the shared spending workflow through a real Pydantic AI Agent and local TestModel."""
from common import Provider, Scenario, mock_resource
from pydantic_ai import Agent, models
from pydantic_ai.models.test import TestModel

# Official Pydantic AI test guard: no remote model can be called.
models.ALLOW_MODEL_REQUESTS = False


def run(provider: Provider, scenario: Scenario, request_id: str) -> dict:
    results = []
    agent = Agent(TestModel(call_tools=["fidalon_demo"]))

    @agent.tool_plain
    def fidalon_demo() -> dict:
        """Run the predefined fictional resource workflow; no external transactions."""
        result = mock_resource(provider, scenario, request_id)
        results.append(result)
        return result

    agent.run_sync("Run the predefined fictional spending-control example.")
    if len(results) != 1:
        raise RuntimeError("Expected one deterministic tool invocation")
    return results[0]
