# Local editor MCP configuration examples

These examples launch the existing public `fidalon-mcp@0.2.1` server via stdio. Node.js 20+ and npm are required (tested Node 24.16.0/npm 11.13.0). The fixture is entirely fictional: it never makes payments, opens accounts, or uses credentials.

Copy only a new named server definition from the relevant example into a supported client. Do not overwrite unrelated existing configuration. Respect workspace trust and user approval prompts. A local protocol test is not a native editor install.

## Offline demo (after public dependency install)

From the repository root:

```sh
repo="$PWD"
demo=$(mktemp -d)
cp "$repo/ide-mcp/package-install/package.json" "$repo/ide-mcp/package-install/package-lock.json" "$demo/"
cd "$demo"
HOME="$demo" npm ci --ignore-scripts --no-audit --no-fund
HOME="$demo" npm exec --offline -- fidalon-mcp --demo
python3 "$repo/ide-mcp/smoke.py" --workdir "$demo" --home "$demo"
```

The first package installation downloads public dependencies; subsequent demo and smoke commands do not need a model or provider. The standalone test verifies the four config command shapes by exercising real MCP stdio: tool listing, allowed check, identical retry, conflicting retry rejection, approval-required, denial, fictional microdollar report, and conflicting report rejection.

The local fixture allows up to 100 whole USD cents, requires approval at 101–500 cents, and denies larger requests. It cannot approve an actual payment; state resets when the server exits. Every result blocks real payment execution.

See individual [technical guides](../docs/integrations/) for installation scope and version limitations.
