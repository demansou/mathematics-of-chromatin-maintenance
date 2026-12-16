---
title: Bound residual signal
ticket: 1
status: in-review
files:
- lean/Audit.lean
- lean/Chromatin.lean
- lean/README.md
- lean/lake-manifest.json
- lean/lakefile.toml
- lean/lean-toolchain
covers:
- E03-REQ-01
okrs:
- OKR-3
invariants:
- INV-1
context:
- _bmad-output/initiative-research/initiative-research.md
---

## Plan

Prove dilution bounds, characterize a counterexample and model a maintenance step.

## Acceptance

Compile with pinned Mathlib and audit every theorem using Lean.

## Evidence

make proofs with Lean 4.36.0 and Mathlib fc4f59e passed all 12 theorem audits. Only propext, Classical.choice and Quot.sound were reported. These are conditional statements.
