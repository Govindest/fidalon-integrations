# Configure a project-local stdio server

Use a fresh project and a client that explicitly supports a project-level `mcpServers` configuration. Install Node.js 20+ and npm. Start with the [standalone test](../../ide-mcp/README.md) if you are unsure which configuration format your client accepts.

Open the project's MCP configuration using the client's instructions. Merge just the entry in [this JSON example](../../ide-mcp/configs/stdio-project-mcp.json) into the existing server table. Do not replace other definitions. Keep tool approvals on. The first invocation may download packages.

```json
{"mcpServers":{"fidalon-core-offline":{"type":"stdio","command":"npx","args":["--yes","--ignore-scripts","fidalon-mcp@0.2.1"],"env":{}}}}
```

Inspect the command before deciding whether to grant your client's approval. Stop if the client disallows local processes. A saved configuration does not establish a connection. Verify that the client discovers both `check_spend` and `report_spend` before trying the [fictional examples](fictional-workflow.md).

The direct stdio test checks these commands without an editor or a paid model. No real payments are authorized. Remove only your test entry when finished. Ending the server process discards the simulated records.
