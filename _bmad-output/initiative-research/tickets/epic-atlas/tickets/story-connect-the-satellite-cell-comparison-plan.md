---
title: Connect the satellite cell comparison
ticket: 2
status: in-review
files:
- _bmad-output/initiative-research/tickets/epic-atlas/epic-atlas.md
- _bmad-output/initiative-research/tickets/epic-atlas/tickets/tickets.toml
- atlas/README.md
- atlas/index.html
- atlas/transfer.json
- evidence/README.md
- evidence/claims.json
- tests/browser.py
- tools/atlas.py
- atlas/template.html
covers:
- E02-REQ-01
okrs:
- OKR-2
invariants:
- INV-1
context:
- _bmad-output/initiative-research/initiative-research.md
---

## Plan

Link the satellite cell study to the mature fiber study and record cardiac observations with causal limits.

## Acceptance

Verify figure locators, the curated comparison, frozen record integrity and atlas navigation.

## Evidence

Checked PMC8187366 Fig. 3j–k and PMC4833330 Figs. 2 and 4 with their Results text. Recorded different tissue sampling for C1 and C2. make check reproduced the atlas with 112 records, 441 indexed edges and 10 curated links. python3 tests/browser.py with the documented localhost server passed the R1–S1 navigation check. The 111-work OpenAlex snapshot is unchanged.
