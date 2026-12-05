import Mathlib.RepresentationTheory.Character
import Mathlib.Algebra.DirectSum.LinearMap
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.LinearAlgebra.Eigenspace.Minpoly
import Mathlib.LinearAlgebra.Eigenspace.Semisimple
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Raw two-block proportionality and the orthogonality reduction for Kourovka 18.20. -/

noncomputable section

open CategoryTheory
open scoped BigOperators ComplexConjugate Classical

namespace Kourovka1820

universe u

/-- Linear dependence of two restricted functions, including either possible vertical line. -/
def ProportionalOn {G : Type*} (x y : G → ℂ) (D : Set G) : Prop :=
  ∃ c d : ℂ, (c ≠ 0 ∨ d ≠ 0) ∧ ∀ g ∈ D, c * x g + d * y g = 0

/-- The weak two-block condition, labelled by putting the identity in the first part.
Global proportionality is allowed by this auxiliary predicate. -/
def Semiproportional {G : Type*} [Group G] (x y : G → ℂ) : Prop :=
  ∃ D : Set G, 1 ∈ D ∧ Dᶜ.Nonempty ∧
    (∀ g h : G, h * g * h⁻¹ ∈ D ↔ g ∈ D) ∧
    ProportionalOn x y D ∧ ProportionalOn x y Dᶜ

/-- Auxiliary version with the weak two-block condition. -/
def Assertion : Prop :=
  ∀ (G : Type u) [Group G] [Fintype G] (V W : FDRep ℂ G) [Simple V] [Simple W],
    Semiproportional V.character W.character → V.character 1 = W.character 1

/-- The literal semiproportionality condition additionally excludes global proportionality. -/
def LiteralSemiproportional {G : Type*} [Group G] (x y : G → ℂ) : Prop :=
  Semiproportional x y ∧ ¬ ProportionalOn x y Set.univ

/-- Kourovka 18.20 with the global nonproportionality clause of the original definition. -/
def LiteralAssertion : Prop :=
  ∀ (G : Type u) [Group G] [Fintype G] (V W : FDRep ℂ G) [Simple V] [Simple W],
    LiteralSemiproportional V.character W.character → V.character 1 = W.character 1

private theorem trace_on_weight {V : Type*} [AddCommGroup V] [Module ℂ V]
    [FiniteDimensional ℂ V] (S : Submodule ℂ V) (f : V →ₗ[ℂ] V) (z : ℂ)
    (hf : ∀ x ∈ S, f x = z • x) :
    ∃ hS : Set.MapsTo f S S, LinearMap.trace ℂ S (f.restrict hS) =
      z * (Module.finrank ℂ S : ℂ) := by
  have hS : Set.MapsTo f S S := fun x hx => by rw [hf x hx]; exact S.smul_mem _ hx
  refine ⟨hS, ?_⟩
  have he : f.restrict hS = z • LinearMap.id := by
    ext x
    exact hf x x.property
  rw [he]
  simp

