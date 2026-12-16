module
public import Mathlib.Basic.Real.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.NormNum
public import Mathlib.Tactic.Ring

namespace Chromatin
public noncomputable section

/-- Linear readout with effective scar share w and normalized signals r and s. -/
def mix (w r s : ℝ) := (1-w)*r + w*s

theorem residual_bound {w r s : ℝ} (hw : 0 ≤ w) (hc : w ≤ 1/10)
    (hr : 0 ≤ r) (hs : 0 ≤ s) (h : mix w r s ≤ 1/5) : r ≤ 2/9 := by
  unfold mix at h
  nlinarith [mul_nonneg hw hs, mul_nonneg (sub_nonneg.mpr hc) hr]

theorem bound_sharp : mix (1/10) (2/9) 0 = 1/5 := by norm_num [mix]

/-- Relative contribution k per scar volume, with intact density normalized to one. -/
def weighted (f k r : ℝ) := (1-f)*r / ((1-f)+k*f)

theorem dilution_iff {f k : ℝ} (hf : 0 < f) (hf' : f < 1) (hk : 0 ≤ k) :
    weighted f k 1 ≤ 1/5 ↔ 4*(1-f) ≤ k*f := by
  have hd : 0 < 1-f+k*f := by nlinarith
  rw [weighted, div_le_iff₀ hd]
  constructor <;> intro h <;> linarith

theorem weight_threshold {k : ℝ} (hk : 0 ≤ k) :
    weighted (1/10) k 1 ≤ 1/5 ↔ 36 ≤ k := by
  rw [dilution_iff (by norm_num) (by norm_num) hk]
  constructor <;> intro h <;> linarith

theorem nonidentifiable : weighted (1/10) 36 1 = weighted (1/10) 1 (2/9) := by
  norm_num [weighted]

/-- Synthetic discrete deficit, retention a and incoming burden b per interval. -/
def step (a b x : ℝ) := a*x+b

theorem monotone_step {a b x y : ℝ} (ha : 0 ≤ a) (h : x ≤ y) :
    step a b x ≤ step a b y := by
  unfold step
  nlinarith

theorem equilibrium_iff {a b x : ℝ} (ha : a < 1) :
    step a b x = x ↔ x = b/(1-a) := by
  rw [eq_div_iff (by linarith : 1-a ≠ 0)]
  unfold step
  constructor <;> intro h <;> linarith

theorem contraction {a b x y : ℝ} (ha : 0 ≤ a) (hc : a < 1) (h : x < y) :
    0 ≤ step a b y - step a b x ∧ step a b y - step a b x < y-x := by
  unfold step
  constructor <;> nlinarith

theorem reverse_iff {a b x y : ℝ} (ha : a ≠ 0) :
    step a b x = y ↔ x = (y-b)/a := by
  rw [eq_div_iff ha]
  unfold step
  constructor <;> intro h <;> linarith

theorem history_gap (a b c x : ℝ) :
    step a c (step a b x) - step a b (step a c x) = (1-a)*(c-b) := by
  unfold step
  ring

theorem local_counterexample :
    mix (1/2) 0 2 = mix (1/2) 1 1 ∧ (2:ℝ) > 3/2 ∧ (1:ℝ) < 3/2 := by
  norm_num [mix]

theorem steady_ambiguity :
    step (1/2) (1/2) 1 = step (3/4) (1/4) 1 ∧
    step (1/2) (1/2) 2 < step (3/4) (1/4) 2 := by
  norm_num [step]

end
end Chromatin
