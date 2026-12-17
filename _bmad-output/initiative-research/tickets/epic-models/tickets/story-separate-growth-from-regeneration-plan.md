---
title: Separate growth from regeneration
ticket: 3
status: in-review
files:
- _bmad-output/initiative-research/tickets/epic-models/epic-models.md
- _bmad-output/initiative-research/tickets/epic-models/tickets/tickets.toml
- evidence/growth.csv
- growth/README.md
- growth/index.html
- lean/Audit.lean
- lean/Chromatin.lean
- lean/README.md
- tests/growth_browser.py
- tests/test_growth.py
- tools/model.py
- tools/proofs.py
covers:
- E03-REQ-03
okrs:
- OKR-3
invariants:
- INV-1
context:
- _bmad-output/initiative-research/initiative-research.md
---

## Plan

Prove crossover and identification conditions for skeletal muscle and exhibit rival explanations for cardiac scarring.

## Acceptance

Audit all Lean results. Check exact synthetic scenarios, degenerate cases and interactive predictions.

## Evidence

make verify passed with 24 audited results, including 12 new theorems, and 13 tests. The two Boolean results have no axiom dependencies. python3 tests/growth_browser.py with the server described in growth/README.md passed both presets, endpoints, a zero count, mobile width and reverse crossing. The 24 rows in evidence/growth.csv are synthetic. No pooled effect estimate or causal attribution follows.
