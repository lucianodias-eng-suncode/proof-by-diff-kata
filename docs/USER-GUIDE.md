# Proof-by-Diff Kata: user guide

For developers and students who want to practise proving that a fix works.

## Get the kit

1. Download [proof-by-diff-kata.zip](https://github.com/lucianodias-eng-suncode/proof-by-diff-kata/releases/latest/download/proof-by-diff-kata.zip) and unzip it.
2. You need Python 3.11 or newer.

## Start

Open a terminal in the unzipped folder:
```bash
python3 -m runner list
python3 -m runner diagnose 01-boundaries-and-assertions
```
The second command shows why the broken version fails. On Windows use `py`.

## Solve

Edit `katas/<name>/fixed/solution.py` from a copy of the broken one, then run:
```bash
python3 -m runner verify
```
`PROVEN` means the test fails on the broken code and passes on yours.

## Understand

```bash
python3 -m runner explain 02-secrets-and-sinks
python3 -m runner report
```
`report.html` summarizes all katas.

## Help

Open an issue at https://github.com/lucianodias-eng-suncode/proof-by-diff-kata/issues or write to contact@digitalprojects.dev. Do not send personal data.
