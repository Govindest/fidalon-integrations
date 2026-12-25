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

def vector_query():
    from qdrant_client import QdrantClient, models
    db=QdrantClient(":memory:")
    try:
        db.create_collection("samples",vectors_config=models.VectorParams(size=2,distance=models.Distance.COSINE))
        db.upsert("samples",points=[models.PointStruct(id=i, vector=v)
            for i,v in [(1,[1.,0.]),(2,[0.,1.])]])
        return db.query_points("samples",query=[0.,1.],limit=1).points[0].id
    finally:
        db.close()

def workflow(scenario):
    import inngest
    from inngest.experimental import mocked
    app=mocked.Inngest(app_id="fictional-local")
    @app.create_function(fn_id="rank",trigger=inngest.TriggerEvent(event="demo/query"),retries=0)
    def rank(ctx: inngest.ContextSync):
        return ctx.step.run("quote-and-test",lambda:checked(vector_query,ctx.event.data["scenario"]))
    result=mocked.trigger(rank,inngest.Event(name="demo/query",data={"scenario":scenario}),app)
    if result.status is not mocked.Status.COMPLETED:
        raise RuntimeError(result.status)
    return result.output

def run(scenario="allowed"):
    return workflow(scenario)

if __name__=="__main__":
    import json
    print(json.dumps(run(sys.argv[1] if len(sys.argv)>1 else "allowed"),indent=2))
