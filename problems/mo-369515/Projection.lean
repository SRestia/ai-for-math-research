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

end BooleanCartan
