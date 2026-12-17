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

/-! Skeletal muscle accounting at a fixed follow-up. All scales are hypothetical.
d is the share of reference units lost, g the surviving size, p the fraction
replaced, and s the mean replacement size. Normalize the reference area to one. -/

def area (d g p s : ℝ) := mix d g (p*s)

def countShare (d p : ℝ) := mix d 1 p

/-- More surviving area per unit can coexist with a smaller total. -/
theorem mean_masks_loss :
    let a := area (1/2) (5/4) (1/2) (3/4)
    let n := countShare (1/2) (1/2)
    0 < n ∧ 1 < a/n ∧ a < 1 := by
  norm_num [area, countShare, mix]

/-- The comparison group may itself have incomplete regeneration. -/
theorem area_gap (d g p s g₀ p₀ s₀ : ℝ) :
    area d g p s - area d g₀ p₀ s₀ =
    (g-g₀) - d*((g-g₀) + (p₀*s₀-p*s)) := by
  unfold area mix
  ring

def crossing (gain loss : ℝ) := gain / (gain + loss)

theorem crossing_interior {gain loss : ℝ} (hg : 0 < gain) (hl : 0 < loss) :
    0 < crossing gain loss ∧ crossing gain loss < 1 := by
  have h := add_pos hg hl
  unfold crossing
  exact ⟨div_pos hg h, (div_lt_iff₀ h).2 (by linarith)⟩

theorem area_lower_iff {d g p s g₀ p₀ s₀ : ℝ}
    (hg : g₀ < g) (hl : p*s < p₀*s₀) :
    area d g p s < area d g₀ p₀ s₀ ↔ crossing (g-g₀) (p₀*s₀-p*s) < d := by
  rw [← sub_neg, area_gap, crossing, div_lt_iff₀ (by linarith)]
  constructor <;> intro h <;> linarith

theorem area_equal_iff {d g p s g₀ p₀ s₀ : ℝ}
    (hg : g₀ < g) (hl : p*s < p₀*s₀) :
    area d g p s = area d g₀ p₀ s₀ ↔ d = crossing (g-g₀) (p₀*s₀-p*s) := by
  rw [← sub_eq_zero, area_gap, crossing, eq_div_iff (by linarith)]
  constructor <;> intro h <;> linarith

/-- Two distinct loss shares identify g and the product p*s under fixed parameters. -/
theorem two_shares_identify {a b g p s g' p' s' : ℝ} (hab : a ≠ b)
    (ha : area a g p s = area a g' p' s') (hb : area b g p s = area b g' p' s') :
    g = g' ∧ p*s = p'*s' := by
  have ea := area_gap a g p s g' p' s'
  have eb := area_gap b g p s g' p' s'
  rw [ha, sub_self] at ea
  rw [hb, sub_self] at eb
  have he : (a-b)*((g-g')+(p'*s'-p*s)) = 0 := by linarith
  have hz := (mul_eq_zero.mp he).resolve_left (sub_ne_zero.mpr hab)
  rw [hz, mul_zero] at ea
  constructor <;> linarith

/-- Even the whole response curve cannot separate replacement count and size. -/
theorem yield_ambiguity (d g : ℝ) :
    area d g (1/2) (3/4) = area d g (3/4) (1/2) := by
  unfold area mix
  ring

theorem count_identifies {d p q : ℝ} (hd : 0 < d) :
    countShare d p = countShare d q ↔ p = q := by
  unfold countShare mix
  rw [add_right_inj, mul_right_inj' hd.ne']

/-- A fraction k of the still vacant units is restored in one interval. -/
def restore (p k : ℝ) := p + k*(1-p)

theorem restore_bounds {p k : ℝ} (hp : p ≤ 1) (hk : 0 ≤ k) (hu : k ≤ 1) :
    p ≤ restore p k ∧ restore p k ≤ 1 := by
  unfold restore
  constructor <;> nlinarith

theorem restore_gain (d g p s k : ℝ) :
    area d g (restore p k) s - area d g p s = d*s*k*(1-p) := by
  unfold area mix restore
  ring

/-! Cardiac inference is a separate problem. In both toy systems an underlying
state u generates damage m = u. A susceptibility v gates the scar outcome.
The two systems disagree about whether damage mediates the effect of u. -/

def scar (mediated u v m : Bool) := (if mediated then m else u) && v

theorem same_observations (u v : Bool) :
    scar true u v u = scar false u v u := by rfl

/-- No function of the complete natural response table can always predict the
outcome when damage is set to false at u = v = true. -/
theorem no_scar_rule :
    ¬ ∃ predict : (Bool → Bool → Bool) → Bool, ∀ mediated : Bool,
      predict (fun u v => scar mediated u v u) = scar mediated true true false := by
  rintro ⟨predict, h⟩
  have eq : false = true := (h true).symm.trans (h false)
  contradiction

end
end Chromatin
