"""Route a LangGraph workflow based on the shared fictional spending result."""
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from common import Provider, Scenario
from langchain_example import fidalon_demo

class State(TypedDict, total=False):
    provider: Provider
    scenario: Scenario
    request_id: str
    result: dict
    route: str


def evaluate(state: State) -> State:
    return {"result": fidalon_demo.invoke({k: state[k] for k in ("provider", "scenario", "request_id")})}


def route(state: State) -> str:
    return "recorded" if state["result"]["status"] == "REPORTED" else "needs_review"


def record(state: State) -> State:
    return {"route": "fictional-report-recorded"}


def review(state: State) -> State:
    return {"route": "stop-and-review"}


def build_graph():
    graph = StateGraph(State)
    graph.add_node("evaluate", evaluate)
    graph.add_node("recorded", record)
    graph.add_node("needs_review", review)
    graph.add_edge(START, "evaluate")
    graph.add_conditional_edges("evaluate", route, {"recorded": "recorded", "needs_review": "needs_review"})
    graph.add_edge("recorded", END)
    graph.add_edge("needs_review", END)
    return graph.compile()


def run(provider: Provider, scenario: Scenario, request_id: str) -> dict:
    result = build_graph().invoke({"provider": provider, "scenario": scenario, "request_id": request_id})
    return {**result["result"], "route": result["route"]}
