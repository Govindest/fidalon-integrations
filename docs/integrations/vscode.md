# Fidalon Core Spend setup for Visual Studio Code

> [Microsoft trademark guidance](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks) permits limited factual wordmark usage under its conditions. These product names are for scoped instructions only, not promotional tiles, names, logos or badges. Visual Studio Code and Microsoft are marks of the Microsoft group of companies.

Configure the already published offline MCP process to try fictional checks and expense reports. It does not pay, reserve funds or connect to providers. This guide is a third-party example, not a Microsoft or GitHub partnership.

## New Copilot harness setup (preferred)

Install Node.js 20+ and npm in the execution environment. Select the Copilot harness in the Chat session. Open **Chat: Open Customizations → MCP Servers → Add Server** and use the native Copilot workspace or Copilot Global destination. Native portable configurations use a top-level `mcpServers` object in the workspace-root `.mcp.json` or `$COPILOT_HOME/mcp-config.json` (defaulting to `~/.copilot/mcp-config.json` if unset). The workspace-root destination may be gated by VS Code's experimental workspace MCP setting. Do not weaken organization policies or tool approvals.

Merge this configuration into the chosen portable file:

```json
{
  "mcpServers": {
    "fidalonCoreOffline": {
      "type": "stdio",
      "command": "npx",
      "args": ["--yes", "--ignore-scripts", "fidalon-mcp@0.2.1"],
      "tools": ["check_spend", "report_spend"]
    }
  }
}
```

Verify in the correct session that the server is discoverable and provides the two stated tools. Tool selection is an allowlist, not an execution permission bypass.

## Only for the older Local harness

Existing Local configurations may use `.vscode/mcp.json` and its separate `servers` object. Do not add this format to a new native Copilot workspace. Microsoft indicates the Local harness is being removed in February 2027. If maintaining a legacy installation only:

```json
{
  "servers": {
    "fidalon-core-offline": {
      "type": "stdio",
      "command": "npx",
      "args": ["--yes", "--ignore-scripts", "fidalon-mcp@0.2.1"]
    }
  }
}
```

If you cannot find `npx`, check the machine/container running the Copilot harness, not necessarily the editor's local shell. If your installation uses policy-managed MCP, keep its restrictions in place.

## Try it and compatibility bounds

Use [the fictional exercises](fictional-workflow.md). Check for `paymentExecutionAllowed: false`. Never make a real purchase. Visual Studio Code 1.143.1 saved the local server definition via its CLI in a temporary profile. Both launch commands passed direct stdio checks on macOS with Node 24.16.0 and npm 11.13.0. Interactive tool discovery, Copilot execution and GUI installation remain unverified. See [verification](../../ide-mcp/VERIFICATION.md) for details.

References: [MCP configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration), [add MCP servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
