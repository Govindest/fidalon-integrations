"""Expose one synthetic spending-check workflow as a LangChain function tool."""
from common import Provider, Scenario, mock_resource
from langchain.tools import tool

@tool
def fidalon_demo(provider: Provider, scenario: Scenario, request_id: str) -> dict:
    """Run a fictional spending check and mocked resource workflow. No real spending."""
    return mock_resource(provider, scenario, request_id)


def run(provider: Provider, scenario: Scenario, request_id: str) -> dict:
    return fidalon_demo.invoke(dict(provider=provider, scenario=scenario, request_id=request_id))
