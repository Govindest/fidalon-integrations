#!/usr/bin/env python3
"""Verify each pinned client launch config using MCP over stdio; no model calls."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import queue
import subprocess
import threading

BASE = Path(__file__).resolve().parent
ARGS = ["--yes", "--ignore-scripts", "fidalon-mcp@0.2.1"]

def evaluate(command, args, workdir, env):
    proc = subprocess.Popen([command, *args], cwd=workdir, env=env,
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.DEVNULL, text=True, bufsize=1)
    q = queue.Queue()
    def load():
        for line in proc.stdout:
            q.put(line)
        q.put(None)
    threading.Thread(target=load, daemon=True).start()
    seq = 0
    def send(message):
        proc.stdin.write(json.dumps(message, separators=(",", ":")) + "\n")
        proc.stdin.flush()
    def request(method, params):
        nonlocal seq
        seq += 1
        ident = seq
        send({"jsonrpc":"2.0","id":ident,"method":method,"params":params})
        for _ in range(100):
            line = q.get(timeout=20)
            assert line is not None, f"EOF in {method}"
            msg = json.loads(line)
            if msg.get("id") == ident:
                assert "error" not in msg, msg
                return msg["result"]
        raise RuntimeError("No response")
    try:
        init = request("initialize", {"protocolVersion":"2025-03-26",
                "capabilities":{},"clientInfo":{"name":"offline-config-smoke","version":"1.0.0"}})
        assert init["serverInfo"]["name"] == "fidalon-mcp"
        assert init["serverInfo"]["version"] == "0.2.1", init
        send({"jsonrpc":"2.0","method":"notifications/initialized"})
        tools = request("tools/list", {})["tools"]
        assert sorted(x["name"] for x in tools) == ["check_spend","report_spend"]
        def check(cents, key):
            return request("tools/call",{"name":"check_spend","arguments":{
                "amountCents":cents,"merchant":{"name":"Fictional API"},"purpose":"Synthetic resource quote","idempotencyKey":key}})
        def result(r, decision):
            assert not r.get("isError",False), r
            value=r["structuredContent"]
            assert value["simulatedDecision"] == decision, value
            assert value["simulation"] is True and value["paymentExecutionAllowed"] is False and value["mode"] == "offline", value
            return value
        allowed = result(check(1,"same"),"ALLOWED")
        assert result(check(1,"same"),"ALLOWED") == allowed
        assert check(2,"same").get("isError") is True
        result(check(101,"hold"),"REQUIRES_APPROVAL")
        result(check(501,"deny"),"DENIED")
        args_report={"checkId":allowed["checkId"],"outcome":"paid","paidMicros":1000}
        report=request("tools/call",{"name":"report_spend","arguments":args_report})
        result(report,"REPORTED")
        bad=request("tools/call",{"name":"report_spend","arguments":{**args_report,"paidMicros":1001}})
        assert bad.get("isError") is True
        return {"protocol":init["protocolVersion"],"tools":sorted(x["name"] for x in tools),
                "verified":["allow","idempotent retry","conflicting retry refused","approval required","deny","mock microdollar report","conflicting report refused"]}
    finally:
        proc.stdin.close()
        try: proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(timeout=5)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--workdir",type=Path,required=True,help="Clean folder with pinned npm package installed")
    p.add_argument("--home",type=Path,required=True,help="Temporary HOME used for npm cache; do not supply user home")
    cli=p.parse_args()
    assert (cli.workdir/"node_modules/fidalon-mcp/package.json").is_file(), "Install pinned package in temporary workdir first"
    env={"HOME":str(cli.home),"PATH":os.environ["PATH"],"npm_config_offline":"true","npm_config_audit":"false",
         "npm_config_fund":"false","npm_config_ignore_scripts":"true","npm_config_update_notifier":"false"}
    expected = {"cursor-mcp.json", "stdio-project-mcp.json", "vscode-copilot-mcp-config.json", "vscode-legacy-mcp.json"}
    files = sorted((BASE/"configs").glob("*.json"))
    assert {f.name for f in files} == expected, "Unexpected configuration set"
    for file in files:
        config=json.loads(file.read_text())
        conf=next(iter(config.get("mcpServers",config.get("servers",{})).values()))
        assert conf["command"]=="npx" and conf["args"]==ARGS
        print(json.dumps({"config":file.name,**evaluate(conf["command"],conf["args"],cli.workdir,env)}),flush=True)


if __name__=="__main__":
    main()
