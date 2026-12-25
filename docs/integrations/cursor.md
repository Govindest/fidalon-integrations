# Fidalon Core Spend with Cursor

> [Cursor brand guidelines](https://cursor.com/brand) and [publisher terms](https://cursor.com/marketplace-publisher-terms) apply to any marketplace submission. No official logo, mark license or verified badge is claimed.

This example uses [fidalon-mcp 0.2.1 on the npm registry](https://registry.npmjs.org/fidalon-mcp/0.2.1) and teaches fictional quote authorization and expense reporting. It is an independent compatibility example, not a Cursor listing or endorsement.

## Setup

Install Node.js 20+ and npm. In a project you trust, add this entry to `.cursor/mcp.json`. For personal use across projects, the same JSON structure belongs in `~/.cursor/mcp.json`. Copy only the entry if you already have servers configured.

```json
{
  "mcpServers": {
    "fidalon-core-offline": {
      "command": "npx",
      "args": ["--yes", "--ignore-scripts", "fidalon-mcp@0.2.1"]
    }
  }
}
```

Review the new MCP server in Cursor's MCP settings and tool list. Do not automatically trust tools or grant real resource-provider APIs for this exercise. Verify discovery of `check_spend` and `report_spend` before proceeding.

## Try it

Run [the three fictional scenarios](fictional-workflow.md). The fixture always returns `paymentExecutionAllowed: false`. Keep the same idempotency key only for an unchanged check; new requests use distinct IDs. Do not report a transaction unless the simulated quote check is allowed.

## Verification and bounds

The local stdio command and JSON shape were exercised on Mac with Node v24.16.0 and npm 11.13.0. Actual Cursor GUI/CLI version and native discovery were not tested, so we do not claim a minimum supported or certified Cursor version. Use a Cursor version that supports project stdio MCP configuration, and verify installation in that version before using it. Package runtime declares Node 20+; no other Node release was tested in this pass. Windows/Linux editors and cloud sessions are not tested.

If the host cannot find `npx`, check its environment PATH. If the server starts and immediately exits, do not use `--demo` as a persistent server argument. An offline test can use [the independent stdio smoke](../../ide-mcp/VERIFICATION.md) without a model provider.

References: [Cursor MCP guide](https://cursor.com/guides/coding-agent-mcp), [Cursor plugins overview](https://cursor.com/blog/marketplace).
