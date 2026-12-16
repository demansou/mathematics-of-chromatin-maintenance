---
title: Publish through GitHub
ticket: 2
status: in-review
files:
- _bmad-output/initiative-repository/tickets/epic-foundation/tickets/story-publish-through-github-plan.md
covers:
- E01-REQ-02
okrs:
- OKR-1
invariants:
- INV-1
context:
- _bmad-output/initiative-repository/initiative-repository.md
---

## Plan

Create the public remote, submit the baseline PR and merge after successful checks.

## Acceptance

Check public ownership, PR status, GitHub Actions and main commit.

## Evidence

The owner provisioned the public [demansou repository](https://github.com/demansou/mathematics-of-chromatin-maintenance). The first publication set main to 67d7455 and research/baseline to b130123.

[PR #1](https://github.com/demansou/mathematics-of-chromatin-maintenance/pull/1) merged after the [pull request checks](https://github.com/demansou/mathematics-of-chromatin-maintenance/actions/runs/49707132434) passed. The [main checks](https://github.com/demansou/mathematics-of-chromatin-maintenance/actions/runs/49707346805) passed at 92111c27862e1495acc391d8196009fe8527049a. The merge tree matched the reviewed branch. The proof audit covered 12 Lean results. Scientific review remains independent.

Reproduce from a full checkout with the pinned dependencies installed.

```sh
gh repo view demansou/mathematics-of-chromatin-maintenance --json visibility,owner
gh pr view 1 --json state,mergeCommit
gh run view 49707132434 --json conclusion,headSha
gh run view 49707346805 --json conclusion,headSha
git diff --exit-code b130123 92111c2
git merge-base --is-ancestor 92111c2 origin/main
make verify
```
