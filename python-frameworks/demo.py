"""Run a framework example without model or provider calls."""
import argparse
import importlib
import json
from typing import get_args
from common import Provider, Scenario

FRAMEWORKS = {
    "langchain": "langchain_example",
    "langgraph": "langgraph_example",
    "crewai": "crewai_example",
    "pydantic-ai": "pydantic_ai_example",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("framework", choices=FRAMEWORKS)
    parser.add_argument("--provider", choices=get_args(Provider), default="research-search")
    parser.add_argument("--scenario", choices=get_args(Scenario), default="allowed")
    args = parser.parse_args()
    result = importlib.import_module(FRAMEWORKS[args.framework]).run(
        args.provider, args.scenario, f"fictional-{args.framework}-{args.provider}-{args.scenario}"
    )
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
