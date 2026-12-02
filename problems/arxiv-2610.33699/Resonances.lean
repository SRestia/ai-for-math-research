import Mathlib.Analysis.SpecialFunctions.Trigonometric.Sinc
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
# Separation of the resonances in the Stirling excess problem

For the resonances Lₖ = 2πk, the threshold Lₖ²/(2Jₖ) is at least k times
the threshold at 2π. Here Jₖ is the integral of (1 − cos x)/x from 0
to Lₖ. The estimates below are unconditional.
-/

namespace StirlingResonances

open MeasureTheory Set

noncomputable def period : ℝ := 2 * Real.pi
noncomputable def point (k : ℕ) : ℝ := (k : ℝ) * period
noncomputable def integrand (u : ℝ) : ℝ := (1 - Real.cos u) / u
noncomputable def mass (k : ℕ) : ℝ := ∫ u in (0 : ℝ)..point k, integrand u
noncomputable def threshold (k : ℕ) : ℝ := (point k) ^ 2 / (2 * mass k)
noncomputable def variation (x : ℝ) : ℝ :=
  ∫ v in (0 : ℝ)..1, (Real.cos (x * v) - Real.cos x) / (1 - v)
noncomputable def correction (x : ℝ) : ℝ := x ^ 2 * Real.cos x / 2

theorem period_pos : 0 < period := by
  unfold period
  positivity

theorem point_nonneg (k : ℕ) : 0 ≤ point k :=
  mul_nonneg (Nat.cast_nonneg k) period_pos.le

@[simp] theorem point_one : point 1 = period := by simp [point]

private theorem integrand_eq (u : ℝ) :
    integrand u = Real.sin (u / 2) * Real.sinc (u / 2) := by
  by_cases hu : u = 0
  · simp [hu, integrand]
  · have hc : Real.cos u = 1 - 2 * Real.sin (u / 2) ^ 2 := by
      simpa only [show 2 * (u / 2) = u by ring] using Real.cos_two_mul_eq_one_sub (u / 2)
    rw [integrand, hc, Real.sinc_of_ne_zero (div_ne_zero hu (by norm_num))]
    field_simp
    ring

theorem continuous_integrand : Continuous integrand := by
  rw [show integrand = fun u => Real.sin (u / 2) * Real.sinc (u / 2) from funext integrand_eq]
  exact (Real.continuous_sin.comp (continuous_id.div_const 2)).mul
    (Real.continuous_sinc.comp (continuous_id.div_const 2))

theorem integrand_nonneg {u : ℝ} (hu : 0 ≤ u) : 0 ≤ integrand u :=
  div_nonneg (sub_nonneg.mpr (Real.cos_le_one u)) hu

/-- The point π witnesses strict positivity for every positive resonance index. -/
theorem mass_pos {k : ℕ} (hk : 1 ≤ k) : 0 < mass k := by
  have hperiod : period ≤ point k := by
    unfold point
    exact le_mul_of_one_le_left period_pos.le (by exact_mod_cast hk)
  have hpi : Real.pi ≤ point k := le_trans (by unfold period; linarith [Real.pi_pos]) hperiod
  apply intervalIntegral.integral_pos (period_pos.trans_le hperiod) continuous_integrand.continuousOn
    (fun u hu => integrand_nonneg hu.1.le)
  refine ⟨Real.pi, ⟨Real.pi_pos.le, hpi⟩, ?_⟩
  simp only [integrand, Real.cos_pi]
  exact div_pos (by norm_num) Real.pi_pos

private theorem block_bound (k : ℕ) :
    (∫ u in point k..point (k + 1), integrand u) ≤ mass 1 := by
  have hshift := intervalIntegral.integral_comp_add_right
    (a := (0 : ℝ)) (b := period) integrand (point k)
  have hnext : period + point k = point (k + 1) := by simp [point, add_mul, add_comm]
  rw [zero_add, hnext] at hshift
  rw [← hshift, mass, point_one]
  apply intervalIntegral.integral_mono_on_of_le_Ioo period_pos.le
    ((continuous_integrand.comp (continuous_id.add_const (point k))).intervalIntegrable _ _)
    (continuous_integrand.intervalIntegrable _ _)
  intro u hu
  change integrand (u + point k) ≤ integrand u
  simp only [integrand, point, period, Real.cos_add_nat_mul_two_pi]
  exact div_le_div_of_nonneg_left (sub_nonneg.mpr (Real.cos_le_one u)) hu.1
    (le_add_of_nonneg_right (point_nonneg k))

