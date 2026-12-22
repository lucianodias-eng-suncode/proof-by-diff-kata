# 04-observability-and-diff

## Symptom

Jobs fail and nothing shows it; callers receive an empty result.

## Mechanism

A broad except hides the error and records nothing.

## Meta-lesson

Every failure path leaves a structured event and reaches the caller.
