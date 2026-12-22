# 02-secrets-and-sinks

## Symptom

A token appears in the log, and a crafted user name creates a fake log entry.

## Mechanism

Untrusted and secret values are written straight into a sink.

## Meta-lesson

Decide what each sink may receive: redact secrets and neutralize control characters.
