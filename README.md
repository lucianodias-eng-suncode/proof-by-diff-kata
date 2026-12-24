# Proof-by-Diff Kata

**Documents, English · Português · Français:** [Project brief](proof-by-diff-kata-dec-2026.pdf) · [User manual](docs/proof-by-diff-kata-manual-dec-2026.pdf) · [Quick guide](docs/proof-by-diff-kata-quick-guide-dec-2026.pdf)

**Four small reliability and security katas where a test must fail on the broken code and pass on the fixed code.**

[![CI](https://github.com/lucianodias-eng-suncode/proof-by-diff-kata/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/lucianodias-eng-suncode/proof-by-diff-kata/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

> **MVP kit:** [download the zip](https://github.com/lucianodias-eng-suncode/proof-by-diff-kata/releases/latest/download/proof-by-diff-kata.zip) · **[User guide](docs/USER-GUIDE.md)**

## Overview

- **Problem:** Teams review fixes by opinion: nobody shows that the test would have caught the bug.
- **Solution:** Each kata holds broken code, fixed code, a proof test and a short explanation; the runner accepts it only when the proof fails before the fix and passes after it.
- **Evidence:** CI verifies all four katas on three operating systems.

## Architecture

```mermaid
flowchart LR
  B[broken/] --> T{proof test} -->|must fail| V[verify]
  F[fixed/] --> T -->|must pass| V
  W[WHY.md] --> V --> R[report / exit code]
```

## Quick start

Requires Python 3.11 or newer.

```bash
python3 -m runner verify
```

## Languages

Runner messages in English (default) and French, picked from the operating system language; `--lang en|fr` overrides. Kata texts are in English.

## Tests

```bash
python3 -m unittest discover -s tests -t .
```

## Limits

- Teaching material, not production code; the idempotency kata keeps keys in memory.
- The runner executes Python files: review contributed katas before running them.
- One language (Python) in this version.

## Verify the download

```bash
gh attestation verify proof-by-diff-kata.zip --repo lucianodias-eng-suncode/proof-by-diff-kata
```

## About

SUN CODE .dev Solutions. A free, technological and educational project, open to dialogue: contact@digitalprojects.dev. Provided as is, under the MIT license.
