import ContourPair
import Mathlib.RingTheory.PowerSeries.Substitution

/-! The local coordinate is w and the outer variable is t. Regular numerators
are arbitrary double formal power series, completed first in t. -/

noncomputable section
namespace Elizalde.MovingPole

open Elizalde.FormalContour HahnSeries
open scoped LaurentSeries PowerSeries

variable {K : Type*} [Field K]

def scalar (a : PowerSeries K) : PowerSeries (LaurentSeries K) :=
  PowerSeries.map (HahnSeries.C : K →+* LaurentSeries K) a

def regular (h : PowerSeries (PowerSeries K)) : PowerSeries (LaurentSeries K) :=
  PowerSeries.map (ofPowerSeries ℤ K) h

def coordinate : PowerSeries (LaurentSeries K) :=
  PowerSeries.C (single (1 : ℤ) (1 : K))

private def back : PowerSeries (LaurentSeries K) :=
  PowerSeries.C Elizalde.ContourPair.wl

private theorem back_coordinate : (back : PowerSeries (LaurentSeries K)) * coordinate = 1 := by
  simp [back, coordinate, ← map_mul, Elizalde.ContourPair.wl]

/-- The coefficient of w^j, still a series in t. -/
def wCoeff (h : PowerSeries (PowerSeries K)) (j : ℕ) : PowerSeries K :=
  PowerSeries.mk fun n => PowerSeries.coeff j (PowerSeries.coeff n h)

/-- Substitute w=rho(t) by its finite coefficient formula. -/
def atPole (h : PowerSeries (PowerSeries K)) (rho : PowerSeries K) : PowerSeries K :=
  PowerSeries.mk fun n => ∑ j ∈ Finset.range (n+1),
    PowerSeries.coeff n (rho^j * wCoeff h j)

private theorem regular_shift (h : PowerSeries (PowerSeries K)) (j : ℕ) :
    integrate ((back : PowerSeries (LaurentSeries K))^(j+1) * regular h) = wCoeff h j := by
  ext n
  simp only [integrate, wCoeff, back, regular, PowerSeries.coeff_mk, ← map_pow,
    PowerSeries.coeff_C_mul, PowerSeries.coeff_map]
  change (_ * _ : LaurentSeries K).coeff (-1) = _
  rw [Elizalde.ContourPair.wl_pow, coeff_single_mul,
    show (-1 : ℤ)-(-(j : ℤ)-1) = j by omega, one_mul]
  exact LaurentSeries.coeff_coe_powerSeries _ _

private theorem regular_term (h : PowerSeries (PowerSeries K)) (rho : PowerSeries K) (j : ℕ) :
    integrate (scalar rho ^ j * (back^(j+1) * regular h)) = rho^j * wCoeff h j := by
  unfold scalar
  rw [← map_pow, integrate_scalar_mul, regular_shift]

private theorem scalar_constant (rho : PowerSeries K) :
    PowerSeries.constantCoeff (scalar rho) = HahnSeries.C (PowerSeries.constantCoeff rho) := by
  rw [← PowerSeries.coeff_zero_eq_constantCoeff_apply, scalar, PowerSeries.coeff_map,
    PowerSeries.coeff_zero_eq_constantCoeff_apply]

private theorem denominator_unit (rho : PowerSeries K) (h0 : PowerSeries.constantCoeff rho = 0) :
    (coordinate - scalar rho) * (coordinate - scalar rho)⁻¹ = 1 := by
  apply PowerSeries.mul_inv_cancel
  simpa only [map_sub, coordinate, PowerSeries.constantCoeff_C, scalar_constant, h0, map_zero, sub_zero] using
    (HahnSeries.single_ne_zero (one_ne_zero : (1 : K) ≠ 0) :
      single (1 : ℤ) (1 : K) ≠ 0)

