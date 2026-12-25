"""Google ADK tool calls to the local demo process only."""
import os, json, asyncio, shutil, tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
os.environ.update(OTEL_SDK_DISABLED="true",DO_NOT_TRACK="1")
if not __debug__:raise RuntimeError("Checks require normal Python")
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters


def verify(v, decision):
    if v.get("simulatedDecision")!=decision or v.get("simulation") is not True or v.get("paymentExecutionAllowed") is not False:
        raise ValueError("Stop. Missing or ambiguous simulation evidence.")
    return v

async def adk(home):
    server=root/'node_modules/fidalon-mcp'
    assert json.loads((server/'package.json').read_text())["version"]=="0.2.1"
    spec=StdioServerParameters(command=shutil.which("node"),args=[str(server/"dist/cli.js")],env={"PATH":os.environ["PATH"],"HOME":home})
    group=McpToolset(connection_params=StdioConnectionParams(server_params=spec))
    try:
        t={tool.name:tool for tool in await group.get_tools()}
        assert sorted(t)==["check_spend","report_spend"]
        async def invoke(name,args,decision):
            r=await t[name].run_async(args=args,tool_context=None)
            if hasattr(r,'model_dump'):r=r.model_dump()
            v=r.get('structuredContent') or r
            if 'simulatedDecision' not in v and 'content' in v:
                v=json.loads(v['content'][0]['text'])
            return verify(v,decision)
        decisions=[]
        for n,d in [(1,"ALLOWED"),(101,"REQUIRES_APPROVAL"),(501,"DENIED"),(1,"ALLOWED")]:
            v=await invoke("check_spend",dict(amountCents=n,merchant={"name":"Example"},purpose="Fictional lookup",idempotencyKey=f"job{n}"),d)
            if not decisions:original=v
            decisions.append(d)
        assert original==v
        await invoke("report_spend",dict(checkId=v["checkId"],outcome="paid",paidMicros=8),"REPORTED")
        return dict(decisions=decisions,tools=sorted(t),retryMatched=True,reportedMicros=8,paymentExecutionAllowed=False)
    finally:await group.close()

def run():
    with tempfile.TemporaryDirectory() as home:
        return asyncio.run(adk(home))

if __name__=="__main__":
    print(json.dumps(run(),indent=2))
