# Can larger fibers hide incomplete repair?

**Yes, in a simple model.** Consider 100 equal reference fibers. Suppose 50 survive and each is now 25% larger. Another 25 fibers return at three quarters of reference size. The 75 present fibers occupy 81.25 units of area. Their mean is **8.33% larger**, yet the total is **18.75% smaller** than at baseline. Missing fibers have disappeared from the denominator of the mean.

[Open the offline explorer](index.html) · [Exact examples](../evidence/growth.csv) · [Lean proofs](../lean/Chromatin.lean) · [H7 register](../hypotheses/register.json)

These are invented values for a mathematical counterexample. Neither paper below reports this combination.

## Two observations with different denominators

| Published result | What remains unknown |
|---|---|
| [Valenzuela et al. (2017)](https://doi.org/10.1242/jcs.200642), abstract, S1. Mouse skeletal myofibers lacking HIRA showed hypertrophy, membrane perforation and oxidative damage at six months. | How much of the size contrast reflects growth of individual survivors versus selective loss of smaller fibers? |
| [Esteves de Lima et al. (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8187366/), Fig. 3j–k, R1. After Hira loss in satellite cells, the authors report impaired formation of large fibers during regeneration. At 28 days the size distribution uses percentages of total counted fibers, with three mice per group. | How many lost units returned? The distribution alone does not give the original number at risk. |

The populations, timing and injury contexts differ. One concerns mature fibers and the other a source of regenerative cells. Neither supplies the parameters of a common response curve. H7 is an independent prediction to test in a **single, comparable setting**. It does not assume that the satellite cell result reflects a change in replacement number.

## Account for the missing units

At a fixed follow-up, normalize summed fiber cross-sectional area by baseline fiber count times a common reference area per fiber. Use comparable sections and define the reference population before observing outcomes.

| Symbol | Meaning | Domain |
|---|---|---|
| d | Fraction of original units initially lost | 0 to 1 |
| g | Mean survivor area relative to reference | positive |
| p | Fraction of lost units replaced by follow-up | 0 to 1 |
| s | Mean replacement area relative to reference | positive when replacements exist |

Each baseline unit contributes at most one profile. Surviving and replacement profiles are disjoint. The normalized total area, count and observed mean are

$$A(d)=(1-d)g+dps,\qquad N(d)=1-d+dp,\qquad \bar a=A/N\quad(N>0).$$

When N is zero, mean size is undefined. For N positive, a mean above one and total below one occur exactly when **N < A < 1**. Area excludes non-fiber tissue. It does not measure strength, volume or functional recovery. Branching, fusion, changing section geometry or unstable reference counts can break this accounting.

### When does the advantage change sign?

Compare two groups at the same d and follow-up, with comparison parameters indicated by subscript 0. Assume a positive survivor advantage G = g − g₀ and a positive deficit in replacement area per lost unit L = p₀s₀ − ps. Then

$$A-A_0=G-d(G+L),\qquad d_* = \frac{G}{G+L}.$$

The first group has less total area **if and only if** d exceeds d∗. Equality holds only at d∗. The threshold is strictly inside (0,1). A single crossover requires stable parameters across the loss range. If either advantage is zero, equality can move to an endpoint. If both vanish the lines coincide.

The explorer holds the reference at g₀ = p₀ = s₀ = 1. Its initial example crosses at 2/7, about 28.57% initial loss. This is an illustration, **not a biological threshold**. The proof allows imperfect recovery in both groups.

### What else has to be measured?

Two different known loss shares identify g and the product ps under the fixed-parameter model. Even measurements of the entire curve cannot generally separate p and s.

| Synthetic case at d = 1/2, g = 5/4 | p | s | A | N | Mean |
|---|---:|---:|---:|---:|---:|
| Fewer replacements | 1/2 | 3/4 | 13/16 | 3/4 | 13/12 |
| Smaller replacements | 3/4 | 1/2 | 13/16 | 7/8 | 13/14 |

The same area curve can therefore accompany **opposite changes in mean size**. With a known positive d, the count identifies p = (N − 1 + d)/d. If p is positive, the product then identifies s. Near zero loss, small count errors are amplified by 1/d. At p = 0 there are no replacement profiles whose size could be estimated.

For a simple time extension let k be the fraction of vacant units restored in one interval, with 0 ≤ k ≤ 1. Updating p to p + k(1 − p) preserves its bounds. Holding sizes and d fixed, the gain in area is dsk(1 − p). If observed changes also reflect growth of new fibers, the gain no longer isolates restoration.

## How to challenge H7

1. Define a single population, follow-up, reference geometry and comparison group. Independently document initial loss and counts. Estimate each animal’s quantities before making group comparisons. Fibers within a mouse are not independent mice.
2. Use independent calibration data to estimate survivor and replacement contributions. If the uncertainty allows G ≤ 0 or L ≤ 0, the crossover prediction is unresolved. Evidence ruling out either positive sign challenges H7.
3. Before assessing held-out data, fix measurement error margins, sampling uncertainty and a range of plausible thresholds. For example, with simultaneous positive bounds on G and L, the smallest possible threshold uses the lowest G and highest L. The largest uses the opposite pair.
4. Predict a positive contrast below that range and a negative one above it. A resolved opposite sign outside the range or multiple crossings challenges the stable-parameter model. A point inside the uncertainty range is inconclusive. Do not infer an observed crossover from extrapolation alone.

The two motivating studies do not permit this test. Delayed maturation, selective survival and severity-dependent cell recruitment are competing explanations. No threshold, margin or human outcome has been validated.

## What caused the heart scar?

**The initiating cause of focal scarring remains unresolved.** The skeletal model above addresses a different tissue and question. The [2016 cardiac study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4833330/) reports several distinct observations.

- **Fig. 2, C4.** At 25 days four of five knockout mice had dye-positive cardiomyocytes, indicating compromised membrane integrity. Three of those four had visible surface scars. A cross-sectional comparison at several ages cannot show that a particular injured patch became a scar.
- **Fig. 4E, C1.** MnSOD was reduced in a scar-bearing right ventricular region. The [dilution bound](../lean/README.md) concerns how a protein signal mixes across tissue. It gives no causal direction.
- **Fig. 4F–J, C2.** The ROS comparison used **non-scarred** tissue from both ventricles combined. It detected no group difference. A separate stain showed focal nitrotyrosine positivity in two of six knockout hearts. These measurements do not directly compare ROS and MnSOD in the same lesions.

### Two causal stories, one observation table

Let U denote an underlying local condition, V susceptibility, M membrane damage and Y scar formation. All are binary. In both hypothetical systems M = U under ordinary observation.

| Model | Outcome rule | Observed outcome | Hypothetical outcome at U = V = 1 if M alone were set to 0 |
|---|---|---|---|
| Damage mediates the effect | Y = M AND V | U AND V | 0 |
| Damage and scar share a cause | Y = U AND V | U AND V | 1 |

Lean proves that even knowing the complete natural response table in this model class cannot always determine the last column. This counterexample concerns the causal role of damage downstream of an underlying condition. It does not dispute the published genetic comparison or show that either toy system describes the mice. Dye uptake is a marker, not the damage variable itself.

Following the same regions over time could test temporal ordering. Distinguishing mediation from a shared cause additionally requires independent variation in damage with a justified account of confounding and other pathways. Neither the size crossover nor the MnSOD weight calculation supplies that information.

## Reproduce

Run `make verify` from the repository root after the [dependency setup](../README.md#reproduce). It checks the rational examples, the evidence links and the Lean audit. To inspect the explorer, download the standalone HTML file. For the optional browser test, serve `python3 -m http.server 3090 --bind 127.0.0.1 --directory growth` and run `python3 tests/growth_browser.py` from another terminal with Playwright and Chromium installed.
