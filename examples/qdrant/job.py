"""Two-step local exercise, no cloud services or external prices."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json, re, sys
from example import checked

class Job:
    def __init__(self, name, steps):
        if not isinstance(name,str) or not re.fullmatch('[A-Za-z][A-Za-z0-9]{0,37}',name):
            raise ValueError("Invalid job")
        self.name=name
        self.steps=steps
        self.results={}
        self.calls=[0,0]
    def step(self,index,scenario):
        if type(index)!=int or index not in (0,1):raise ValueError("Invalid index")
        if index in self.results:
            old,result=self.results[index]
            if scenario!=old:raise ValueError("Changed terms for a previous step")
            return dict(result)
        if index and (0 not in self.results or self.results[0][1]['status']!='REPORTED'):
            raise ValueError("Previous step incomplete")
        def invoke():
            self.calls[index]+=1
            return self.steps[index]()
        r=checked(invoke,scenario,self.name+'S'+str(index))
        self.results[index]=(scenario,dict(r))
        return r

def exercise(first="allowed",second="allowed"):
    with TemporaryDirectory() as folder:
        steps,close=resources(folder)
        try:
            job=Job("Batch",steps)
            results=[]
            try:job.step(1,second)
            except ValueError:pass
            else:raise AssertionError("out-of-order acceptance")
            for index,scenario in enumerate([first,second]):
                result=job.step(index,scenario)
                results.append(result)
                if job.step(index,scenario)!=result:raise AssertionError("unstable retry")
                try:job.step(index,"denied" if scenario!="denied" else "allowed")
                except ValueError:pass
                else:raise AssertionError("mutated terms")
                if result['status']!='REPORTED':break
        finally:close()
    return dict(simulation=True,paymentExecutionAllowed=False,calls=job.calls,
        outcomes=[r['status'] for r in results],results=[r['fixture_result'] for r in results],
        removed=not Path(folder).exists(),ids=[r['request_id'] for r in results])



def resources(folder):
    from qdrant_client import QdrantClient,models
    db=QdrantClient(":memory:")
    db.create_collection("samples",vectors_config=models.VectorParams(size=2,distance=models.Distance.COSINE))
    db.upsert("samples",points=[models.PointStruct(id=i,vector=v) for i,v in [(1,[1.,0.]),(2,[0.,1.])]])
    def rank(v):return db.query_points("samples",query=v,limit=1).points[0].id
    return (lambda:rank([1.,0.]),lambda:rank([0.,1.])),db.close


def suite():
    if not __debug__:raise RuntimeError("Tests require assertions")
    matrix=[
      ("allowed","allowed",[1,1],["REPORTED","REPORTED"]),
      ("denied","allowed",[0,0],["DENIED"]),
      ("allowed","denied",[1,0],["REPORTED","DENIED"]),
      ("report_timeout","allowed",[1,0],["REPORT_UNCERTAIN"]),
      ("allowed","unknown_cost",[1,1],["REPORTED","PROVIDER_UNCERTAIN"]),
      ("allowed","report_timeout",[1,1],["REPORTED","REPORT_UNCERTAIN"])]
    rows=[]
    for first,second,calls,outcomes in matrix:
        r=exercise(first,second)
        assert r['removed'] and r['calls']==calls and r['outcomes']==outcomes
        assert r['results']==[i+1 if calls[i] else None for i in range(len(outcomes))]
        assert len(set(r['ids']))==len(outcomes)
        rows.append(r)
    for bad in (None,"a b","",False,"A"*39):
        try:Job(bad,[])
        except ValueError:continue
        raise AssertionError("Invalid ID")
    return rows
if __name__=="__main__":print(json.dumps(suite(),indent=2))
