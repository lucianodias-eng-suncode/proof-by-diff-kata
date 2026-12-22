# 03-idempotency-and-retries

## Symptom

A network retry charges the customer twice.

## Mechanism

The operation has no memory of the request it already executed.

## Meta-lesson

Any call that can be retried needs an idempotency key tied to its payload. A real system stores it durably and atomically.
