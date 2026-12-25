# Local expense example for LanceDB

Create a temporary local table, insert two vectors and return the best match. The directory is discarded. No external database, remote persistence, hosted credentials, partner acceptance or usage-billing evidence.

Test target is CPython 3.12 on Apple Silicon with uv. Dependencies include fidalon 0.2.1, lancedb 0.42.1. Start with a clean shell without credentials. Installation downloads pinned wheels. The example needs no API key, hosted service or model.

```sh
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python --only-binary :all: --strict --require-hashes -r requirements.lock
.venv/bin/python -B test_example.py
.venv/bin/python -B example.py allowed
.venv/bin/python -B example.py denied
.venv/bin/python -B example.py report_timeout
```

Expected results are REPORTED with point 2 and eight fictional microdollars, DENIED with zero local calls, and REPORT_UNCERTAIN with one local call. Never retry an ambiguous purchase based on these examples. Every scenario is independent. There is no durable record across runs.

The Fidalon SDK builds requests. A scripted local fixture supplies decisions and report acknowledgments. The one-cent ceiling and observed amount are invented. No external price, payment authority, account balance, settlement or certification is established. Never use a simulated permission to make a purchase.

The two [public fixture files](https://github.com/Govindest/fidalon-integrations/tree/b21e1a5829957b8b2d21131618460146dd15cce4/resource-examples) retain [their original notice](fixture/LICENSE). [MIT for original code](LICENSE) · [Dependency terms](THIRD_PARTY.md). Independent example. No endorsement or listing implied.

## Multi-step exercise

Run `.venv/bin/python -B job.py` to try a local table build followed by a lookup. The two steps use separate IDs within one fictional job. Denying step two leaves counters at [1, 0]. A lost report stops progress. Repeating the identical step returns a cached observation. A changed intent or out-of-order call fails. The cache exists only within the process. The temporary directory is removed. No shared wallet or atomic cost enforcement is provided.

Maintenance and issues · Fidalon Engineering. Use the [public reporting instructions](https://fidalon.com/security) for security concerns. Omit credentials and private data.
