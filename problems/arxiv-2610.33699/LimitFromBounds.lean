import OMAStatements.S_arxiv_2610_33699
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
# Limits of the fractional excess from a uniform two-sided estimate

The hypothesis `UniformBounds` is estimate (1) of the accompanying manuscript.
This file proves its fixed-order and variable-order limit consequences, using
the platform's definition of the fractional excess. The analytic estimate is
an explicit hypothesis throughout.
-/

namespace StirlingExcess

open Filter
open scoped Topology

def truncation (n : ℕ) : ℝ := 2 * (n : ℝ) - 1

def order (n m : ℕ) : ℝ := truncation n + (m : ℝ)

noncomputable def criticalConstant : ℝ :=
  (2 * Real.pi) ^ 2 / (2 * ∫ u in (0 : ℝ)..2 * Real.pi, (1 - Real.cos u) / u)

def UniformBounds (δ : ℕ → ℕ → ℝ) (C : ℝ) : Prop :=
  ∃ A B : ℝ, ∀ᶠ n : ℕ in atTop, ∀ m : ℕ,
    C / order n m - A / (order n m) ^ 2 ≤ δ n m ∧
    δ n m ≤ C / order n m + B * (1 / (order n m) ^ 2 + 1 / (4 : ℝ) ^ n)

private theorem truncation_atTop : Tendsto truncation atTop atTop := by
  change Tendsto (fun n : ℕ => 2 * (n : ℝ) - 1) atTop atTop
  simpa [truncation, sub_eq_add_neg] using
    tendsto_atTop_add_const_right atTop (-1 : ℝ)
      (tendsto_natCast_atTop_atTop.const_mul_atTop (show (0 : ℝ) < 2 by norm_num))

private theorem truncation_div_four_pow :
    Tendsto (fun n : ℕ => truncation n / (4 : ℝ) ^ n) atTop (𝓝 0) := by
  have h₁ := tendsto_pow_const_div_const_pow_of_one_lt 1 (show (1 : ℝ) < 4 by norm_num)
  have h₀ := tendsto_pow_const_div_const_pow_of_one_lt 0 (show (1 : ℝ) < 4 by norm_num)
  simpa [truncation, sub_div, mul_div_assoc] using (h₁.const_mul 2).sub h₀

/-- Transfer the uniform estimate along any derivative orders for which N/p converges. -/
theorem scaled_tendsto {δ : ℕ → ℕ → ℝ} {C q : ℝ} (h : UniformBounds δ C)
    (m : ℕ → ℕ) (hq : Tendsto (fun n => truncation n / order n (m n)) atTop (𝓝 q)) :
    Tendsto (fun n => truncation n * δ n (m n)) atTop (𝓝 (C * q)) := by
  obtain ⟨A, B, hab⟩ := h
  have hp : Tendsto (fun n => order n (m n)) atTop atTop :=
    tendsto_atTop_mono (fun n => le_add_of_nonneg_right (Nat.cast_nonneg (m n))) truncation_atTop
  have hlinear := hq.const_mul C
  have hquad := hq.div_atTop hp
  have hlo := hlinear.sub (hquad.const_mul A)
  have hhi := hlinear.add ((hquad.add truncation_div_four_pow).const_mul B)
  simp only [mul_zero, sub_zero, add_zero] at hlo hhi
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le' hlo hhi
  · filter_upwards [hab, truncation_atTop.eventually_ge_atTop 0] with n hn hN
    convert mul_le_mul_of_nonneg_left (hn (m n)).1 hN using 1
    simp only [div_eq_mul_inv, pow_two, mul_inv_rev]
    ring
  · filter_upwards [hab, truncation_atTop.eventually_ge_atTop 0] with n hn hN
    convert mul_le_mul_of_nonneg_left (hn (m n)).2 hN using 1
    simp only [div_eq_mul_inv, pow_two, mul_inv_rev]
    ring

/-- If m/N tends to r, the rescaled excess tends to C/(1+r). -/
theorem diagonal_limit {δ : ℕ → ℕ → ℝ} {C r : ℝ} (h : UniformBounds δ C)
    (m : ℕ → ℕ) (hr : Tendsto (fun n => (m n : ℝ) / truncation n) atTop (𝓝 r))
    (hr₀ : 0 ≤ r) :
    Tendsto (fun n => truncation n * δ n (m n)) atTop (𝓝 (C / (1 + r))) := by
  apply scaled_tendsto h m (q := (1 + r)⁻¹)
  have hs : Tendsto (fun n => 1 + (m n : ℝ) / truncation n) atTop (𝓝 (1 + r)) :=
    tendsto_const_nhds.add hr
  apply (hs.inv₀ (by positivity)).congr'
  filter_upwards [truncation_atTop.eventually_gt_atTop 0] with n hn
  have horder : 0 < order n (m n) := add_pos_of_pos_of_nonneg hn (Nat.cast_nonneg (m n))
  have hsum : 0 < 1 + (m n : ℝ) / truncation n := by positivity
  unfold order at horder ⊢
  field_simp

