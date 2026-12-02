import Std

/-!
Finite certificates for MathOverflow question 518117.
Indices start at zero. The first 20 residues fill the parity block row by row.
The universal theorem below covers even moduli. The odd-modulus computations
check specific moduli; the asymptotic equidistribution argument is separate.
-/
namespace MO518117

/-- Standard representatives are obtained by Euclidean remainder in ℤ. -/
def IsOrbit (m : Int) (x : Nat → Int) : Prop :=
  ∀ i, x (i + 2) = (x i - x (i + 1) * x (i + 1)) % m

theorem evenStep {m : Int} {x : Nat → Int} (hm : 2 ∣ m) (hx : IsOrbit m x) (i : Nat) :
    x (i + 2) % 2 = (x i % 2 + x (i + 1) % 2) % 2 := by
  rw [hx, Int.emod_emod_of_dvd _ hm, Int.sub_emod, Int.mul_emod]
  have h : x (i + 1) % 2 = 0 ∨ x (i + 1) % 2 = 1 := by omega
  rcases h with h | h <;> rw [h] <;> omega

theorem evenPeriodThree {m : Int} {x : Nat → Int} (hm : 2 ∣ m)
    (hx : IsOrbit m x) (i : Nat) : x (i + 3) % 2 = x i % 2 := by
  have h₁ := evenStep hm hx i
  have h₂ := evenStep hm hx (i + 1)
  change x (i + 3) % 2 = (x (i + 1) % 2 + x (i + 2) % 2) % 2 at h₂
  omega

/-- The first and fourth length-five rows agree in every column. -/
theorem evenRowsAgree {m : Int} {x : Nat → Int} (hm : 2 ∣ m)
    (hx : IsOrbit m x) (j : Fin 5) : x (15 + j.val) % 2 = x j.val % 2 := by
  rw [Nat.add_comm 15]
  exact (evenPeriodThree hm hx (j.val + 12)).trans <|
    (evenPeriodThree hm hx (j.val + 9)).trans <|
    (evenPeriodThree hm hx (j.val + 6)).trans <|
    (evenPeriodThree hm hx (j.val + 3)).trans (evenPeriodThree hm hx j.val)

/-- Adjacent states after i recurrence steps. -/
def state (m a b : Int) : Nat → Int × Int
  | 0 => (a, b)
  | i + 1 =>
    let (u, v) := state m a b i
    (v, (u - v * v) % m)

theorem stateIsOrbit (m a b : Int) : IsOrbit m (fun i => (state m a b i).1) := by
  intro i
  rfl

abbrev Block := Fin 4 → Fin 5 → Bool

def block (m a b : Int) : Block := fun r j =>
  (state m a b (5 * r.val + j.val)).1 % 2 == 1

def messageBit (u : Fin 16) (i : Fin 4) : Bool := u.val.testBit i.val

/-- Weight of the codeword with four systematic bits and five parity bits.
Each parity bit is the dot product of the message with a column, over F₂. -/
def weight (p : Block) (u : Fin 16) : Nat :=
  let bits := List.ofFn (messageBit u)
  let checks := List.ofFn (fun j : Fin 5 =>
    (List.ofFn (fun i : Fin 4 => messageBit u i && p i j)).foldl Bool.xor false)
  (bits ++ checks).count true

def HasDistance (p : Block) (d : Nat) : Prop :=
  (∀ u : Fin 16, u ≠ 0 → d ≤ weight p u) ∧
  (∃ u : Fin 16, u ≠ 0 ∧ weight p u = d)

/-- Message 9 adds rows zero and three, so its parity checks all vanish. -/
theorem evenWeightTwo {m : Int} (hm : 2 ∣ m) (a b : Int) :
    weight (block m a b) 9 = 2 := by
  have h (j : Fin 5) : block m a b 3 j = block m a b 0 j := by
    unfold block
    simp only [Fin.val_zero, Nat.mul_zero, Nat.zero_add]
    exact congrArg (fun z : Int => z == 1) (evenRowsAgree hm (stateIsOrbit m a b) j)
  have v : (9 : Fin 16).val = 9 := rfl
  have b₁ : Nat.testBit 9 1 = false := rfl
  have b₂ : Nat.testBit 9 2 = false := rfl
  have b₃ : Nat.testBit 9 3 = true := rfl
  simp [weight, List.ofFn_succ, messageBit, List.foldl, h, v, b₁, b₂, b₃]

theorem elevenDistance : HasDistance (block 11 5 0) 4 := by
  unfold HasDistance
  decide

theorem seventeenWitness : HasDistance (block 17 0 5) 3 := by
  unfold HasDistance
  decide

set_option maxHeartbeats 8000000 in
set_option maxRecDepth 10000 in
/-- Exhaustion of all 289 pairs of standard representatives modulo 17.
Together with seventeenWitness, this proves that the optimum is exactly 3. -/
theorem seventeenBound : ∀ a b : Fin 17, ∃ u : Fin 16,
    u ≠ 0 ∧ weight (block 17 a.val b.val) u ≤ 3 := by decide

end MO518117
