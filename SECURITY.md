# Security

## Reporting a vulnerability

Report it privately to contact@digitalprojects.dev. Please include the steps to reproduce, the affected commit and the impact you see. Do not open a public issue first. Reports are answered in good faith. There is no bug bounty program.

## Supported versions

Only the latest commit on `main` is maintained.

## Scope

In scope: The code in `runner/`.

Out of scope (documented limits, not vulnerabilities):

- Teaching material, not production code; the idempotency kata keeps keys in memory.
- The runner executes Python files: review contributed katas before running them.
- One language (Python) in this version.

## Design

Standard library only, no network. Kata names are checked against the folder list before any file is read. The runner executes the kata code in this repository, so only run katas you trust.
