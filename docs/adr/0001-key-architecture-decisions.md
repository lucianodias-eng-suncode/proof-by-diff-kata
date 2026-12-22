# ADR 0001: key architecture decisions

Status: accepted (December 2026)

## Context

Teams review fixes by opinion: nobody shows that the test would have caught the bug.

## Decisions

- **Broken and fixed side by side.** The diff is the lesson.
- **Proof in both directions.** A test that never fails proves nothing.
- **No accounts or scores.** The repository and CI are enough.

## Consequences

- Teaching material, not production code; the idempotency kata keeps keys in memory.
- The runner executes Python files: review contributed katas before running them.
- One language (Python) in this version.
