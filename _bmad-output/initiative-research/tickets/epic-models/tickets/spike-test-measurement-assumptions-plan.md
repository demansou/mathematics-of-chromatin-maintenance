---
title: Test measurement assumptions
ticket: 2
status: in-review
files:
- evidence/sensitivity.csv
- evidence/trajectories.csv
- tools/model.py
covers:
- E03-REQ-02
okrs:
- OKR-3
invariants:
- INV-1
context:
- _bmad-output/initiative-research/initiative-research.md
---

## Plan

Explore sensitivity of inferred signal to heterogeneous tissue weights.

## Acceptance

Recompute exact thresholds and check illustrative trajectories independently.

## Evidence

make check matched both generated CSVs. Tests verify dilution feasibility on 21 scenarios and interval-two deficits of 3/4, 1 and 7/8. No fitted parameters.
