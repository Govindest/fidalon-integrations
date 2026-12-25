# Budget a remote compute job

This offline teaching example uses the public [Fidalon Python SDK 0.2.1](https://pypi.org/project/fidalon/0.2.1/) and a fictional resource operation. It is provider-neutral and does not represent any official integration or commercial agreement.

## Fictional workflow

An agent plans to compute a fictional matrix summary. The estimate is checked before the pretend invocation, and a fictional observed runtime expense is reported only after completion evidence.

All amounts below are invented USD test data, not prices or real charges. The estimated maximum is 4 whole cents. The observed fictional cost is 26,500 integer microdollars. One cent is 10,000 microdollars.

## Run from the integration source checkout

Use CPython 3.12. From the root of an approved source checkout:

```sh
cd resource-examples
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install --require-hashes -r requirements.txt
python -m spend_guard compute-job --scenario allowed
python -m spend_guard compute-job --scenario denied
python -m spend_guard compute-job --scenario approval
python -m spend_guard compute-job --scenario provider_timeout
python -m spend_guard compute-job --scenario overage
python -m unittest -v
```

The installation retrieves the exact pinned public wheel. All demo execution is offline; no account, model call, provider SDK, remote operation or credentials are needed. There is no payment execution.

## Expected results

| Scenario | Status | Mock operation runs | Observed fictional charge |
|---|---|---|---|
| allowed | REPORTED | Yes | 26,500 micros |
| denied | DENIED | No | None |
| approval | REQUIRES_APPROVAL | No | None |
| provider_timeout | PROVIDER_UNCERTAIN | Yes, timeout | Unknown |
| overage | OVERAGE_REPORTED | Yes | 40,001 micros |

A timeout never proves zero cost. The demo does not retry the provider or report an invented failure. A known overage is recorded and escalated rather than hidden. For every scenario the response sets simulation to true and paymentExecutionAllowed to false. A report acknowledgement is not a payment or necessarily verified evidence.

The local examples passed all 84 checks across seven resource patterns and 12 scripted scenarios on CPython 3.12 using the exact published SDK wheel, including check/report uncertainty and unverified claims. The test forbids network sockets and HTTP opener creation. It tests the fictional workflow, not interoperability with live services.

## Before a real integration

Choose resource class, job bounds and timeout before starting. Match the intended job to a unique invocation record, and establish what metering persists after the client disconnects or a job is canceled.

Compare cloud-native resource limits, cancellation and cost reporting before adding an application-level job limit. A spending check alone cannot stop an agent from bypassing it using independent credentials. This stateless demo has no durable idempotency, monetary ledger or billing authority. Live operation would require permission, durable request and evidence correlation, provider-enforced limits, separately validated pricing and an appropriately authorized integration.
