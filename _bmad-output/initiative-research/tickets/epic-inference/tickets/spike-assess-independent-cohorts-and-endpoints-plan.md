---
title: Assess independent cohorts and endpoints
ticket: 3
status: in-review
files:
- README.md
- _bmad-output/initiative-research/tickets/epic-inference/epic-inference.md
- _bmad-output/initiative-research/tickets/epic-inference/tickets/tickets.toml
- evidence/replication.md
- evidence/screen.csv
- evidence/search.json
- tests/test_screen.py
- tools/search.py
covers:
- E04-REQ-02
okrs:
- OKR-4
invariants:
- INV-1
context:
- _bmad-output/initiative-research/initiative-research.md
---

## Plan

Review all citing works and search beyond the citation graph. Compare the closest primary reports to C1 and S1.

## Acceptance

Test exact snapshot coverage, classify evidence and preserve incomplete assessments with source locators.

## Evidence

The 2026-12-16 Europe PMC search returned 29 records. The replay with python3 tools/search.py found zero additions, removals or metadata changes. The union with 36 citing records has 60 rows including two seeds. See evidence/screen.csv for study-level decisions and evidence/replication.md for limitations. No independent repeat established. Two chapters unresolved. make verify passed eight tests and twelve theorem audits. Reproduce the scope check with make scope BASE=134f7b6.