/-- Each additional full period contributes at most as much mass as the first. -/
theorem mass_le (k : ℕ) : mass k ≤ (k : ℝ) * mass 1 := by
  induction k with
  | zero => simp [mass, point]
  | succ k ih =>
    have hsplit := intervalIntegral.integral_add_adjacent_intervals (μ := volume)
      (continuous_integrand.intervalIntegrable 0 (point k))
      (continuous_integrand.intervalIntegrable (point k) (point (k + 1)))
    change (∫ u in (0 : ℝ)..point (k + 1), integrand u) ≤ _
    rw [← hsplit, Nat.cast_succ, add_mul, one_mul]
    exact add_le_add ih (block_bound k)

theorem threshold_one_pos : 0 < threshold 1 :=
  div_pos (sq_pos_of_pos (point_one ▸ period_pos)) (mul_pos (by norm_num) (mass_pos (by decide)))

/-- The kth threshold is at least k times the first threshold. -/
theorem threshold_ge {k : ℕ} (hk : 1 ≤ k) :
    (k : ℝ) * threshold 1 ≤ threshold k := by
  have hJ := mass_pos hk
  have hJ₁ : 0 < mass 1 := mass_pos (by decide)
  have hmono := mass_le k
  have hkn : 0 ≤ (k : ℝ) := Nat.cast_nonneg k
  unfold threshold
  rw [point_one, point]
  field_simp
  nlinarith [mul_nonneg (mul_nonneg hkn (sq_nonneg period)) (sub_nonneg.mpr hmono)]

/-- All later resonances stand at least one first-threshold unit above the first. -/
theorem threshold_gap {k : ℕ} (hk : 2 ≤ k) : 2 * threshold 1 ≤ threshold k :=
  le_trans (mul_le_mul_of_nonneg_right (by exact_mod_cast hk) threshold_one_pos.le)
    (threshold_ge (by omega))

/-- At a resonance the first variation of the fractional kernel is minus its mass. -/
theorem variation_at {k : ℕ} (hk : 1 ≤ k) : variation (point k) = -mass k := by
  have hkp : 0 < point k := mul_pos (by exact_mod_cast (show 0 < k by omega)) period_pos
  have hc : Real.cos (point k) = 1 := Real.cos_nat_mul_two_pi k
  have hf (v : ℝ) : (Real.cos (point k * v) - Real.cos (point k)) / (1 - v) =
      -(point k * integrand (point k - point k * v)) := by
    have hcv : Real.cos (point k - point k * v) = Real.cos (point k * v) :=
      Real.cos_nat_mul_two_pi_sub _ k
    rw [hc, integrand, hcv, ← mul_one_sub]
    by_cases hv : 1 - v = 0
    · simp [hv]
    · field_simp
      ring
  have hchange := intervalIntegral.smul_integral_comp_sub_mul
    (a := (0 : ℝ)) (b := 1) integrand (point k) (point k)
  simp only [smul_eq_mul, mul_one, sub_self, mul_zero, sub_zero] at hchange
  unfold variation
  rw [intervalIntegral.integral_congr (fun v _ => hf v), intervalIntegral.integral_neg,
    intervalIntegral.integral_const_mul, hchange, mass]

/-- The first-order correction cancels exactly at the first resonance. -/
theorem cancellation_at_first :
    correction (point 1) + threshold 1 * variation (point 1) = 0 := by
  rw [variation_at (by decide), correction, show Real.cos (point 1) = 1 from Real.cos_nat_mul_two_pi 1,
    threshold]
  have hJ : 0 < mass 1 := mass_pos (by decide)
  field_simp
  ring

/-- The same coefficient is strictly positive at every higher resonance. -/
theorem positive_at_higher {k : ℕ} (hk : 2 ≤ k) :
    0 < correction (point k) + threshold 1 * variation (point k) := by
  have hJ : 0 < mass k := mass_pos (by omega)
  have hlt : threshold 1 < threshold k :=
    lt_of_lt_of_le (by linarith [threshold_one_pos]) (threshold_gap hk)
  change threshold 1 < (point k) ^ 2 / (2 * mass k) at hlt
  have hmul := (lt_div_iff₀ (show 0 < 2 * mass k by positivity)).mp hlt
  rw [variation_at (by omega), correction, show Real.cos (point k) = 1 from Real.cos_nat_mul_two_pi k]
  linarith

end StirlingResonances
