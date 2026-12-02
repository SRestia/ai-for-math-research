import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic

namespace Stern

open Polynomial

/-- A real polynomial invariant under a nonzero translation is constant. -/
theorem eval_period_eq (p : Polynomial ℝ) {b : ℝ} (hb : b ≠ 0)
    (hp : ∀ x, p.eval (x + b) = p.eval x) (a : ℝ) : p.eval a = p.eval 0 := by
  have hnat (n : ℕ) : p.eval ((n : ℝ) * b) = p.eval 0 := by
    induction n with
    | zero => simp
    | succ n ih => simpa [Nat.cast_succ, add_mul, hp] using (hp ((n : ℝ) * b)).trans ih
  have hinj : Function.Injective (fun n : ℕ => (n : ℝ) * b) := by
    intro n m h
    exact_mod_cast (mul_right_cancel₀ hb h)
  have hc : p = C (p.eval 0) := by
    apply p.eq_of_infinite_eval_eq
    apply (Set.infinite_range_of_injective hinj).mono
    rintro x ⟨n, rfl⟩
    simpa using hnat n
  simpa using congrArg (fun q : Polynomial ℝ => q.eval a) hc

/-- Stanley's odd symmetric-sector exclusion of eigenvalue one. Central
oddness is the only consequence of odd homogeneous degree needed here.
Polynomiality in the first variable suffices by reversal symmetry. -/
theorem odd_symmetric_one (f : ℝ → ℝ → ℝ)
    (hsym : ∀ x y, f y x = f x y)
    (hodd : ∀ x y, f (-x) (-y) = -f x y)
    (hpoly : ∀ y, ∃ p : Polynomial ℝ, ∀ x, p.eval x = f x y)
    (heig : ∀ x y, f (x + y) y + f x (x + y) = f x y) :
    ∀ x y, f x y = 0 := by
  have hneg (x y : ℝ) (hy : y ≠ 0) : f x (-y) + f x y = 0 := by
    obtain ⟨p, hp⟩ := hpoly (-y)
    obtain ⟨q, hq⟩ := hpoly y
    have hper (t : ℝ) : (p+q).eval (t+y) = (p+q).eval t := by
      simp only [eval_add, hp, hq]
      have h := heig (t+y) (-y)
      rw [add_neg_cancel_right, hsym t (t+y)] at h
      linarith [heig t y]
    have h := eval_period_eq (p+q) hy hper x
    simp only [eval_add, hp, hq] at h
    have h₀ := hodd 0 y
    simp only [neg_zero] at h₀
    linarith
  have hboth (x y : ℝ) (hx : x ≠ 0) (hy : y ≠ 0) : f x y = 0 := by
    have h₁ := hneg x y hy
    have h₂ := hneg (-y) x hx
    rw [hsym (-x) (-y), hsym x (-y)] at h₂
    linarith [hodd x y]
  have hright (x y : ℝ) (hy : y ≠ 0) : f x y = 0 := by
    obtain ⟨p, hp⟩ := hpoly y
    have hz : p = 0 := by
      apply p.eq_zero_of_infinite_isRoot
      apply (Set.Ioi_infinite (0 : ℝ)).mono
      intro u hu
      change p.eval u = 0
      rw [hp, hboth u y (ne_of_gt hu) hy]
    simpa [hz] using (hp x).symm
  intro x y
  by_cases hy : y = 0
  · subst y
    by_cases hx : x = 0
    · subst x
      have h := hodd 0 0
      simp only [neg_zero] at h
      linarith
    · rw [hsym 0 x]
      exact hright 0 x hx
  · exact hright x y hy

end Stern
