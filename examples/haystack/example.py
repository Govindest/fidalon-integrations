"""Only fictional spend checks. No external destinations or vendor inputs."""
from pathlib import Path
import sys, re
sys.path.insert(0, str(Path(__file__).resolve().parent/'fixture'))
from spend_guard import FixtureClient, SCENARIOS, _run_case, _mock_resource
from cases import ResourceCase

def checked(local_operation, scenario="allowed", job="Quote1"):
    if scenario not in SCENARIOS or not isinstance(job,str) or not re.fullmatch("[A-Za-z][A-Za-z0-9]{0,39}",job):
        raise ValueError("Unknown scenario or invalid fictional ID")
    case=ResourceCase("local-query","Example lab","Rank fictional records","query",{},1,8,"one query")
    calls=[]
    def exercise():
        calls.append(local_operation())
        return _mock_resource(case,scenario)
    result=_run_case(case,scenario,job,FixtureClient(case,scenario),exercise)
    result["local_calls"]=len(calls)
    result["fixture_result"]=calls[0] if calls else None
    return result

def pipeline(scenario):
    import os
    os.environ.update(HAYSTACK_TELEMETRY_ENABLED="False", OTEL_SDK_DISABLED="true")
    from haystack import Pipeline, component
    @component
    class LocalRank:
        @component.output_types(observation=dict)
        def run(self, scenario: str):
            return {"observation":checked(lambda:max(enumerate([0,1],1),key=lambda x:x[1])[0],scenario)}
    p=Pipeline()
    p.add_component("rank",LocalRank())
    return p.run({"rank":{"scenario":scenario}})["rank"]["observation"]

def run(scenario="allowed"):
    return pipeline(scenario)

if __name__=="__main__":
    import json
    print(json.dumps(run(sys.argv[1] if len(sys.argv)>1 else "allowed"),indent=2))
