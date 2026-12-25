# Budget a research search

This offline teaching example uses the public [Fidalon Python SDK 0.2.1](https://pypi.org/project/fidalon/0.2.1/) and a fictional resource operation. It is provider-neutral and does not represent any official integration or commercial agreement.

## Fictional workflow

A research task needs three fictional search results. Before retrieval, the application checks a whole-cent spending estimate. Afterwards it records a fictional observed usage cost.

All amounts below are invented USD test data, not prices or real charges. The estimated maximum is 1 whole cent. The observed fictional cost is 3,000 integer microdollars. One cent is 10,000 microdollars.

## Run from the integration source checkout

Use CPython 3.12. From the root of an approved source checkout:

```sh
cd resource-examples
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install --require-hashes -r requirements.txt
python -m spend_guard research-search --scenario allowed
python -m spend_guard research-search --scenario denied
python -m spend_guard research-search --scenario approval
python -m spend_guard research-search --scenario provider_timeout
python -m spend_guard research-search --scenario overage
python -m unittest -v
```

The installation retrieves the exact pinned public wheel. All demo execution is offline; no account, model call, provider SDK, remote operation or credentials are needed. There is no payment execution.

## Expected results

| Scenario | Status | Mock operation runs | Observed fictional charge |
|---|---|---|---|
| allowed | REPORTED | Yes | 3,000 micros |
| denied | DENIED | No | None |
| approval | REQUIRES_APPROVAL | No | None |
| provider_timeout | PROVIDER_UNCERTAIN | Yes, timeout | Unknown |
| overage | OVERAGE_REPORTED | Yes | 10,001 micros |

A timeout never proves zero cost. The demo does not retry the provider or report an invented failure. A known overage is recorded and escalated rather than hidden. For every scenario the response sets simulation to true and paymentExecutionAllowed to false. A report acknowledgement is not a payment or necessarily verified evidence.

The local examples passed all 84 checks across seven resource patterns and 12 scripted scenarios on CPython 3.12 using the exact published SDK wheel, including check/report uncertainty and unverified claims. The test forbids network sockets and HTTP opener creation. It tests the fictional workflow, not interoperability with live services.

## Before a real integration

Bound the requested result count and intended query scope. A real application needs a cost definition, a request identifier that can be matched to a usage record, an independently enforced limit, and an approved evidence source for final cost.

Compare the application's existing search limits, billing attribution and retry handling with any proposed job-level check. A spending check alone cannot stop an agent from bypassing it using independent credentials. This stateless demo has no durable idempotency, monetary ledger or billing authority. Live operation would require permission, durable request and evidence correlation, provider-enforced limits, separately validated pricing and an appropriately authorized integration.
