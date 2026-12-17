# What the proofs establish

[Chromatin.lean](Chromatin.lean) uses exact real numbers. [Audit.lean](Audit.lean) lists every theorem. Run `make cache` then `make proofs` at the repository root with Elan installed.

## A conditional upper bound

Scale control abundance to 1. Let r be normalized intact-region abundance and s the scar signal, both nonnegative. If the scar accounts for effective weight w, linear mixing gives M = (1−w)r + ws. For 0 ≤ w ≤ 0.1 and M ≤ 0.2, we get 0.9r ≤ M ≤ 0.2. Thus r ≤ 2/9. Equality is possible. See residual_bound and bound_sharp.

**Where the premise matters.** Volume fraction f need not equal w. Suppose a unit of scar contributes k times as much denominator as a unit of intact tissue and contributes zero MnSOD. Then w = kf/(1−f+kf). When r = 1, dilution_iff gives the necessary and sufficient condition kf ≥ 4(1−f) for M ≤ 0.2, with 0 < f < 1 and k ≥ 0. At f = 0.1 this means k ≥ 36. At that volume, (k,r) = (36,1) and (1,2/9) give the same reading. Neither pair has been measured. The inference fails without constraints on recovery, background and normalization.

The [sensitivity table](../evidence/sensitivity.csv) varies f and k. An upper bound above one permits unchanged abundance. Values are rational numbers, not fitted estimates.

## Dynamics without fitted biology

Let x be a dimensionless deficit, a the fraction retained each interval, and b the new burden. For 0 ≤ a < 1 the map x ↦ ax+b preserves order, contracts distinct states and has the unique fixed point b/(1−a). One step can be inverted when a ≠ 0. At zero retention every input maps to b. Reversibility of an equation says nothing about whether damaged tissue recovers.

In [synthetic histories](../evidence/trajectories.csv), a = 3/4, x starts at zero and the same unit burden arrives early, late or evenly. After two intervals the deficits are 3/4, 1 and 7/8 respectively. The history_gap identity explains the ordering. It also gives H5 a simple rival model.

The remaining examples exhibit identical means with different local threshold crossings and identical fixed points with different responses to displacement. These are existence results. No published sample was fitted.

## Fiber size and the limits of causal inference

The [growth and regeneration guide](../growth/README.md) defines the quantities, gives the assumptions and separates the cardiac question. The following results bring the audit to 24.

| Lean declarations | Interpretation |
|---|---|
| mean_masks_loss | Larger observed mean with smaller total area. |
| area_gap, crossing_interior, area_lower_iff, area_equal_iff | Exact comparison, interior threshold, strict reversal and equality under a positive survivor advantage and replacement deficit. |
| two_shares_identify, yield_ambiguity, count_identifies | Two different loss shares identify size and yield. Counts at positive loss break the count–size ambiguity. |
| restore_bounds, restore_gain | One restoration step and the associated change in area at fixed sizes. |
| same_observations, no_scar_rule | Observational agreement of two Boolean systems and impossibility of a universally correct prediction of their response to fixing the damage variable. |
