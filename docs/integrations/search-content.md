# Budget a search plus content request

This offline teaching example uses the public [Fidalon Python SDK 0.2.1](https://pypi.org/project/fidalon/0.2.1/) and a fictional resource operation. It is provider-neutral and does not represent any official integration or commercial agreement.

## Fictional workflow

A fictional retrieval step asks for three relevant source excerpts. The app checks a whole-cent estimate before the mock request and reports a later synthetic expense using integer microdollars.

All amounts below are invented USD test data, not prices or real charges. The estimated maximum is 1 whole cent. The observed fictional cost is 4,500 integer microdollars. One cent is 10,000 microdollars.

## Run from the integration source checkout

Use CPython 3.12. From the root of an approved source checkout:

```sh
cd resource-examples
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install --require-hashes -r requirements.txt
python -m spend_guard search-content --scenario allowed
python -m spend_guard search-content --scenario denied
python -m spend_guard search-content --scenario approval
python -m spend_guard search-content --scenario provider_timeout
python -m spend_guard search-content --scenario overage
python -m unittest -v
```

The installation retrieves the exact pinned public wheel. All demo execution is offline; no account, model call, provider SDK, remote operation or credentials are needed. There is no payment execution.

## Expected results

| Scenario | Status | Mock operation runs | Observed fictional charge |
|---|---|---|---|
| allowed | REPORTED | Yes | 4,500 micros |
| denied | DENIED | No | None |
| approval | REQUIRES_APPROVAL | No | None |
| provider_timeout | PROVIDER_UNCERTAIN | Yes, timeout | Unknown |
| overage | OVERAGE_REPORTED | Yes | 10,001 micros |

A timeout never proves zero cost. The demo does not retry the provider or report an invented failure. A known overage is recorded and escalated rather than hidden. For every scenario the response sets simulation to true and paymentExecutionAllowed to false. A report acknowledgement is not a payment or necessarily verified evidence.

The local examples passed all 84 checks across seven resource patterns and 12 scripted scenarios on CPython 3.12 using the exact published SDK wheel, including check/report uncertainty and unverified claims. The test forbids network sockets and HTTP opener creation. It tests the fictional workflow, not interoperability with live services.

## Before a real integration

Bound result count, retrieval depth and requested content outputs. Identify which request and usage records establish final cost including optional contents or repeated queries. Ensure licensed data and retrieval outputs are used within permitted terms.

Compare existing query/result controls, account usage limits and usage records before adding an independent job-level check. A spending check alone cannot stop an agent from bypassing it using independent credentials. This stateless demo has no durable idempotency, monetary ledger or billing authority. Live operation would require permission, durable request and evidence correlation, provider-enforced limits, separately validated pricing and an appropriately authorized integration.
