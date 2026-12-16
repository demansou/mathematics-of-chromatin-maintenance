---
covers:
- E01-REQ-01
files:
- .gitignore
- AGENTS.md
- CONTRIBUTING.md
- LICENSE
- README.md
- _bmad-output/architecture.md
- _bmad-output/charter.md
- _bmad-output/decisions.md
- _bmad-output/initiative-repository/initiative-repository.md
- _bmad-output/initiative-repository/tickets/epic-foundation/epic-foundation.md
- _bmad-output/initiative-repository/tickets/epic-foundation/tickets/tickets.toml
- _bmad-output/initiative-repository/tickets/epic-verification/epic-verification.md
- _bmad-output/initiative-repository/tickets/epic-verification/tickets/tickets.toml
- _bmad-output/initiative-repository/tickets/tickets.toml
- _bmad-output/initiative-research/initiative-research.md
- _bmad-output/initiative-research/tickets/epic-atlas/epic-atlas.md
- _bmad-output/initiative-research/tickets/epic-atlas/tickets/tickets.toml
- _bmad-output/initiative-research/tickets/epic-inference/epic-inference.md
- _bmad-output/initiative-research/tickets/epic-inference/tickets/tickets.toml
- _bmad-output/initiative-research/tickets/epic-models/epic-models.md
- _bmad-output/initiative-research/tickets/epic-models/tickets/tickets.toml
- _bmad-output/initiative-research/tickets/epic-sources/epic-sources.md
- _bmad-output/initiative-research/tickets/epic-sources/tickets/tickets.toml
- _bmad-output/initiative-research/tickets/tickets.toml
- _bmad-output/prd.md
- tools/bmad/CONTRIBUTORS.md
- tools/bmad/LICENSE
- tools/bmad/README.md
- tools/bmad/frontmatter.py
- tools/bmad/spec_lint.py
- tools/bmad/tickets.py
- tools/work.py
status: in-review
ticket: 1
title: Establish public research governance
okrs:
- OKR-1
invariants:
- INV-1
context:
- _bmad-output/initiative-repository/initiative-repository.md
---

## Plan

Set up local governance for the public repository. Track GitHub provisioning separately under 1.2.

## Acceptance

Check official ticket scripts, trace both initiatives and verify the local remote configuration.

## Evidence

make board and the BMAD specification linter passed for two initiatives and six epics. Compared tickets.py, frontmatter.py and spec_lint.py with cmp against the official raw files at 466d3822ba28eeff215d08a52500b2aa4df06cf3. All matched. git remote get-url origin returned the approved demansou HTTPS destination. GitHub denied createRepository. Publication tracked under repository 1.2.
