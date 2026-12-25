"""CrewAI BaseTool inside a deterministic Flow, with no configured model."""
import json
from common import Provider, Scenario, mock_resource
from pydantic import BaseModel
from crewai.tools import BaseTool
from crewai.flow.flow import Flow, start, listen

class ResourceArgs(BaseModel):
    provider: Provider
    scenario: Scenario
    request_id: str


class FidalonDemoTool(BaseTool):
    name: str = "fidalon_demo"
    description: str = "Run fictional spending checks and mocked resource usage. No real payment."
    args_schema: type[BaseModel] = ResourceArgs

    def _run(self, provider: Provider, scenario: Scenario, request_id: str) -> str:
        return json.dumps(mock_resource(provider, scenario, request_id), sort_keys=True)


def run(provider: Provider, scenario: Scenario, request_id: str) -> dict:
    class FictionalResourceFlow(Flow):
        @start()
        def evaluate(self):
            return FidalonDemoTool().run(provider=provider, scenario=scenario, request_id=request_id)

        @listen(evaluate)
        def finish(self, result):
            return json.loads(result)

    return FictionalResourceFlow().kickoff()
