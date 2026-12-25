# Fictional quote and report exercises

Try these through the standalone protocol test, or through a supported client after its own successful native discovery. Use only made-up names, IDs and amounts. Do not call a provider, send external requests, or buy resources. MCP's `ALLOWED` result from this fixture is purely a simulated policy classification.

The fixture checks whole USD cents. It allows 1–100 cents, marks requests of 101–500 cents as approval-required, and denies larger amounts. Expense results can be reported in whole cents or integer millionths of a dollar. A fresh fixture loses previous state when its process exits.

## Exercise 1 — a fictional metered API

Call `check_spend` with a one-cent quote.

```json
{"amountCents":1,"merchant":{"name":"Fictional API"},"purpose":"Estimate synthetic data retrieval","idempotencyKey":"fictional-api-001"}
```

Expected `simulatedDecision: ALLOWED`, `simulatedMaxCents: 1`, `paymentExecutionAllowed: false`. Save the returned `checkId`, not the illustrative ID below. Then record a mock expense of 1,000 microdollars, or $0.001, while the quote was $0.01.

```json
{"checkId":"demo_1","outcome":"paid","paidMicros":1000}
```

Expected `simulatedDecision: REPORTED`, `paymentExecutionAllowed: false`. This is a fictional outcome record, not payment execution. Repeat the exact report with unchanged arguments to learn idempotency, or change the reported amount under the same ID to observe conflict refusal. Do not retry changed terms.

## Exercise 2 — approval-required

```json
{"amountCents":101,"merchant":{"name":"Fictional compute provider"},"purpose":"Simulated larger resource quote","idempotencyKey":"fictional-compute-001"}
```

Expected `REQUIRES_APPROVAL` and no real payment authorization. Stop here. This fixture does not process approvals.

## Exercise 3 — policy denial

```json
{"amountCents":501,"merchant":{"name":"Fictional research service"},"purpose":"Test oversized synthetic expense","idempotencyKey":"fictional-research-001"}
```

Expected `DENIED` with no payment execution. Stop. Missing, malformed or inconsistent results must also stop; an agent must not invent an approval.

## Host-independent test

Use the [runnable smoke](../../ide-mcp/VERIFICATION.md) to verify these behaviors without an editor session or authorized model account.