/-- A finite-order operator and its inverse have conjugate complex traces. -/
theorem character_inv {G : Type*} [Group G] [Fintype G] (V : FDRep ℂ G) (g : G) :
    V.character g⁻¹ = conj (V.character g) := by
  classical
  let f : Module.End ℂ V := V.ρ g
  let j : Module.End ℂ V := V.ρ g⁻¹
  let n := Fintype.card G
  have hn : (n : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr Fintype.card_ne_zero
  have hpow : f ^ n = 1 := by dsimp [f, n]; rw [← map_pow, pow_card_eq_one, map_one]
  have hss : f.IsSemisimple := Module.End.isSemisimple_of_squarefree_aeval_eq_zero
    (Polynomial.X_pow_sub_one_separable_iff.mpr hn).squarefree (by simp [hpow])
  have hint := DirectSum.isInternal_submodule_of_iSupIndep_of_iSup_eq_top
    f.eigenspaces_iSupIndep hss.iSup_eigenspace_eq_top
  let weights := f.finite_hasEigenvalue
  have hw : Set.Finite {z : ℂ | f.eigenspace z ≠ ⊥} := weights
  have hact (z : ℂ) (x : V) (hx : x ∈ f.eigenspace z) : f x = z • x :=
    Module.End.mem_eigenspace_iff.mp hx
  have hinv (z : ℂ) (x : V) (hx : x ∈ f.eigenspace z) : j x = z⁻¹ • x := by
    have hjf : j (f x) = x := by
      change (V.ρ g⁻¹ * V.ρ g) x = x
      simp [← map_mul]
    rw [hact z x hx, map_smul] at hjf
    by_cases hz : z = 0
    · subst z
      simp at hjf
      simp [← hjf]
    · calc
        j x = (z⁻¹ * z) • j x := by simp [hz]
        _ = z⁻¹ • x := by rw [← smul_smul, hjf]
  choose hF trF using fun z => trace_on_weight (f.eigenspace z) f z (hact z)
  choose hJ trJ using fun z => trace_on_weight (f.eigenspace z) j z⁻¹ (hinv z)
  change LinearMap.trace ℂ V j = conj (LinearMap.trace ℂ V f)
  rw [LinearMap.trace_eq_sum_trace_restrict' hint hw hJ,
    LinearMap.trace_eq_sum_trace_restrict' hint hw hF, map_sum]
  refine Finset.sum_congr rfl fun z hz => ?_
  rw [trJ, trF, map_mul, map_natCast]
  congr 1
  have hev : f.HasEigenvalue z := hw.mem_toFinset.mp hz
  have hp := hev.pow n
  rw [hpow] at hp
  have hzpow : z ^ n = 1 := by
    obtain ⟨x, hx, hx0⟩ := hp.exists_hasEigenvector
    have he := Module.End.mem_eigenspace_iff.mp hx
    simp only [Module.End.one_apply] at he
    exact (smul_left_injective ℂ hx0) ((one_smul ℂ x).trans he) |>.symm
  exact Complex.inv_eq_conj (Complex.norm_eq_one_of_pow_eq_one hzpow Fintype.card_ne_zero)

/-- The finite Hermitian calculation; the four unnormalised row products are explicit. -/
theorem block_ratios {G : Type*} [Group G] [Fintype G] {x y : G → ℂ}
    {s : ℂ} (hs : s ≠ 0)
    (hxx : ∑ g, x g * conj (x g) = s) (hyy : ∑ g, y g * conj (y g) = s)
    (hxy : ∑ g, x g * conj (y g) = 0) (hyx : ∑ g, y g * conj (x g) = 0)
    (hx : x 1 ≠ 0) (hy : y 1 ≠ 0) (hrx : conj (x 1) = x 1) (hry : conj (y 1) = y 1)
    (h : Semiproportional x y) (g : G) :
    x g = (x 1 / y 1) * y g ∨ x g = -(y 1 / x 1) * y g := by
  classical
  obtain ⟨D, h1, _, _, ⟨a, b, hab, hD⟩, ⟨c, d, hcd, hE⟩⟩ := h
  have ha : a ≠ 0 := by
    intro haz
    have hby := hD 1 h1
    simp [haz, hy] at hby
    exact hab.elim (· haz) (· hby)
  have hdet (t : G) (ht : t ∈ D) : y 1 * x t - x 1 * y t = 0 := by
    apply (mul_eq_zero.mp (show a * (y 1 * x t - x 1 * y t) = 0 by
      linear_combination y 1 * hD t ht - y t * hD 1 h1)).resolve_left ha
  have hpt (t : G) :
      (c * x t + d * y t) * (y 1 * conj (x t) - x 1 * conj (y t)) = 0 := by
    by_cases ht : t ∈ D
    · have hv := congrArg (starRingEnd ℂ) (hdet t ht)
      simp only [map_sub, map_mul, map_zero, hrx, hry] at hv
      rw [hv, mul_zero]
    · rw [hE t ht, zero_mul]
  have H : (c * y 1 - d * x 1) * s = 0 := by
    calc
      _ = c * y 1 * (∑ t, x t * conj (x t)) - c * x 1 * (∑ t, x t * conj (y t)) +
          d * y 1 * (∑ t, y t * conj (x t)) - d * x 1 * (∑ t, y t * conj (y t)) := by
          rw [hxx, hxy, hyx, hyy]; ring
      _ = ∑ t, (c * x t + d * y t) * (y 1 * conj (x t) - x 1 * conj (y t)) := by
          simp only [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
          exact Finset.sum_congr rfl fun t _ => by ring
      _ = 0 := by simp [hpt]
  have hcoef := (mul_eq_zero.mp H).resolve_right hs
  by_cases hg : g ∈ D
  · left
    field_simp
    linear_combination hdet g hg
  · right
    have hc : c ≠ 0 := by
      intro hcz
      have hdz : d = 0 := by simpa [hcz, hx] using hcoef
      exact hcd.elim (· hcz) (· hdz)
    have hcross : x 1 * x g + y 1 * y g = 0 :=
      (mul_eq_zero.mp (show c * (x 1 * x g + y 1 * y g) = 0 by
        linear_combination x 1 * hE g hg + y g * hcoef)).resolve_left hc
    field_simp
    linear_combination hcross

private theorem char_sum {G : Type*} [Group G] [Fintype G] (V W : FDRep ℂ G)
    [Simple V] [Simple W] :
    ∑ g, V.character g * conj (W.character g) =
      (Nat.card G : ℂ) * (if Nonempty (V ≅ W) then 1 else 0) := by
  classical
  have hn : (Nat.card G : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr Nat.card_pos.ne'
  let := invertibleOfNonzero hn
  have ho := FDRep.char_orthonormal V W
  simp_rw [character_inv] at ho
  calc
    _ = (Nat.card G : ℂ) * ((Nat.card G : ℂ)⁻¹ *
        ∑ g, V.character g * conj (W.character g)) := by field_simp
    _ = _ := by rw [ho]

private theorem char_one_ne {G : Type*} [Group G] [Fintype G]
    (V : FDRep ℂ G) [Simple V] : V.character 1 ≠ 0 := by
  intro hv
  have hf : Module.finrank ℂ V = 0 := by exact_mod_cast (FDRep.char_one V).symm.trans hv
  let : Subsingleton V := Module.finrank_zero_iff.mp hf
  have hz (g : G) : V.character g = 0 := by
    change LinearMap.trace ℂ V (V.ρ g) = 0
    rw [Subsingleton.elim (V.ρ g) 0, map_zero]
  have hh := char_sum V V
  simp [hz, show Nonempty (V ≅ V) from ⟨Iso.refl _⟩] at hh
  exact (Nat.cast_ne_zero.mpr Fintype.card_ne_zero : (Fintype.card G : ℂ) ≠ 0) hh.symm

/-- For distinct genuine irreducibles, the two ratios follow from the original block
condition alone, including all common zero columns. -/
theorem character_ratios {G : Type*} [Group G] [Fintype G] (V W : FDRep ℂ G)
    [Simple V] [Simple W] (hne : ¬ Nonempty (V ≅ W))
    (h : Semiproportional V.character W.character) (g : G) :
    V.character g = (V.character 1 / W.character 1) * W.character g ∨
    V.character g = -(W.character 1 / V.character 1) * W.character g := by
  classical
  have hn : (Nat.card G : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr Nat.card_pos.ne'
  apply block_ratios hn _ _ _ _ (char_one_ne V) (char_one_ne W) _ _ h g
  · simpa [show Nonempty (V ≅ V) from ⟨Iso.refl _⟩] using char_sum V V
  · simpa [show Nonempty (W ≅ W) from ⟨Iso.refl _⟩] using char_sum W W
  · simpa [hne] using char_sum V W
  · simpa [show ¬ Nonempty (W ≅ V) from fun ⟨i⟩ => hne ⟨i.symm⟩] using char_sum W V
  · simp
  · simp

/-- Fully reversible formulation for use by descent or counterexample verification. -/
theorem semiproportional_iff_product {G : Type*} [Group G] [Fintype G] (V W : FDRep ℂ G)
    [Simple V] [Simple W] (hne : ¬ Nonempty (V ≅ W)) :
    Semiproportional V.character W.character ↔ ∀ g : G,
      (V.character g - (V.character 1 / W.character 1) * W.character g) *
      (V.character g + (W.character 1 / V.character 1) * W.character g) = 0 := by
  classical
  let r := V.character 1 / W.character 1
  let q := W.character 1 / V.character 1
  have hV := char_one_ne V
  have hW := char_one_ne W
  constructor
  · intro h g
    rcases character_ratios V W hne h g with he | he
    · rw [he, sub_self, zero_mul]
    · exact mul_eq_zero_of_right _ (by linear_combination he)
  · intro h
    let D : Set G := {g | V.character g = r * W.character g}
    have hcompl : Dᶜ.Nonempty := by
      by_contra! hempty
      have hpos (g : G) : V.character g = r * W.character g := by
        by_contra hn
        exact Set.notMem_empty g (hempty ▸ (show g ∈ Dᶜ from hn))
      have horth : ∑ g, V.character g * conj (W.character g) = 0 := by
        simpa [hne] using char_sum V W
      have hu : ∑ g, W.character g * conj (W.character g) = (Nat.card G : ℂ) := by
        simpa [show Nonempty (W ≅ W) from ⟨Iso.refl _⟩] using char_sum W W
      simp_rw [hpos, mul_assoc, ← Finset.mul_sum, hu] at horth
      exact (mul_ne_zero (div_ne_zero hV hW) (Nat.cast_ne_zero.mpr Nat.card_pos.ne')) horth
    refine ⟨D, ?_, hcompl, ?_, ?_, ?_⟩
    · change V.character 1 = (V.character 1 / W.character 1) * W.character 1
      field_simp
    · intro g t
      simp [D]
    · exact ⟨1, -r, Or.inl one_ne_zero, fun g hg => by
        change V.character g = r * W.character g at hg
        linear_combination hg⟩
    · refine ⟨1, q, Or.inl one_ne_zero, fun g hg => ?_⟩
      have hg' : V.character g - r * W.character g ≠ 0 := sub_ne_zero.mpr hg
      simpa [q] using (mul_eq_zero.mp (h g)).resolve_left hg'

/-- Subsequent proofs may use this formulation of the full assertion, without having
to make a choice of blocks or exclude isomorphic representations at the call site. -/
theorem assertion_iff_forall_product : Assertion.{u} ↔
    ∀ (G : Type u) [Group G] [Fintype G] (V W : FDRep ℂ G) [Simple V] [Simple W],
      (∀ g : G, (V.character g - (V.character 1 / W.character 1) * W.character g) *
        (V.character g + (W.character 1 / V.character 1) * W.character g) = 0) →
      V.character 1 = W.character 1 := by
  constructor <;> intro hp G _ _ V W _ _ h
  · by_cases hi : Nonempty (V ≅ W)
    · exact congrFun (FDRep.char_iso hi.some) 1
    · exact hp G V W ((semiproportional_iff_product V W hi).mpr h)
  · by_cases hi : Nonempty (V ≅ W)
    · exact congrFun (FDRep.char_iso hi.some) 1
    · exact hp G V W ((semiproportional_iff_product V W hi).mp h)

/-- Distinct irreducible characters are globally linearly independent. -/
theorem not_proportionalOn_univ {G : Type*} [Group G] [Fintype G] (V W : FDRep ℂ G)
    [Simple V] [Simple W] (hne : ¬ Nonempty (V ≅ W)) :
    ¬ ProportionalOn V.character W.character Set.univ := by
  classical
  rintro ⟨c, d, hcd, hzero⟩
  have hn : (Nat.card G : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr Nat.card_pos.ne'
  have ho : ∑ g, V.character g * conj (W.character g) = 0 := by
    simpa [hne] using char_sum V W
  have hu : ∑ g, W.character g * conj (W.character g) = (Nat.card G : ℂ) := by
    simpa [show Nonempty (W ≅ W) from ⟨Iso.refl _⟩] using char_sum W W
  have hd : d * (Nat.card G : ℂ) = 0 := by
    calc
      _ = c * (∑ g, V.character g * conj (W.character g)) +
          d * (∑ g, W.character g * conj (W.character g)) := by rw [ho, hu]; ring
      _ = ∑ g, (c * V.character g + d * W.character g) * conj (W.character g) := by
          simp only [Finset.mul_sum, ← Finset.sum_add_distrib, add_mul, mul_assoc]
      _ = 0 := by simp [hzero]
  have hdz := (mul_eq_zero.mp hd).resolve_right hn
  have hc : c * V.character 1 = 0 := by
    simpa only [hdz, zero_mul, add_zero] using hzero 1 (Set.mem_univ 1)
  have hcz := (mul_eq_zero.mp hc).resolve_right (char_one_ne V)
  exact hcd.elim (· hcz) (· hdz)

/-- Among distinct irreducibles, the literal and weak predicates agree pair by pair. -/
theorem literal_iff_two_blocks {G : Type*} [Group G] [Fintype G] (V W : FDRep ℂ G)
    [Simple V] [Simple W] (hne : ¬ Nonempty (V ≅ W)) :
    LiteralSemiproportional V.character W.character ↔ Semiproportional V.character W.character :=
  ⟨And.left, fun h => ⟨h, not_proportionalOn_univ V W hne⟩⟩

/-- Isomorphic irreducibles have equal degrees, giving the equivalence for all pairs. -/
theorem literalAssertion_iff_assertion : LiteralAssertion.{u} ↔ Assertion.{u} := by
  constructor <;> intro hp G _ _ V W _ _ h
  · by_cases hi : Nonempty (V ≅ W)
    · exact congrFun (FDRep.char_iso hi.some) 1
    · exact hp G V W ((literal_iff_two_blocks V W hi).mpr h)
  · exact hp G V W h.1

/-- The full literal problem is equivalent to the pointwise product formulation. -/
theorem literalAssertion_iff_forall_product : LiteralAssertion.{u} ↔
    ∀ (G : Type u) [Group G] [Fintype G] (V W : FDRep ℂ G) [Simple V] [Simple W],
      (∀ g : G, (V.character g - (V.character 1 / W.character 1) * W.character g) *
        (V.character g + (W.character 1 / V.character 1) * W.character g) = 0) →
      V.character 1 = W.character 1 :=
  literalAssertion_iff_assertion.trans assertion_iff_forall_product

#print axioms Assertion
#print axioms character_inv
#print axioms block_ratios
#print axioms character_ratios
#print axioms semiproportional_iff_product
#print axioms assertion_iff_forall_product
#print axioms LiteralAssertion
#print axioms not_proportionalOn_univ
#print axioms literal_iff_two_blocks
#print axioms literalAssertion_iff_assertion
#print axioms literalAssertion_iff_forall_product

end Kourovka1820
