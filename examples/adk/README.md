# Local spending checks with Google ADK

Call two local spending tools through the ADK MCP toolset. No model, remote endpoint or actual spending authority. Use a clean shell with no credentials. Tested with CPython 3.12 on Apple Silicon, uv, google-adk 2.17.1, mcp 1.30.0, Node 24 with npm and fidalon-mcp 0.2.1. Install dependencies from their registries in this directory.

```sh
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python --only-binary :all: --strict --require-hashes -r requirements.lock
npm ci --ignore-scripts --no-audit --no-fund
.venv/bin/python -B test_example.py
.venv/bin/python -B example.py
```

The local demo checks 1, 101 and 501 fictional cents and repeats the first request. Expect ALLOWED, REQUIRES_APPROVAL, DENIED, ALLOWED and one fictional eight-microdollar report. The paid label is synthetic. No actual payment is allowed. Retry equality is in one process only. Stop on ambiguous output. Start a fresh example to reset.

[MIT for original code](LICENSE) · [Dependency terms](THIRD_PARTY.md). Independent example. No endorsement or listing implied.

Maintenance and issues · Fidalon Engineering. Use the [public reporting instructions](https://fidalon.com/security) for security concerns. Omit credentials and private data.
