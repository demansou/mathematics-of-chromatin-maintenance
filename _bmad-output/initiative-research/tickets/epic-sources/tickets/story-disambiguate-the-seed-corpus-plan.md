---
title: Disambiguate the seed corpus
ticket: 1
status: in-review
files:
- evidence/README.md
- evidence/claims.json
covers:
- E01-REQ-01
okrs:
- OKR-1
invariants:
- INV-1
context:
- _bmad-output/initiative-research/initiative-research.md
---

## Plan

Attribute claims to primary sources with tissue, age, uncertainties and contrary findings.

## Acceptance

Check cited locators, validate metadata and separate unresolved records.

## Evidence

python3 tools/check.py validated seven claims. Compared C1 and C2 to the original PMC4833330 discussion and Fig. 4, C3 to Fig. 5, S1 to the published abstract, and A1 to the PLOS byline and abstract. The separate byline remains unlinked.
