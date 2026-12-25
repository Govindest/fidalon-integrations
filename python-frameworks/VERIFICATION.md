# Local test results — December 25, 2026

The seven fictional resource examples were tested in a clean CPython 3.12.13 environment on macOS. The dependency consistency check passed for 116 distributions.

Exact direct pins: public fidalon 0.2.1, LangChain 1.7.1, LangGraph 1.3.6, CrewAI 1.15.54, pydantic-ai-slim 2.84.0. All 72 integration checks passed (18 per framework), including each of 12 simulated patterns for research-search and an allowed run for each other fictional resource type. The runner denies socket connections and DNS lookup, disables framework telemetry and uses no external model, provider or payment calls.

The shared resource-only suite passed all four unit test methods, including 84 provider/scenario subtests (7×12) in a fresh environment using the exact hash-pinned public wheel. The public Fidalon SDK serializes requests but only the mock transport runs. These are local fixture examples, not production safety, vendor compatibility or independent customer activation.
