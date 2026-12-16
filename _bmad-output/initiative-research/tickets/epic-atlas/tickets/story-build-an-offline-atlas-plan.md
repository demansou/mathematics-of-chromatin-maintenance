---
title: Build an offline atlas
ticket: 1
status: in-review
files:
- atlas/README.md
- atlas/index.html
- atlas/template.html
- atlas/transfer.json
- atlas/works.json
- tools/atlas.py
- tools/collect.py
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

Expose directional references and mechanism analogies with transparent ranks and failure conditions.

## Acceptance

Rebuild the graph offline and test filters, rankings and citation directions.

## Evidence

python3 tools/check.py reproduced the HTML from the snapshot. python3 tests/browser.py against local HTTP port 3089 passed filtering, linked SVG navigation and mobile width. Cardiac seed returned 47 references and 25 citing works. The two seeds share 17 references. No automated biological interpretation.