/-- The analytic estimate supplies the same explicit witness for every fixed derivative order. -/
theorem fixed_order_limit {δ : ℕ → ℕ → ℝ} {C : ℝ} (h : UniformBounds δ C) (m : ℕ) :
    Tendsto (fun n => truncation n * δ n m) atTop (𝓝 C) := by
  simpa using diagonal_limit h (fun _ => m)
    (tendsto_const_nhds.div_atTop truncation_atTop) (show (0 : ℝ) ≤ 0 by rfl)

/-- Uniformity in the derivative order also determines the limit of the supremum. -/
theorem supremum_limit {δ : ℕ → ℕ → ℝ} {C : ℝ} (h : UniformBounds δ C) (hC : 0 ≤ C) :
    Tendsto (fun n => truncation n * ⨆ m : ℕ, δ n m) atTop (𝓝 C) := by
  have hlow := fixed_order_limit h 0
  obtain ⟨A, B, hab⟩ := h
  let U (n : ℕ) := C / truncation n + |B| * (1 / truncation n ^ 2 + 1 / (4 : ℝ) ^ n)
  have hupper : ∀ᶠ n in atTop, ∀ m, δ n m ≤ U n := by
    filter_upwards [hab, truncation_atTop.eventually_gt_atTop 0] with n hn hN m
    have hNp : truncation n ≤ order n m := le_add_of_nonneg_right (Nat.cast_nonneg m)
    have hp : 0 < order n m := hN.trans_le hNp
    have hsq : truncation n ^ 2 ≤ order n m ^ 2 := by gcongr
    apply (hn m).2.trans
    change _ ≤ C / truncation n + |B| * _
    apply add_le_add (div_le_div_of_nonneg_left hC hN hNp)
    apply (mul_le_mul_of_nonneg_right (le_abs_self B) (by positivity)).trans
    apply mul_le_mul_of_nonneg_left _ (abs_nonneg B)
    exact add_le_add (one_div_le_one_div_of_le (by positivity) hsq) le_rfl
  have hlim : Tendsto (fun n => truncation n * U n) atTop (𝓝 C) := by
    have hzero : Tendsto (fun n => (1 : ℝ) / truncation n) atTop (𝓝 0) :=
      tendsto_const_nhds.div_atTop truncation_atTop
    have herr := ((hzero.add truncation_div_four_pow).const_mul |B|).const_add C
    simp only [add_zero, mul_zero] at herr
    apply herr.congr'
    filter_upwards [truncation_atTop.eventually_gt_atTop 0] with n hn
    dsimp [U]
    field_simp
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le' hlow hlim
  · filter_upwards [hupper, truncation_atTop.eventually_ge_atTop 0] with n hn hN
    have hb : BddAbove (Set.range (δ n)) := ⟨U n, by simpa [upperBounds] using hn⟩
    exact mul_le_mul_of_nonneg_left (le_ciSup hb 0) hN
  · filter_upwards [hupper, truncation_atTop.eventually_ge_atTop 0] with n hn hN
    exact mul_le_mul_of_nonneg_left (ciSup_le hn) hN

open OMA.S_arxiv_2610_33699

/-- Conditional on the manuscript's estimate, the platform's existential limit holds. -/
theorem platform_limit_from_bounds (h : UniformBounds fractionalExcess criticalConstant) :
    ∀ m : ℕ, ∃ L : ℝ,
      Tendsto (fun n : ℕ => (2 * (n : ℝ) - 1) * fractionalExcess n m)
        atTop (nhds L) :=
  fun m => ⟨criticalConstant, fixed_order_limit h m⟩

/-- Any limit for a fixed derivative order must equal the explicit critical constant. -/
theorem platform_limit_unique {m : ℕ} {L : ℝ}
    (h : UniformBounds fractionalExcess criticalConstant)
    (hL : Tendsto (fun n : ℕ => (2 * (n : ℝ) - 1) * fractionalExcess n m)
      atTop (nhds L)) : L = criticalConstant :=
  tendsto_nhds_unique hL (fixed_order_limit h m)

example (h : UniformBounds fractionalExcess criticalConstant) :
    type_of% @OMA.S_arxiv_2610_33699.main :=
  platform_limit_from_bounds h

end StirlingExcess
