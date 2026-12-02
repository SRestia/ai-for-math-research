import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic

/-! An abstract endpoint lemma for the even Boolean-lattice Cartan matrix. -/

namespace BooleanCartan

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- An idempotent whose adjoint is its conjugate by an involution has no
spurious fixed points in the compression of that involution. -/
theorem compression_fixed (P S : E →ₗ[ℝ] E)
    (hstar : ∀ x y, inner ℝ (S (P (S x))) y = inner ℝ x (P y))
    (u : E) (hu : P u = u) (hcomp : P (S u) = u) : S u = u := by
  let w := S (P (S u))
  have hw : P w = u := by simp [w, hcomp]
  have hwu : inner ℝ w u = inner ℝ u u := by simpa [w, hu] using hstar u u
  have huw : inner ℝ u w = inner ℝ u u := by rw [real_inner_comm, hwu]
  have hww : inner ℝ w w = inner ℝ u u := by
    change inner ℝ (S (P (S u))) w = _
    rw [hstar, hw]
  have hnorm : inner ℝ (w-u) (w-u) = 0 := by
    rw [inner_sub_left, inner_sub_right, inner_sub_right, hww, huw, hwu]
    ring
  have hsame : w = u := sub_eq_zero.mp (inner_self_eq_zero.mp hnorm)
  simpa [w, hcomp] using hsame

/-- The eigenspace of the symmetrized operator at two is exactly the joint
fixed space of the involution and the projection. -/
theorem eigen_two_iff (P S : E →ₗ[ℝ] E)
    (hP : ∀ x, P (P x) = P x) (hS : ∀ x, S (S x) = x)
    (hstar : ∀ x y, inner ℝ (S (P (S x))) y = inner ℝ x (P y))
    (v : E) :
    S ((3 : ℝ) • P v - v) = (2 : ℝ) • v ↔ P v = v ∧ S v = v := by
  constructor
  · intro hv
    have h₁ : (3 : ℝ) • P v - v = (2 : ℝ) • S v := by
      simpa only [hS, map_smul] using congrArg S hv
    have h₂ : (3 : ℝ) • S (P v) - S v = (2 : ℝ) • v := by
      simpa only [map_sub, map_smul] using hv
    have hback : v = (2 : ℝ) • S (P v) - P v := by
      linear_combination (norm := module) (1/3 : ℝ) • h₁ - (2/3 : ℝ) • h₂
    have happ : P v = (2 : ℝ) • P (S (P v)) - P v := by
      simpa only [map_sub, map_smul, hP] using congrArg P hback
    have hcomp : P (S (P v)) = P v := by
      linear_combination (norm := module) (-1/2 : ℝ) • happ
    have hfixed := compression_fixed P S hstar (P v) (hP v) hcomp
    rw [hfixed] at hback
    have hvp : P v = v := by linear_combination (norm := module) -hback
    exact ⟨hvp, by simpa only [hvp] using hfixed⟩
  · rintro ⟨hp, hs⟩
    rw [hp, map_sub, map_smul, hs]
    module

end BooleanCartan
