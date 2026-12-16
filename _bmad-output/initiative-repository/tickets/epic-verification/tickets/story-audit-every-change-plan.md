---
title: Audit every change
ticket: 1
status: in-progress
files:
- .github/workflows/verify.yml
- Makefile
- requirements-dev.txt
- tests/test_baseline.py
- tools/check.py
- tools/proofs.py
covers:
- E02-REQ-01
---

## Plan

Check ticket scopes, evidence, model outputs and proof dependencies locally and on GitHub.

## Acceptance

Run make verify and compare the review scopes against the PR base.
