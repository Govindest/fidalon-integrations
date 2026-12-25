# Fictional metered resource examples

One shared fixture-only adapter uses the actual public `fidalon==0.2.1` SDK request serialization with a scripted transport. There is no financial engine, provider SDK, live network request, real pricing or settlement. Seven neutral resource scenarios illustrate common cost and usage reporting patterns.

Run from this directory with Python 3.12:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --require-hashes -r requirements.txt
python -m spend_guard all
python -m spend_guard research-search --scenario approval
python -m spend_guard actor-run --scenario provider_timeout
python -m spend_guard compute-job --scenario overage
python -m unittest -v
```

The public SDK wheel is pinned by exact SHA-256. The full test suite exercises seven fictional resource types across twelve scenarios. Denied, approval-required, expired or uncertain checks never execute the mock. Unknown operation outcomes are retained, no fabricated expense or premature failure is reported, and the example never automatically repeats a resource operation. An unverified or uncertain report is not proof of settlement. Reported observed costs may exceed the original check estimate; the example records the difference rather than hiding it. These stateless examples do not implement durable idempotency or real provider enforcement.

All values, inputs, merchant labels and outcomes are invented. No third-party affiliation or endorsement is implied. The [individual walkthroughs](../docs/integrations/) show how to try each mock.
