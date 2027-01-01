# Mathematics of Chromatin Maintenance

[![Verification](https://github.com/demansou/mathematics-of-chromatin-maintenance/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/demansou/mathematics-of-chromatin-maintenance/actions/workflows/verify.yml) · [Workflow](.github/workflows/verify.yml) · [Research guide](#research-guide)

**Can average muscle fiber size increase while total fiber area decreases?**

I’m Daniel, a software engineer seeking independent validation of my analysis. I use AI assistance to turn published claims into explicit assumptions, executable tests and Lean proofs. I welcome checks of the assumptions and counterexamples from people familiar with the experiments.

## Reproduce the checks

Use Python 3.12, Node.js 22+, Git, Make and Elan with the [pinned Lean version](lean/lean-toolchain). Install dependencies in a virtual environment with `python -m pip install -r requirements-dev.txt`. Run `make cache` once before verification. Tests use the checked-in evidence and models. [Browser checks](CONTRIBUTING.md) run separately.

```sh
make verify
```

A zero exit code means the enabled tests and proof checks passed. A failure means a check needs investigation. Skipped checks and missing observations remain unverified. CI does not rerun NoFake or establish a biological mechanism.

## Acceptance criteria

| Stage | What to check | Evidence |
| --- | --- | --- |
| Specification | Keep cell populations and endpoints aligned when comparing studies. | [Source claims](evidence/claims.json) · [Cohort review](evidence/replication.md) |
| Formal verification | With linear mixing, nonnegative signals, scar weight ≤ 0.1 and total signal ≤ 0.2, intact signal must be ≤ 2/9. | [Assumptions](lean/README.md) · [residual_bound](lean/Chromatin.lean) |
| Validation | Reproduce the synthetic reversal in mean and total area. | [Growth tests](tests/test_growth.py) · [Model](growth/README.md) |
| Unverified | Does the reversal occur in a matched cohort? | [Evidence review](evidence/README.md). No NoFake figure audit is implemented. |

## Research guide

**Can larger muscle fibers hide incomplete repair?**

[Explore the interactive model](growth/index.html) · [Read the mathematical argument](growth/README.md) · [Examine the cardiac evidence](growth/README.md#what-caused-the-heart-scar)

In one synthetic example, mean fiber area rises by 8.33% while total fiber area falls by 18.75%. The model shows why counts matter. The two motivating mouse studies examined different cell populations. Whether this reversal occurs in a matched cohort remains open.

## Can tissue composition explain a lower protein signal?

Nicolas Valenzuela and colleagues [reported](https://pmc.ncbi.nlm.nih.gov/articles/PMC4833330/) at least 80% less MnSOD in a region of mouse heart where scar occupied at most 10% of the sampled tissue by volume. A second [first-author study](https://doi.org/10.1242/jcs.200642) found that skeletal muscle lacking the histone chaperone HIRA showed early transcriptional changes and later pathology.

This independent, AI-assisted project asks what follows from those observations and which rival explanations remain possible. The cited authors have no implied role in or endorsement of this project.

**What initiated the cardiac scar remains unresolved.** The protein calculation below addresses an assay measurement. A separate Lean counterexample shows why membrane injury and a scar can occur together under different causal explanations.

If scar contributes at most 10% of the effective measurement weight, a linear mixture bounds intact-region signal at **2/9 of control**. But volume and measurement weight can differ. At 10% scar volume a hypothetical 36-fold relative contribution to the denominator could give exactly the same aggregate signal with unchanged intact tissue and no scar signal. The [24 Lean results](lean/README.md) establish conditional mathematics. Neither hypothetical weight nor intact-region abundance was measured here.

| Explore | What to look for |
|---|---|
| [Research atlas](atlas/index.html) · [Methods](atlas/README.md) | Download the HTML file and open locally. Search 112 works, 441 directed citations and ten curated connections. |
| [Published evidence](evidence/README.md) | Trace nine claims to their sources, including the negative ROS comparison. |
| [UH research record](evidence/dissertation.md) | See which findings overlap the December 2016 university work. |
| [Independent replication review](evidence/replication.md) | Compare 60 records, including a muscle stem cell study beyond the original citation screen. |
| [Seven hypotheses](hypotheses/README.md) | Examine alternatives, falsifiers and missing evidence. |
| [Model source](lean/Chromatin.lean) · [Simulations](tools/model.py) | Compare exact bounds with synthetic histories of equal total burden. |
| [Research charter](_bmad-output/charter.md) · [Decisions](_bmad-output/decisions.md) | Follow the BMAD program and its limitations. |

## Reproduce

Use Python 3.12, Node 22+, Git, Make and Elan. The initial cache download needs network access.

```sh
python3 -m pip install -r requirements-dev.txt
make cache
make verify
```

See [contributing](CONTRIBUTING.md) for scope checks, the official BMAD ticket utilities and the review process. Inspired by [Mathematics of Hearing Recovery at 1de4656](https://github.com/demansou/mathematics-of-hearing-recovery/tree/1de4656a664d526236e64e9699b0ca05bfd8d716). Original contributions use the [MIT license](LICENSE). OpenAlex metadata is CC0. [BMAD credits](tools/bmad/README.md) and third-party research rights remain separate.

Exploratory research only. No clinical advice or validated predictive model.
