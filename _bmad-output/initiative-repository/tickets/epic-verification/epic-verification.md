---
type: epic
title: Reproducible delivery
parent: initiative-repository
covers: [CAP-2]
okrs: [OKR-2]
invariants: [INV-1]
sources: [_bmad-output/initiative-repository/initiative-repository.md]
risk: medium
refined: true
---

# Reproducible delivery

## Outcome

Check ticket scopes, evidence, model outputs and proof dependencies locally and on GitHub.

## OKRs

OKR-2 in the parent initiative.

## Requirements

- **E02-REQ-01 (OKR-2)** — The project shall check ticket scopes, evidence, model outputs and proof dependencies locally and on GitHub.

## Story Coverage Matrix

| Ticket | Outcome | Requirement |
|---|---|---|
| 2.1 | Audit every change | E02-REQ-01 |
| 2.2 | Trace claims to verification commands | E02-REQ-01 |

## Done when

- Run make verify and compare the review scopes against the PR base.