private theorem kernel_rec (rho : PowerSeries K) (h0 : PowerSeries.constantCoeff rho = 0) :
    (coordinate-scalar rho)⁻¹ = back + (scalar rho*back)*(coordinate-scalar rho)⁻¹ := by
  have hu := congrArg (fun x : PowerSeries (LaurentSeries K) => back*x) (denominator_unit rho h0)
  change back*((coordinate - scalar rho) * (coordinate-scalar rho)⁻¹) = back*1 at hu
  rw [← mul_assoc, mul_sub, back_coordinate, sub_mul, one_mul, mul_one] at hu
  linear_combination hu

private theorem kernel_expansion (rho : PowerSeries K) (h0 : PowerSeries.constantCoeff rho = 0)
    (h : PowerSeries (PowerSeries K)) (n : ℕ) :
    regular h * (coordinate-scalar rho)⁻¹ =
      (∑ j ∈ Finset.range n, scalar rho^j * (back^(j+1) * regular h)) +
        (scalar rho)^n * (back^n * regular h * (coordinate-scalar rho)⁻¹) := by
  induction n with
  | zero => simp [mul_comm]
  | succ n ih =>
    have hr := congrArg
      (fun x : PowerSeries (LaurentSeries K) => scalar rho ^ n * (back ^ n * regular h * x))
      (kernel_rec rho h0)
    rw [Finset.sum_range_succ]
    calc
      _ = _ := ih
      _ = _ := by
        linear_combination (norm := ring_nf) hr

private theorem tail_zero (rho : PowerSeries K) (h0 : PowerSeries.constantCoeff rho = 0)
    (v : PowerSeries (LaurentSeries K)) (n : ℕ) :
    PowerSeries.coeff n (scalar rho ^ (n+1) * v) = 0 := by
  have hd : (PowerSeries.X : PowerSeries (LaurentSeries K)) ∣ scalar rho :=
    PowerSeries.X_dvd_iff.mpr (by rw [scalar_constant, h0, map_zero])
  obtain ⟨u, hu⟩ := hd
  rw [hu, mul_pow, mul_assoc, PowerSeries.coeff_X_pow_mul']
  simp

/-- Formal Cauchy evaluation for a moving simple pole in the w-disc. -/
theorem integrate_div (h : PowerSeries (PowerSeries K)) (rho : PowerSeries K)
    (h0 : PowerSeries.constantCoeff rho = 0) :
    integrate (regular h * (coordinate - scalar rho)⁻¹) = atPole h rho := by
  ext n
  simp only [integrate, PowerSeries.coeff_mk]
  rw [kernel_expansion rho h0 h (n+1)]
  simp only [map_add, map_sum, tail_zero rho h0, add_zero, atPole, PowerSeries.coeff_mk]
  apply Finset.sum_congr rfl
  intro j _
  simpa only [integrate, PowerSeries.coeff_mk] using
    congrArg (PowerSeries.coeff n) (regular_term h rho j)

/-- A quadratic denominator gives a divided difference. Clearing the
difference makes the identity valid even when the two poles coalesce. -/
theorem integrate_two (h : PowerSeries (PowerSeries K)) (r s : PowerSeries K)
    (hr : PowerSeries.constantCoeff r = 0) (hs : PowerSeries.constantCoeff s = 0) :
    (r-s) * integrate (regular h * (coordinate-scalar r)⁻¹ * (coordinate-scalar s)⁻¹) =
      atPole h r - atPole h s := by
  have part :
      scalar (r-s) * (regular h * (coordinate-scalar r)⁻¹ * (coordinate-scalar s)⁻¹) =
      regular h * (coordinate-scalar r)⁻¹ - regular h * (coordinate-scalar s)⁻¹ := by
    have hsc : scalar (r-s) = scalar r - scalar s := map_sub _ _ _
    rw [hsc]
    linear_combination (norm := ring_nf)
      regular h * (coordinate-scalar r)⁻¹ * (denominator_unit s hs) -
      regular h * (coordinate-scalar s)⁻¹ * (denominator_unit r hr)
  rw [← integrate_scalar_mul, ← integrate_div h r hr, ← integrate_div h s hs]
  change integrate (scalar (r-s) * _) = _
  rw [part]
  ext n
  simp [integrate]

end Elizalde.MovingPole
