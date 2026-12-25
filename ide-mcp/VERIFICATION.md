# Local test results — December 25, 2026

From a new temporary project on macOS, installed the 98 dependency records in the exact public npm lock using npm ci offline with installation scripts disabled, using cache populated by an earlier fresh public registry download of fidalon-mcp@0.2.1. The public tarball SHA-256 matched its approved release digest 2397e47814302ef753b0972cee4c40509ad915b16b8009c16ca60dd8b482e6da. Node 24.16.0/npm 11.13.0.

All four example configuration command shapes passed MCP protocol 2025-03-26 discovery of check_spend and report_spend, plus seven behaviors each (28 checks). Allowed, identical retry, conflicting retry rejection, approval requirement, denial, simulated microdollar report and conflicting report rejection passed.

The direct demo printed simulated ALLOWED and REPORTED. Visual Studio Code 1.143.1 saved the local stdio definition through its CLI in a disposable profile. No interactive discovery, native model session or editor tool invocation was verified. No payment occurred. The Core MCP Registry entry does not establish an editor marketplace listing.
