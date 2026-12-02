import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic

/-! A finite, weighted four-cycle estimate for the conjugate-subgroup problem. -/

namespace OddSpectralMoments

open Finset

variable {I J : Type*} [Fintype I] [Fintype J]

def edgeSum (A : I → J → ℕ) : ℕ := ∑ j, ∑ i, A i j

def commonNeighbors (A : I → J → ℕ) (p : I × I) : ℕ :=
  ∑ j, A p.1 j * A p.2 j

def fourCycles (A : I → J → ℕ) : ℕ :=
  ∑ p, commonNeighbors A p ^ 2

theorem weighted_four_cycle_bound (A : I → J → ℕ) :
    edgeSum A ^ 4 ≤ (Fintype.card I * Fintype.card J) ^ 2 * fourCycles A := by
  have hcol : edgeSum A ^ 2 ≤ Fintype.card J * ∑ j, (∑ i, A i j) ^ 2 := by
    simpa [edgeSum] using
      (sq_sum_le_card_mul_sum_sq (s := (univ : Finset J)) (f := fun j => ∑ i, A i j))
  have hexpand : (∑ j, (∑ i, A i j) ^ 2) = ∑ p, commonNeighbors A p := by
    unfold commonNeighbors
    rw [sum_comm]
    apply sum_congr rfl
    intro j _
    simp [sq, Fintype.sum_prod_type, mul_sum, mul_comm]
  rw [hexpand] at hcol
  have hrow : (∑ p, commonNeighbors A p) ^ 2 ≤
      Fintype.card I ^ 2 * fourCycles A := by
    simpa [fourCycles, sq] using
      (sq_sum_le_card_mul_sum_sq (s := (univ : Finset (I × I))) (f := commonNeighbors A))
  calc
    edgeSum A ^ 4 = (edgeSum A ^ 2) ^ 2 := by ring
    _ ≤ (Fintype.card J * ∑ p, commonNeighbors A p) ^ 2 := Nat.pow_le_pow_left hcol _
    _ = Fintype.card J ^ 2 * (∑ p, commonNeighbors A p) ^ 2 := mul_pow ..
    _ ≤ Fintype.card J ^ 2 * (Fintype.card I ^ 2 * fourCycles A) :=
      Nat.mul_le_mul_left _ hrow
    _ = _ := by ring

/- The two invocations of the four-cycle estimate meet in this cubic bound.
Here N is the number of edges in the bipartite graph, d the common degree,
D the degree in the overlap graph and C the number of triangles rooted at an edge. -/
theorem cubic_of_local_counts (N d D C : ℕ) (hd : 0 < d)
    (hglobal : d ^ 4 ≤ N * D) (hlocal : D ^ 4 ≤ d ^ 4 * C) :
    D ^ 3 ≤ N * C := by
  have h : d ^ 4 * D ^ 3 ≤ d ^ 4 * (N * C) := calc
    d ^ 4 * D ^ 3 ≤ (N * D) * D ^ 3 := Nat.mul_le_mul_right _ hglobal
    _ = N * D ^ 4 := by ring
    _ ≤ N * (d ^ 4 * C) := Nat.mul_le_mul_left _ hlocal
    _ = _ := by ring
  exact Nat.le_of_mul_le_mul_left h (pow_pos hd _)

end OddSpectralMoments
