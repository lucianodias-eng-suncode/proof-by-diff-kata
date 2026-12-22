# 01-boundaries-and-assertions

## Symptom

The first page skips the first items and page 0 silently returns data.

## Mechanism

The page number is used as a zero-based index and the input is never checked.

## Meta-lesson

Write the boundary cases first: first page, last page, zero and negative.
