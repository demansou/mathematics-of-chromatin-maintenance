---
title: Audit every change
ticket: 1
status: in-review
files:
- .github/workflows/verify.yml
- Makefile
- requirements-dev.txt
- tests/test_baseline.py
- tools/check.py
- tools/proofs.py
- tests/browser.py
covers:
- E02-REQ-01
okrs:
- OKR-2
invariants:
- INV-1
context:
- _bmad-output/initiative-repository/initiative-repository.md
---

## Plan

Check ticket scopes, evidence, model outputs and proof dependencies locally and on GitHub.

## Acceptance

Run make verify and compare the review scopes against the PR base.

## Evidence

make verify passed locally with four regression tests, exact regeneration, two clean initiative traces, eight linted specifications and 12 Lean results. Reproduce scope with make scope BASE=17a9c82. Hosted CI awaits publication.
