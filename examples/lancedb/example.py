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

def local_table_query():
    import lancedb
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as folder:
        table=lancedb.connect(folder).create_table("samples",[
            {"id":1,"vector":[1.,0.]},{"id":2,"vector":[0.,1.]}])
        return table.search([0.,1.]).limit(1).to_list()[0]["id"]

def run(scenario="allowed"):
    return checked(local_table_query,scenario)

if __name__=="__main__":
    import json
    print(json.dumps(run(sys.argv[1] if len(sys.argv)>1 else "allowed"),indent=2))
