import OMAStatements.S_oeis_a299322

open OMA.S_oeis_a299322

namespace A299322

/-! ## Part A: arithmetic of towers -/

/-- Every entry is 2 or 3 (the empty list is allowed). -/
def Ok (t : List ℕ) : Prop := ∀ x ∈ t, x = 2 ∨ x = 3

theorem val_cons (x : ℕ) (r : List ℕ) : val (x :: r) = x ^ val r := by
  cases r with
  | nil => simp [val]
  | cons y r => rfl

theorem ok_cons {x : ℕ} {r : List ℕ} : Ok (x :: r) ↔ (x = 2 ∨ x = 3) ∧ Ok r := by
  unfold Ok
  exact List.forall_mem_cons

theorem isTower_iff (t : List ℕ) : IsTower t ↔ t ≠ [] ∧ Ok t := Iff.rfl

theorem one_le_val {t : List ℕ} (h : Ok t) : 1 ≤ val t := by
  cases t with
  | nil => exact le_of_eq rfl
  | cons x r =>
    rw [val_cons]
    have hx := (ok_cons.1 h).1
    exact Nat.one_le_pow _ _ (by omega)

theorem two_le_val {t : List ℕ} (h : Ok t) (hne : t ≠ []) : 2 ≤ val t := by
  cases t with
  | nil => exact absurd rfl hne
  | cons x r =>
    rw [val_cons]
    obtain ⟨hx, hr⟩ := ok_cons.1 h
    have h1 := one_le_val hr
    calc 2 ≤ x := by omega
      _ = x ^ 1 := (pow_one x).symm
      _ ≤ x ^ val r := Nat.pow_le_pow_right (by omega) h1

/-- The values below 81. -/
theorem val_small {t : List ℕ} (h : Ok t) (hlt : val t < 81) :
    val t = 1 ∨ val t = 2 ∨ val t = 3 ∨ val t = 4 ∨ val t = 8 ∨ val t = 9 ∨ val t = 16 ∨
      val t = 27 := by
  induction t with
  | nil => exact Or.inl rfl
  | cons x r ih =>
    obtain ⟨hx, hr⟩ := ok_cons.1 h
    rw [val_cons] at hlt ⊢
    have h7 : val r < 7 := by
      by_contra hc
      have hc7 : 7 ≤ val r := by omega
      have h1 : 2 ^ 7 ≤ 2 ^ val r := Nat.pow_le_pow_right (by norm_num) hc7
      have h2 : 2 ^ val r ≤ x ^ val r := Nat.pow_le_pow_left (by omega) _
      omega
    have ih' := ih hr (by omega)
    have h4 : val r = 1 ∨ val r = 2 ∨ val r = 3 ∨ val r = 4 := by omega
    rcases hx with rfl | rfl <;> rcases h4 with h4 | h4 | h4 | h4 <;> rw [h4] at hlt ⊢ <;>
      omega

/-- The three exceptional pairs of exponents: `3 ^ e1 > 2 ^ e2` although `e1 < e2`. -/
def Exc (e1 e2 : ℕ) : Prop := (e1 = 2 ∧ e2 = 3) ∨ (e1 = 3 ∧ e2 = 4) ∨ (e1 = 8 ∧ e2 = 9)

theorem auxA_two_mul_two_pow_le {E : ℕ} (h : 2 ≤ E) : 2 * 2 ^ E ≤ 3 ^ E := by
  induction E, h using Nat.le_induction with
  | base => norm_num
  | succ n hn ih =>
    rw [pow_succ, pow_succ]
    omega

theorem auxA_two_mul_three_pow_le {E : ℕ} (h : 3 ≤ E) : 2 * 3 ^ E ≤ 4 ^ E := by
  induction E, h using Nat.le_induction with
  | base => norm_num
  | succ n hn ih =>
    rw [pow_succ, pow_succ]
    omega

theorem auxA_four_pow (E : ℕ) : (4 : ℕ) ^ E = 2 ^ (2 * E) := by
  rw [pow_mul]
  norm_num

theorem auxA_ratio_fin : ∀ x ∈ ({2, 3} : Finset ℕ), ∀ y ∈ ({2, 3} : Finset ℕ),
    ∀ e1 ∈ ({1, 2, 3, 4, 8, 9, 16, 27} : Finset ℕ),
    ∀ e2 ∈ ({1, 2, 3, 4, 8, 9, 16, 27} : Finset ℕ),
      y ^ e1 < x ^ e2 → 81 ≤ x ^ e2 → 2 * y ^ e1 ≤ x ^ e2 := by
  decide

theorem auxA_ratio_small {x y e1 e2 : ℕ} (hx : x = 2 ∨ x = 3) (hy : y = 2 ∨ y = 3)
    (h1 : e1 = 1 ∨ e1 = 2 ∨ e1 = 3 ∨ e1 = 4 ∨ e1 = 8 ∨ e1 = 9 ∨ e1 = 16 ∨ e1 = 27)
    (h2 : e2 = 1 ∨ e2 = 2 ∨ e2 = 3 ∨ e2 = 4 ∨ e2 = 8 ∨ e2 = 9 ∨ e2 = 16 ∨ e2 = 27)
    (hlt : y ^ e1 < x ^ e2) (h81 : 81 ≤ x ^ e2) : 2 * y ^ e1 ≤ x ^ e2 :=
  auxA_ratio_fin x (by simpa using hx) y (by simpa using hy) e1 (by simpa using h1)
    e2 (by simpa using h2) hlt h81

/-- The exponent of the larger tower is at least twice the other exponent. -/
theorem auxA_ratio_far {x y a b : ℕ} (hx : x = 2 ∨ x = 3) (hy : y = 2 ∨ y = 3)
    (h2 : 2 * a ≤ b) (hb : 5 ≤ b) : 2 * y ^ a ≤ x ^ b := by
  have hy3 : y ^ a ≤ 3 ^ a := Nat.pow_le_pow_left (by omega) a
  have hx2 : 2 ^ b ≤ x ^ b := Nat.pow_le_pow_left (by omega) b
  have key : 2 * 3 ^ a ≤ 2 ^ b := by
    by_cases ha3 : 3 ≤ a
    · have k1 : 2 * 3 ^ a ≤ 4 ^ a := auxA_two_mul_three_pow_le ha3
      have k2 : (4 : ℕ) ^ a = 2 ^ (2 * a) := auxA_four_pow a
      have k3 : 2 ^ (2 * a) ≤ 2 ^ b := Nat.pow_le_pow_right (by norm_num) h2
      omega
    · have h5 : 2 ^ 5 ≤ 2 ^ b := Nat.pow_le_pow_right (by norm_num) hb
      have ha' : a = 0 ∨ a = 1 ∨ a = 2 := by omega
      rcases ha' with rfl | rfl | rfl <;> omega
  omega

/-- Equal exponents: the bases are 2 and 3. -/
theorem auxA_ratio_eq {x y a : ℕ} (hx : x = 2 ∨ x = 3) (hy : y = 2 ∨ y = 3)
    (hlt : y ^ a < x ^ a) (h81 : 81 ≤ x ^ a) : 2 * y ^ a ≤ x ^ a := by
  have hyx : y < x := by
    by_contra hc
    have h1 : x ^ a ≤ y ^ a := Nat.pow_le_pow_left (by omega) a
    omega
  have hy2 : y = 2 := by omega
  have hx3 : x = 3 := by omega
  subst hy2 hx3
  have ha2 : 2 ≤ a := by
    by_contra hc
    have h1 : a = 0 ∨ a = 1 := by omega
    rcases h1 with rfl | rfl <;> omega
  exact auxA_two_mul_two_pow_le ha2

/-- A smaller value cannot have an exponent that is at least twice the other exponent. -/
theorem auxA_ratio_gt {x y a b : ℕ} (hx : x = 2 ∨ x = 3) (hy : y = 2 ∨ y = 3)
    (hlt : y ^ a < x ^ b) : ¬ 2 * b ≤ a := by
  intro h2
  have h1 : x ^ b ≤ 3 ^ b := Nat.pow_le_pow_left (by omega) b
  have h3 : 3 ^ b ≤ 4 ^ b := Nat.pow_le_pow_left (by norm_num) b
  have h4 : (4 : ℕ) ^ b = 2 ^ (2 * b) := auxA_four_pow b
  have h5 : 2 ^ (2 * b) ≤ 2 ^ a := Nat.pow_le_pow_right (by norm_num) h2
  have h6 : 2 ^ a ≤ y ^ a := Nat.pow_le_pow_left (by omega) a
  omega

/-- The ratio property, by strong induction on the sum of the lengths. -/
theorem auxA_ratio_aux : ∀ n : ℕ, ∀ u r : List ℕ, u.length + r.length ≤ n → Ok u → Ok r →
    val u < val r → 81 ≤ val r → 2 * val u ≤ val r := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro u r hn hu hr hlt h81
    have hnil : val ([] : List ℕ) = 1 := rfl
    cases r with
    | nil => omega
    | cons x r' =>
      cases u with
      | nil => omega
      | cons y u' =>
        obtain ⟨hx, hr'⟩ := ok_cons.1 hr
        obtain ⟨hy, hu'⟩ := ok_cons.1 hu
        simp only [List.length_cons] at hn
        rw [val_cons, val_cons] at hlt
        rw [val_cons] at h81
        rw [val_cons, val_cons]
        rcases Nat.lt_trichotomy (val u') (val r') with hab | hab | hab
        · -- the smaller tower has the smaller exponent
          by_cases hb81 : 81 ≤ val r'
          · have h2 : 2 * val u' ≤ val r' :=
              ih (u'.length + r'.length) (by omega) u' r' le_rfl hu' hr' hab hb81
            exact auxA_ratio_far hx hy h2 (by omega)
          · exact auxA_ratio_small hx hy (val_small hu' (by omega)) (val_small hr' (by omega))
              hlt h81
        · -- equal exponents
          rw [hab] at hlt ⊢
          exact auxA_ratio_eq hx hy hlt h81
        · -- the smaller tower has the larger exponent
          have ha81 : val u' < 81 := by
            by_contra hc
            exact auxA_ratio_gt hx hy hlt
              (ih (r'.length + u'.length) (by omega) r' u' le_rfl hr' hu' hab (by omega))
          exact auxA_ratio_small hx hy (val_small hu' ha81) (val_small hr' (by omega)) hlt h81

/-- Ratio property: a value that is at least 81 is at least twice every smaller value. -/
theorem ratio {u r : List ℕ} (hu : Ok u) (hr : Ok r) (hlt : val u < val r) (h81 : 81 ≤ val r) :
    2 * val u ≤ val r :=
  auxA_ratio_aux (u.length + r.length) u r le_rfl hu hr hlt h81

theorem auxA_dom_fin : ∀ e1 ∈ ({1, 2, 3, 4, 8, 9, 16, 27} : Finset ℕ),
    ∀ e2 ∈ ({1, 2, 3, 4, 8, 9, 16, 27} : Finset ℕ), e1 < e2 →
      ¬ ((e1 = 2 ∧ e2 = 3) ∨ (e1 = 3 ∧ e2 = 4) ∨ (e1 = 8 ∧ e2 = 9)) → 3 ^ e1 < 2 ^ e2 := by
  decide

theorem auxA_dom_small {e1 e2 : ℕ}
    (h1 : e1 = 1 ∨ e1 = 2 ∨ e1 = 3 ∨ e1 = 4 ∨ e1 = 8 ∨ e1 = 9 ∨ e1 = 16 ∨ e1 = 27)
    (h2 : e2 = 1 ∨ e2 = 2 ∨ e2 = 3 ∨ e2 = 4 ∨ e2 = 8 ∨ e2 = 9 ∨ e2 = 16 ∨ e2 = 27)
    (hlt : e1 < e2) (hex : ¬ Exc e1 e2) : 3 ^ e1 < 2 ^ e2 :=
  auxA_dom_fin e1 (by simpa using h1) e2 (by simpa using h2) hlt hex

/-- Dominance: outside the three exceptional pairs the exponent decides the comparison. -/
theorem dom {u r : List ℕ} (hu : Ok u) (hr : Ok r) (hlt : val u < val r)
    (hex : ¬ Exc (val u) (val r)) : 3 ^ val u < 2 ^ val r := by
  by_cases h81 : 81 ≤ val r
  · have h2 := ratio hu hr hlt h81
    have h1 := one_le_val hu
    have k1 : 3 ^ val u < 4 ^ val u := Nat.pow_lt_pow_left (by norm_num) (by omega)
    have k2 : (4 : ℕ) ^ val u = 2 ^ (2 * val u) := auxA_four_pow (val u)
    have k3 : 2 ^ (2 * val u) ≤ 2 ^ val r := Nat.pow_le_pow_right (by norm_num) h2
    omega
  · have s1 := val_small hu (by omega)
    have s2 := val_small hr (by omega)
    exact auxA_dom_small s1 s2 hlt hex

theorem auxA_two_pow_ne_three_pow {a b : ℕ} (ha : 1 ≤ a) : 2 ^ a ≠ 3 ^ b := by
  intro h
  have h1 : 2 ∣ 2 ^ a := dvd_pow_self 2 (by omega)
  rw [h] at h1
  have h2 : 2 ∣ 3 := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h1
  omega

theorem val_inj {u r : List ℕ} (hu : Ok u) (hr : Ok r) (h : val u = val r) : u = r := by
  induction u generalizing r with
  | nil =>
    cases r with
    | nil => rfl
    | cons x r' =>
      have h2 := two_le_val hr (List.cons_ne_nil _ _)
      have h1 : val ([] : List ℕ) = 1 := rfl
      omega
  | cons y u' ih =>
    cases r with
    | nil =>
      have h2 := two_le_val hu (List.cons_ne_nil _ _)
      have h1 : val ([] : List ℕ) = 1 := rfl
      omega
    | cons x r' =>
      obtain ⟨hy, hu'⟩ := ok_cons.1 hu
      obtain ⟨hx, hr'⟩ := ok_cons.1 hr
      rw [val_cons, val_cons] at h
      have hE1 := one_le_val hu'
      have hE2 := one_le_val hr'
      have hxy : y = x := by
        rcases hy with rfl | rfl <;> rcases hx with rfl | rfl
        · rfl
        · exact absurd h (auxA_two_pow_ne_three_pow hE1)
        · exact absurd h.symm (auxA_two_pow_ne_three_pow hE2)
        · rfl
      subst hxy
      have hE : val u' = val r' := Nat.pow_right_injective (by omega) h
      rw [ih hu' hr' hE]

/-! ## Part B: ranks -/

/-- The values of the towers. -/
def V : Set ℕ := {v | ∃ s, IsTower s ∧ val s = v}

/-- The values of the towers together with 1, the value of the empty list. -/
def Vs : Set ℕ := {v | ∃ s, Ok s ∧ val s = v}

theorem rank_eq (t : List ℕ) : rank t = Set.ncard {v | v ∈ V ∧ v ≤ val t} := by
  have h : {v | v ∈ V ∧ v ≤ val t} = val '' {s : List ℕ | IsTower s ∧ val s ≤ val t} := by
    ext v
    constructor
    · rintro ⟨⟨s, hs, rfl⟩, hle⟩
      exact ⟨s, ⟨hs, hle⟩, rfl⟩
    · rintro ⟨s, ⟨hs, hle⟩, rfl⟩
      exact ⟨⟨s, hs, rfl⟩, hle⟩
  have hinj : Set.InjOn val {s : List ℕ | IsTower s ∧ val s ≤ val t} := by
    intro s hs s' hs' heq
    exact val_inj hs.1.2 hs'.1.2 heq
  rw [h, hinj.ncard_image]
  rfl

/-- The empty list is `Ok`. -/
theorem rk_ok_nil : Ok [] := fun _ hx => absurd hx List.not_mem_nil

/-- A tower value is at least 2 (so 1 is not a tower value). -/
theorem rk_two_le_of_mem_V {v : ℕ} (hv : v ∈ V) : 2 ≤ v := by
  obtain ⟨s, hs, rfl⟩ := hv
  exact two_le_val hs.2 hs.1

/-- A value of an `Ok` list is at least 1. -/
theorem rk_one_le_of_mem_Vs {w : ℕ} (hw : w ∈ Vs) : 1 ≤ w := by
  obtain ⟨s, hs, rfl⟩ := hw
  exact one_le_val hs

/-- The tower values below a bound form a finite set. -/
theorem rk_finite_V_le (N : ℕ) : {v | v ∈ V ∧ v ≤ N}.Finite :=
  (Set.finite_le_nat N).subset (fun _ hv => hv.2)

/-- The number of values (1 included) strictly below a tower value is the rank of that tower. -/
theorem ncard_below {r : List ℕ} (hr : IsTower r) :
    Set.ncard {w | w ∈ Vs ∧ w < val r} = rank r := by
  have hfin : {v | v ∈ V ∧ v ≤ val r}.Finite := rk_finite_V_le (val r)
  have hmem : val r ∈ {v | v ∈ V ∧ v ≤ val r} := ⟨⟨r, hr, rfl⟩, le_rfl⟩
  have h : {w | w ∈ Vs ∧ w < val r} = insert 1 ({v | v ∈ V ∧ v ≤ val r} \ {val r}) := by
    ext w
    simp only [Set.mem_ofPred_eq, Set.mem_insert_iff, Set.mem_sdiff, Set.mem_singleton_iff]
    constructor
    · rintro ⟨⟨s, hs, rfl⟩, hlt⟩
      by_cases hne : s = []
      · left
        rw [hne]
        rfl
      · right
        exact ⟨⟨⟨s, ⟨hne, hs⟩, rfl⟩, hlt.le⟩, hlt.ne⟩
    · rintro (rfl | ⟨⟨⟨s, hs, rfl⟩, hle⟩, hne⟩)
      · exact ⟨⟨[], rk_ok_nil, rfl⟩, two_le_val hr.2 hr.1⟩
      · exact ⟨⟨s, hs.2, rfl⟩, lt_of_le_of_ne hle hne⟩
  have hnot : (1 : ℕ) ∉ {v | v ∈ V ∧ v ≤ val r} \ {val r} := by
    rintro ⟨⟨hv, -⟩, -⟩
    have h2 := rk_two_le_of_mem_V hv
    omega
  rw [h, Set.ncard_insert_of_notMem hnot hfin.sdiff, Set.ncard_sdiff_singleton_add_one hmem hfin,
    ← rank_eq]

theorem ncard_below_nil : Set.ncard {w | w ∈ Vs ∧ w < val []} = 0 := by
  have h : {w | w ∈ Vs ∧ w < val []} = ∅ := by
    ext w
    simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false, not_and]
    intro hw hlt
    have h1 := rk_one_le_of_mem_Vs hw
    have h2 : val [] = 1 := rfl
    omega
  rw [h, Set.ncard_empty]

/-- The six towers `x :: r` whose rank is not given by the generic rule, described by `x` and `val r`. -/
def Affected (x w : ℕ) : Prop :=
  (x = 2 ∧ (w = 3 ∨ w = 4 ∨ w = 9)) ∨ (x = 3 ∧ (w = 2 ∨ w = 3 ∨ w = 8))

/-- A power of 2 with positive exponent is not a power of 3. -/
theorem rk_two_pow_ne_three_pow {a b : ℕ} (ha : 1 ≤ a) : 2 ^ a ≠ 3 ^ b := by
  intro h
  have h1 : Even (2 ^ a) := Nat.even_pow.2 ⟨even_two, by omega⟩
  have h2 : Odd (3 ^ b) := Odd.pow (by decide)
  rw [h] at h1
  exact (Nat.not_even_iff_odd.2 h2) h1

/-- Every tower value is uniquely `2 ^ w` or `3 ^ w` with `w` the value of an `Ok` list, so the tower
values up to `N` are counted by the admissible exponents of 2 and of 3. -/
theorem rk_count_split (N : ℕ) :
    Set.ncard {v | v ∈ V ∧ v ≤ N} =
      Set.ncard {w | w ∈ Vs ∧ 2 ^ w ≤ N} + Set.ncard {w | w ∈ Vs ∧ 3 ^ w ≤ N} := by
  have hfin : ∀ y : ℕ, 2 ≤ y → {w | w ∈ Vs ∧ y ^ w ≤ N}.Finite := by
    intro y hy
    refine (Set.finite_le_nat N).subset (fun w hw => ?_)
    exact le_trans (Nat.lt_pow_self hy).le hw.2
  have heq : {v | v ∈ V ∧ v ≤ N} =
      (fun w => 2 ^ w) '' {w | w ∈ Vs ∧ 2 ^ w ≤ N} ∪ (fun w => 3 ^ w) '' {w | w ∈ Vs ∧ 3 ^ w ≤ N} := by
    ext v
    simp only [Set.mem_ofPred_eq, Set.mem_union, Set.mem_image]
    constructor
    · rintro ⟨⟨s, hs, rfl⟩, hle⟩
      obtain ⟨hne, hok⟩ := hs
      cases s with
      | nil => exact absurd rfl hne
      | cons y s' =>
        rw [val_cons] at hle ⊢
        have hok' := ok_cons.1 hok
        rcases hok'.1 with rfl | rfl
        · exact Or.inl ⟨val s', ⟨⟨s', hok'.2, rfl⟩, hle⟩, rfl⟩
        · exact Or.inr ⟨val s', ⟨⟨s', hok'.2, rfl⟩, hle⟩, rfl⟩
    · rintro (⟨w, ⟨⟨s, hs, rfl⟩, hle⟩, rfl⟩ | ⟨w, ⟨⟨s, hs, rfl⟩, hle⟩, rfl⟩)
      · exact ⟨⟨2 :: s, ⟨List.cons_ne_nil _ _, ok_cons.2 ⟨Or.inl rfl, hs⟩⟩, val_cons 2 s⟩, hle⟩
      · exact ⟨⟨3 :: s, ⟨List.cons_ne_nil _ _, ok_cons.2 ⟨Or.inr rfl, hs⟩⟩, val_cons 3 s⟩, hle⟩
  have hdisj : Disjoint ((fun w => 2 ^ w) '' {w | w ∈ Vs ∧ 2 ^ w ≤ N})
      ((fun w => 3 ^ w) '' {w | w ∈ Vs ∧ 3 ^ w ≤ N}) := by
    rw [Set.disjoint_left]
    rintro v ⟨a, ⟨ha, -⟩, rfl⟩ ⟨b, -, hb⟩
    exact rk_two_pow_ne_three_pow (rk_one_le_of_mem_Vs ha) hb.symm
  rw [heq, Set.ncard_union_eq hdisj ((hfin 2 le_rfl).image _) ((hfin 3 (by norm_num)).image _),
    Set.ncard_image_of_injective _ (Nat.pow_right_injective le_rfl),
    Set.ncard_image_of_injective _ (Nat.pow_right_injective (by norm_num))]

/-- Comparison of `y ^ w` with `x ^ val r` outside the affected cases: the exponent decides, and for
equal exponents the base decides. -/
theorem rk_pow_le_iff {x : ℕ} {r : List ℕ} (hx : x = 2 ∨ x = 3) (hr : Ok r)
    (hna : ¬ Affected x (val r)) {y w : ℕ} (hy : y = 2 ∨ y = 3) (hw : w ∈ Vs) :
    y ^ w ≤ x ^ val r ↔ w < val r ∨ (w = val r ∧ y ≤ x) := by
  obtain ⟨s, hs, rfl⟩ := hw
  have hy3 : y ≤ 3 := by omega
  have hy2 : 2 ≤ y := by omega
  have hx3 : x ≤ 3 := by omega
  have hx2 : 2 ≤ x := by omega
  rcases lt_trichotomy (val s) (val r) with hlt | heq | hgt
  · have hle : y ^ val s ≤ x ^ val r := by
      by_cases hex : Exc (val s) (val r)
      · have hx' : x = 3 := by
          rcases hx with rfl | rfl
          · exfalso
            apply hna
            unfold Affected
            unfold Exc at hex
            omega
          · rfl
        subst hx'
        exact le_trans (Nat.pow_le_pow_left hy3 _) (Nat.pow_le_pow_right (by norm_num) hlt.le)
      · have hd := dom hs hr hlt hex
        exact le_trans (Nat.pow_le_pow_left hy3 _) (le_trans hd.le (Nat.pow_le_pow_left hx2 _))
    exact ⟨fun _ => Or.inl hlt, fun _ => hle⟩
  · rw [heq]
    have hpos : val r ≠ 0 := by
      have := one_le_val hr
      omega
    constructor
    · intro h
      exact Or.inr ⟨rfl, (Nat.pow_le_pow_iff_left hpos).1 h⟩
    · rintro (h | ⟨-, h⟩)
      · exact absurd h (lt_irrefl _)
      · exact Nat.pow_le_pow_left h _
  · have hlt' : x ^ val r < y ^ val s := by
      by_cases hex : Exc (val r) (val s)
      · have hx' : x = 2 := by
          rcases hx with rfl | rfl
          · rfl
          · exfalso
            apply hna
            unfold Affected
            unfold Exc at hex
            omega
        subst hx'
        exact lt_of_lt_of_le (Nat.pow_lt_pow_right (by norm_num) hgt) (Nat.pow_le_pow_left hy2 _)
      · have hd := dom hr hs hgt hex
        exact lt_of_le_of_lt (Nat.pow_le_pow_left hx3 _) (lt_of_lt_of_le hd (Nat.pow_le_pow_left hy2 _))
    constructor
    · intro h
      exact absurd h (not_le_of_gt hlt')
    · rintro (h | ⟨h, -⟩)
      · exact absurd h (not_lt_of_gt hgt)
      · exact absurd h (ne_of_gt hgt)

/-- Generic rank rule. -/
theorem rank_cons {x : ℕ} {r : List ℕ} (hx : x = 2 ∨ x = 3) (hr : Ok r)
    (hna : ¬ Affected x (val r)) :
    rank (x :: r) = 2 * Set.ncard {w | w ∈ Vs ∧ w < val r} + (x - 1) := by
  have hE : val r ∈ Vs := ⟨r, hr, rfl⟩
  have hfin : {w | w ∈ Vs ∧ w < val r}.Finite :=
    (Set.finite_lt_nat (val r)).subset (fun _ hw => hw.2)
  have hnot : val r ∉ {w | w ∈ Vs ∧ w < val r} := fun h => lt_irrefl _ h.2
  have hins : Set.ncard (insert (val r) {w | w ∈ Vs ∧ w < val r}) =
      Set.ncard {w | w ∈ Vs ∧ w < val r} + 1 := Set.ncard_insert_of_notMem hnot hfin
  -- the exponents `w` with `y ^ w ≤ x ^ val r`, when `y ≤ x`
  have hfull : ∀ y : ℕ, y = 2 ∨ y = 3 → y ≤ x →
      {w | w ∈ Vs ∧ y ^ w ≤ x ^ val r} = insert (val r) {w | w ∈ Vs ∧ w < val r} := by
    intro y hy hyx
    ext w
    simp only [Set.mem_ofPred_eq, Set.mem_insert_iff]
    constructor
    · rintro ⟨hw, hle⟩
      rcases (rk_pow_le_iff hx hr hna hy hw).1 hle with h | ⟨h, -⟩
      · exact Or.inr ⟨hw, h⟩
      · exact Or.inl h
    · rintro (rfl | ⟨hw, hlt⟩)
      · exact ⟨hE, (rk_pow_le_iff hx hr hna hy hE).2 (Or.inr ⟨rfl, hyx⟩)⟩
      · exact ⟨hw, (rk_pow_le_iff hx hr hna hy hw).2 (Or.inl hlt)⟩
  -- the exponents `w` with `y ^ w ≤ x ^ val r`, when `x < y`
  have hpart : ∀ y : ℕ, y = 2 ∨ y = 3 → x < y →
      {w | w ∈ Vs ∧ y ^ w ≤ x ^ val r} = {w | w ∈ Vs ∧ w < val r} := by
    intro y hy hxy
    ext w
    simp only [Set.mem_ofPred_eq]
    constructor
    · rintro ⟨hw, hle⟩
      rcases (rk_pow_le_iff hx hr hna hy hw).1 hle with h | ⟨-, h⟩
      · exact ⟨hw, h⟩
      · exact absurd h (not_le_of_gt hxy)
    · rintro ⟨hw, hlt⟩
      exact ⟨hw, (rk_pow_le_iff hx hr hna hy hw).2 (Or.inl hlt)⟩
  rw [rank_eq, val_cons, rk_count_split]
  rcases hx with rfl | rfl
  · rw [hfull 2 (Or.inl rfl) le_rfl, hpart 3 (Or.inr rfl) (by norm_num), hins]
    omega
  · rw [hfull 2 (Or.inl rfl) (by norm_num), hfull 3 (Or.inr rfl) le_rfl, hins]
    omega

/-- Below 81 the values of `Ok` lists are exactly 1, 2, 3, 4, 8, 9, 16, 27. -/
theorem rk_mem_Vs_small {w : ℕ} (hw : w < 81) :
    w ∈ Vs ↔ w ∈ ({1, 2, 3, 4, 8, 9, 16, 27} : Finset ℕ) := by
  simp only [Finset.mem_insert, Finset.mem_singleton]
  have h2 : ∀ {s : List ℕ}, Ok s → Ok (2 :: s) := fun hs => ok_cons.2 ⟨Or.inl rfl, hs⟩
  have h3 : ∀ {s : List ℕ}, Ok s → Ok (3 :: s) := fun hs => ok_cons.2 ⟨Or.inr rfl, hs⟩
  constructor
  · rintro ⟨s, hs, rfl⟩
    exact val_small hs hw
  · rintro (rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl)
    · exact ⟨[], rk_ok_nil, rfl⟩
    · exact ⟨[2], h2 rk_ok_nil, rfl⟩
    · exact ⟨[3], h3 rk_ok_nil, rfl⟩
    · exact ⟨[2, 2], h2 (h2 rk_ok_nil), rfl⟩
    · exact ⟨[2, 3], h2 (h3 rk_ok_nil), rfl⟩
    · exact ⟨[3, 2], h3 (h2 rk_ok_nil), rfl⟩
    · exact ⟨[2, 2, 2], h2 (h2 (h2 rk_ok_nil)), rfl⟩
    · exact ⟨[3, 3], h3 (h3 rk_ok_nil), rfl⟩

/-- For a small bound `N`, the admissible exponents `w` with `y ^ w ≤ N` are read off the list of
small values. -/
theorem rk_count_small (y N : ℕ) (hy : 2 ≤ y) (hN : N < 2 ^ 81) :
    Set.ncard {w | w ∈ Vs ∧ y ^ w ≤ N} =
      (Finset.filter (fun w => y ^ w ≤ N) {1, 2, 3, 4, 8, 9, 16, 27}).card := by
  rw [← Set.ncard_coe_finset]
  congr 1
  ext w
  simp only [Set.mem_ofPred_eq, Finset.coe_filter]
  have hsmall : y ^ w ≤ N → w < 81 := by
    intro hle
    by_contra hcon
    have h1 : 2 ^ 81 ≤ 2 ^ w := Nat.pow_le_pow_right (by norm_num) (by omega)
    have h2 : 2 ^ w ≤ y ^ w := Nat.pow_le_pow_left hy w
    omega
  constructor
  · rintro ⟨hw, hle⟩
    exact ⟨(rk_mem_Vs_small (hsmall hle)).1 hw, hle⟩
  · rintro ⟨hw, hle⟩
    exact ⟨(rk_mem_Vs_small (hsmall hle)).2 hw, hle⟩

theorem rank_2 : rank [2] = 1 := by
  rw [rank_eq, show val [2] = 2 from rfl, rk_count_split,
    rk_count_small 2 2 (by norm_num) (by norm_num), rk_count_small 3 2 (by norm_num) (by norm_num)]
  decide

theorem rank_3 : rank [3] = 2 := by
  rw [rank_eq, show val [3] = 3 from rfl, rk_count_split,
    rk_count_small 2 3 (by norm_num) (by norm_num), rk_count_small 3 3 (by norm_num) (by norm_num)]
  decide

theorem rank_23 : rank [2, 3] = 4 := by
  rw [rank_eq, show val [2, 3] = 8 from rfl, rk_count_split,
    rk_count_small 2 8 (by norm_num) (by norm_num), rk_count_small 3 8 (by norm_num) (by norm_num)]
  decide

theorem rank_32 : rank [3, 2] = 5 := by
  rw [rank_eq, show val [3, 2] = 9 from rfl, rk_count_split,
    rk_count_small 2 9 (by norm_num) (by norm_num), rk_count_small 3 9 (by norm_num) (by norm_num)]
  decide

theorem rank_232 : rank [2, 3, 2] = 10 := by
  rw [rank_eq, show val [2, 3, 2] = 512 from rfl, rk_count_split,
    rk_count_small 2 512 (by norm_num) (by norm_num), rk_count_small 3 512 (by norm_num) (by norm_num)]
  decide

theorem rank_323 : rank [3, 2, 3] = 11 := by
  rw [rank_eq, show val [3, 2, 3] = 6561 from rfl, rk_count_split,
    rk_count_small 2 6561 (by norm_num) (by norm_num), rk_count_small 3 6561 (by norm_num) (by norm_num)]
  decide

/-! ## Part C: the alternating towers -/

/-- The alternating tower of height `k` that starts with 2 (`b = true`) or with 3 (`b = false`). -/
def alt : ℕ → Bool → List ℕ
  | 0, _ => []
  | k + 1, b => (if b then 2 else 3) :: alt k (!b)

/-- Unfolding rule for `alt` at a successor. -/
theorem altC_succ (k : ℕ) (b : Bool) :
    alt (k + 1) b = (if b then 2 else 3) :: alt k (!b) := rfl

/-- The head of a nonempty alternating tower is 2 or 3. -/
theorem altC_head (b : Bool) : (if b then 2 else 3 : ℕ) = 2 ∨ (if b then 2 else 3 : ℕ) = 3 := by
  cases b
  · right; rfl
  · left; rfl

/-- The heads of `alt _ b` and `alt _ (!b)` differ. -/
theorem altC_head_ne (b : Bool) : (if b then 2 else 3 : ℕ) ≠ (if (!b) then 2 else 3 : ℕ) := by
  cases b <;> decide

theorem altC_alternating_nil : Alternating [] := by
  intro i hi
  exact absurd hi (Nat.not_lt_zero _)

theorem altC_alternating_singleton (x : ℕ) : Alternating [x] := by
  intro i hi
  have h : i + 1 < 1 := hi
  omega

/-- `Alternating` peels off one entry at a time. -/
theorem altC_alternating_cons_cons (x y : ℕ) (r : List ℕ) :
    Alternating (x :: y :: r) ↔ x ≠ y ∧ Alternating (y :: r) := by
  constructor
  · intro h
    refine ⟨?_, ?_⟩
    · have h0 := h 0 (by
        have hl : (x :: y :: r).length = r.length + 2 := rfl
        omega)
      rw [List.getD_cons_zero, List.getD_cons_succ, List.getD_cons_zero] at h0
      exact h0
    · intro i hi
      have hl : (y :: r).length = r.length + 1 := rfl
      have h1 := h (i + 1) (by
        have hl2 : (x :: y :: r).length = r.length + 2 := rfl
        omega)
      rw [List.getD_cons_succ, List.getD_cons_succ] at h1
      exact h1
  · rintro ⟨hxy, h⟩ i hi
    cases i with
    | zero =>
      rw [List.getD_cons_zero, List.getD_cons_succ, List.getD_cons_zero]
      exact hxy
    | succ i =>
      have hl : (y :: r).length = r.length + 1 := rfl
      have hl2 : (x :: y :: r).length = r.length + 2 := rfl
      have h1 := h i (by omega)
      rw [List.getD_cons_succ, List.getD_cons_succ]
      exact h1

theorem altC_ok (k : ℕ) : ∀ b : Bool, Ok (alt k b) := by
  induction k with
  | zero =>
    intro b x hx
    exact absurd hx List.not_mem_nil
  | succ k ih =>
    intro b
    rw [altC_succ, ok_cons]
    exact ⟨altC_head b, ih _⟩

theorem altC_succ_ne_nil (k : ℕ) (b : Bool) : alt (k + 1) b ≠ [] := by
  rw [altC_succ]
  exact List.cons_ne_nil _ _

theorem altC_isTower (k : ℕ) (b : Bool) : IsTower (alt (k + 1) b) :=
  (isTower_iff _).2 ⟨altC_succ_ne_nil k b, altC_ok _ _⟩

theorem altC_alternating (k : ℕ) : ∀ b : Bool, Alternating (alt k b) := by
  induction k with
  | zero =>
    intro b
    exact altC_alternating_nil
  | succ k ih =>
    intro b
    cases k with
    | zero => exact altC_alternating_singleton _
    | succ k =>
      have h := ih (!b)
      rw [altC_succ] at h
      rw [altC_succ, altC_succ, altC_alternating_cons_cons]
      exact ⟨altC_head_ne b, h⟩

theorem alt_spec (t : List ℕ) : (IsTower t ∧ Alternating t) ↔ ∃ k b, t = alt (k + 1) b := by
  constructor
  · rintro ⟨ht, ha⟩
    induction t with
    | nil => exact absurd rfl ht.1
    | cons x r ih =>
      have hx : x = 2 ∨ x = 3 := ht.2 x List.mem_cons_self
      cases r with
      | nil =>
        rcases hx with rfl | rfl
        · exact ⟨0, true, rfl⟩
        · exact ⟨0, false, rfl⟩
      | cons y r =>
        rw [altC_alternating_cons_cons] at ha
        obtain ⟨hxy, ha'⟩ := ha
        have ht' : IsTower (y :: r) :=
          ⟨List.cons_ne_nil _ _, fun z hz => ht.2 z (List.mem_cons_of_mem _ hz)⟩
        obtain ⟨k, b, hk⟩ := ih ht' ha'
        rw [altC_succ] at hk
        have hy : y = if b then 2 else 3 := (List.cons.inj hk).1
        have hr : r = alt k (!b) := (List.cons.inj hk).2
        refine ⟨k + 1, !b, ?_⟩
        rw [altC_succ, altC_succ, Bool.not_not, ← hr, ← hy]
        have hx' : x = if (!b) then 2 else 3 := by
          cases b
          · have hy3 : y = 3 := hy
            show x = 2
            omega
          · have hy2 : y = 2 := hy
            show x = 3
            omega
        rw [← hx']
  · rintro ⟨k, b, rfl⟩
    exact ⟨altC_isTower k b, altC_alternating _ _⟩

/-- From height 3 on, the alternating towers have value at least 512. -/
theorem altC_val_ge (k : ℕ) (hk : 3 ≤ k) : ∀ b : Bool, 512 ≤ val (alt k b) := by
  induction k, hk using Nat.le_induction with
  | base =>
    intro b
    cases b
    · show 512 ≤ val (3 :: 2 :: 3 :: [])
      rw [val_cons, val_cons, val_cons]
      show 512 ≤ 3 ^ (2 ^ (3 ^ 1))
      norm_num
    · show 512 ≤ val (2 :: 3 :: 2 :: [])
      rw [val_cons, val_cons, val_cons]
      show 512 ≤ 2 ^ (3 ^ (2 ^ 1))
      norm_num
  | succ k hk ih =>
    intro b
    rw [altC_succ, val_cons]
    have h := ih (!b)
    have h1 : val (alt k (!b)) < 2 ^ val (alt k (!b)) := Nat.lt_two_pow_self
    have h2 : 2 ^ val (alt k (!b)) ≤ (if b then 2 else 3 : ℕ) ^ val (alt k (!b)) := by
      apply Nat.pow_le_pow_left
      cases b
      · show 2 ≤ 3
        omega
      · show 2 ≤ 2
        omega
    omega

theorem rank_alt_succ (k : ℕ) (hk : 3 ≤ k) (b : Bool) :
    rank (alt (k + 1) b) = 2 * rank (alt k (!b)) + (if b then 1 else 2) := by
  have hv : 512 ≤ val (alt k (!b)) := altC_val_ge k hk (!b)
  have hna : ¬ Affected (if b then 2 else 3) (val (alt k (!b))) := by
    unfold Affected
    omega
  have hT : IsTower (alt k (!b)) := by
    obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
    exact altC_isTower j (!b)
  rw [altC_succ, rank_cons (altC_head b) (altC_ok _ _) hna, ncard_below hT]
  cases b
  · show 2 * rank (alt k (!false)) + (3 - 1) = 2 * rank (alt k (!false)) + 2
    rfl
  · show 2 * rank (alt k (!true)) + (2 - 1) = 2 * rank (alt k (!true)) + 1
    rfl

theorem rank_alt_small :
    rank (alt 1 true) = 1 ∧ rank (alt 1 false) = 2 ∧ rank (alt 2 true) = 4 ∧
      rank (alt 2 false) = 5 ∧ rank (alt 3 true) = 10 ∧ rank (alt 3 false) = 11 :=
  ⟨rank_2, rank_3, rank_23, rank_32, rank_232, rank_323⟩

/-! ## Part D: the explicit sequence -/

/-- The explicit sequence, shifted by one: `c n = a (n + 1)`. -/
def c : ℕ → ℕ
  | 0 => 1
  | 1 => 2
  | 2 => 4
  | 3 => 5
  | 4 => 10
  | 5 => 11
  | n + 6 => 2 * c (n + 4) + (if n % 4 = 0 ∨ n % 4 = 3 then 2 else 1)

/-- The recursion of `c` as a rewriting rule. -/
theorem c_add_six (n : ℕ) :
    c (n + 6) = 2 * c (n + 4) + (if n % 4 = 0 ∨ n % 4 = 3 then 2 else 1) := rfl

/-- `c_alt` for the heights at least 3 (`j + 3` is the height): from there on the parity of the
height alone decides the first entry. -/
theorem c_alt_aux (j : ℕ) :
    c (2 * j + 4) = rank (alt (j + 3) (decide (j % 2 = 0))) ∧
      c (2 * j + 5) = rank (alt (j + 3) (!decide (j % 2 = 0))) := by
  induction j with
  | zero =>
    obtain ⟨-, -, -, -, h5, h6⟩ := rank_alt_small
    exact ⟨h5.symm, h6.symm⟩
  | succ j ih =>
    obtain ⟨ih1, ih2⟩ := ih
    have rt : rank (alt (j + 3 + 1) true) = 2 * rank (alt (j + 3) false) + 1 :=
      rank_alt_succ (j + 3) (by omega) true
    have rf : rank (alt (j + 3 + 1) false) = 2 * rank (alt (j + 3) true) + 2 :=
      rank_alt_succ (j + 3) (by omega) false
    have e1 : c (2 * (j + 1) + 4) = 2 * c (2 * j + 4) +
        (if (2 * j) % 4 = 0 ∨ (2 * j) % 4 = 3 then 2 else 1) := by
      rw [show 2 * (j + 1) + 4 = 2 * j + 6 by ring, c_add_six]
    have e2 : c (2 * (j + 1) + 5) = 2 * c (2 * j + 5) +
        (if (2 * j + 1) % 4 = 0 ∨ (2 * j + 1) % 4 = 3 then 2 else 1) := by
      rw [show 2 * (j + 1) + 5 = (2 * j + 1) + 6 by ring, c_add_six]
    show c (2 * (j + 1) + 4) = rank (alt (j + 3 + 1) (decide ((j + 1) % 2 = 0))) ∧
      c (2 * (j + 1) + 5) = rank (alt (j + 3 + 1) (!decide ((j + 1) % 2 = 0)))
    rcases Nat.mod_two_eq_zero_or_one j with hj | hj
    · -- `j` even: the height `j + 3` starts with 2, the height `j + 4` starts with 3
      have hb : decide (j % 2 = 0) = true := decide_eq_true hj
      have hb' : decide ((j + 1) % 2 = 0) = false := decide_eq_false (by omega)
      have m1 : (2 * j) % 4 = 0 ∨ (2 * j) % 4 = 3 := by omega
      have m2 : ¬ ((2 * j + 1) % 4 = 0 ∨ (2 * j + 1) % 4 = 3) := by omega
      rw [if_pos m1] at e1
      rw [if_neg m2] at e2
      rw [hb] at ih1 ih2
      rw [hb', e1, e2, ih1, ih2]
      exact ⟨rf.symm, rt.symm⟩
    · -- `j` odd: the height `j + 3` starts with 3, the height `j + 4` starts with 2
      have hb : decide (j % 2 = 0) = false := decide_eq_false (by omega)
      have hb' : decide ((j + 1) % 2 = 0) = true := decide_eq_true (by omega)
      have m1 : ¬ ((2 * j) % 4 = 0 ∨ (2 * j) % 4 = 3) := by omega
      have m2 : (2 * j + 1) % 4 = 0 ∨ (2 * j + 1) % 4 = 3 := by omega
      rw [if_neg m1] at e1
      rw [if_pos m2] at e2
      rw [hb] at ih1 ih2
      rw [hb', e1, e2, ih1, ih2]
      exact ⟨rt.symm, rf.symm⟩

theorem c_alt (j : ℕ) :
    c (2 * j) = rank (alt (j + 1) (decide (j % 2 = 0 ∨ j = 1))) ∧
      c (2 * j + 1) = rank (alt (j + 1) (!decide (j % 2 = 0 ∨ j = 1))) := by
  obtain ⟨h1, h2, h3, h4, -, -⟩ := rank_alt_small
  rcases j with _ | _ | j
  · exact ⟨h1.symm, h2.symm⟩
  · exact ⟨h3.symm, h4.symm⟩
  · have h := c_alt_aux j
    have hd : decide ((j + 1 + 1) % 2 = 0 ∨ j + 1 + 1 = 1) = decide (j % 2 = 0) :=
      decide_eq_decide.2 (by omega)
    rw [hd]
    exact h

/-- Consecutive values: strictly increasing, and at most doubling. -/
theorem c_lt_succ : ∀ n : ℕ, c n < c (n + 1) ∧ c (n + 1) ≤ 2 * c n
  | 0 => by decide
  | 1 => by decide
  | 2 => by decide
  | 3 => by decide
  | 4 => by decide
  | 5 => by decide
  | n + 6 => by
    have ih : c (n + 4) < c (n + 5) ∧ c (n + 5) ≤ 2 * c (n + 4) := c_lt_succ (n + 4)
    have e1 : c (n + 6) = 2 * c (n + 4) + (if n % 4 = 0 ∨ n % 4 = 3 then 2 else 1) :=
      c_add_six n
    have e2 : c (n + 7) = 2 * c (n + 5) +
        (if (n + 1) % 4 = 0 ∨ (n + 1) % 4 = 3 then 2 else 1) := c_add_six (n + 1)
    show c (n + 6) < c (n + 7) ∧ c (n + 7) ≤ 2 * c (n + 6)
    split_ifs at e1 e2 <;> omega

theorem c_strictMono : StrictMono c :=
  strictMono_nat_of_lt_succ fun n => (c_lt_succ n).1

theorem c_range :
    Set.range c = {r | ∃ t : List ℕ, IsTower t ∧ Alternating t ∧ rank t = r} := by
  have hbool : ∀ b d : Bool, b = d ∨ b = !d := by
    decide
  ext r
  simp only [Set.mem_range, Set.mem_ofPred_eq]
  constructor
  · rintro ⟨n, rfl⟩
    obtain ⟨j, hj | hj⟩ : ∃ j, n = 2 * j ∨ n = 2 * j + 1 := ⟨n / 2, by omega⟩
    · subst hj
      obtain ⟨ht, ha⟩ := (alt_spec _).2 ⟨j, decide (j % 2 = 0 ∨ j = 1), rfl⟩
      exact ⟨_, ht, ha, (c_alt j).1.symm⟩
    · subst hj
      obtain ⟨ht, ha⟩ := (alt_spec _).2 ⟨j, !decide (j % 2 = 0 ∨ j = 1), rfl⟩
      exact ⟨_, ht, ha, (c_alt j).2.symm⟩
  · rintro ⟨t, ht, ha, rfl⟩
    obtain ⟨k, b, rfl⟩ := (alt_spec t).1 ⟨ht, ha⟩
    rcases hbool b (decide (k % 2 = 0 ∨ k = 1)) with hb | hb
    · exact ⟨2 * k, by rw [(c_alt k).1, hb]⟩
    · exact ⟨2 * k + 1, by rw [(c_alt k).2, hb]⟩

theorem a_succ (n : ℕ) : a (n + 1) = c n := by
  have hset : {r | ∃ t : List ℕ, IsTower t ∧ Alternating t ∧ rank t = r} = Set.range c :=
    c_range.symm
  have hinf : {r | ∃ t : List ℕ, IsTower t ∧ Alternating t ∧ rank t = r}.Infinite := by
    rw [hset]
    exact Set.infinite_range_of_injective c_strictMono.injective
  have heq : Nat.nth (fun r => ∃ t : List ℕ, IsTower t ∧ Alternating t ∧ rank t = r) = c :=
    ((Nat.nth_strictMono hinf).range_inj c_strictMono).1
      ((Nat.range_nth_of_infinite hinf).trans hset)
  show Nat.nth (fun r => ∃ t : List ℕ, IsTower t ∧ Alternating t ∧ rank t = r) (n + 1 - 1) = c n
  rw [Nat.add_sub_cancel, heq]

/-! ## Part E: the recurrence and the generating function -/

theorem c_rec (m : ℕ) :
    (c (m + 9) : ℤ) = c (m + 8) + c (m + 7) - c (m + 6) + 2 * c (m + 5) - 2 * c (m + 4) := by
  have e0 : c (m + 6) = 2 * c (m + 4) + (if m % 4 = 0 ∨ m % 4 = 3 then 2 else 1) :=
    c_add_six m
  have e1 : c (m + 7) = 2 * c (m + 5) +
      (if (m + 1) % 4 = 0 ∨ (m + 1) % 4 = 3 then 2 else 1) := c_add_six (m + 1)
  have e2 : c (m + 8) = 2 * c (m + 6) +
      (if (m + 2) % 4 = 0 ∨ (m + 2) % 4 = 3 then 2 else 1) := c_add_six (m + 2)
  have e3 : c (m + 9) = 2 * c (m + 7) +
      (if (m + 3) % 4 = 0 ∨ (m + 3) % 4 = 3 then 2 else 1) := c_add_six (m + 3)
  split_ifs at e0 e1 e2 e3 <;> omega

/-- The generating function of `c`, with the denominator expanded and multiplied across:
`(∑ c n x^n) (1 - x - x^2 + x^3 - 2x^4 + 2x^5) = 1 + x + x^2 + x^4 - 2x^5 + 2x^6 - 2x^7 + x^8`. -/
theorem gf_c :
    (PowerSeries.mk fun n => (c n : ℤ)) *
        (1 - PowerSeries.X - PowerSeries.X ^ 2 + PowerSeries.X ^ 3 - 2 * PowerSeries.X ^ 4 +
          2 * PowerSeries.X ^ 5) =
      1 + PowerSeries.X + PowerSeries.X ^ 2 + PowerSeries.X ^ 4 - 2 * PowerSeries.X ^ 5 +
        2 * PowerSeries.X ^ 6 - 2 * PowerSeries.X ^ 7 + PowerSeries.X ^ 8 := by
  have hL : ∀ G x : PowerSeries ℤ,
      G * (1 - x - x ^ 2 + x ^ 3 - 2 * x ^ 4 + 2 * x ^ 5) =
        G - G * x ^ 1 - G * x ^ 2 + G * x ^ 3 - (G * x ^ 4 + G * x ^ 4) +
          (G * x ^ 5 + G * x ^ 5) := by
    intro G x
    ring
  have hR : ∀ x : PowerSeries ℤ,
      1 + x + x ^ 2 + x ^ 4 - 2 * x ^ 5 + 2 * x ^ 6 - 2 * x ^ 7 + x ^ 8 =
        x ^ 0 + x ^ 1 + x ^ 2 + x ^ 4 - (x ^ 5 + x ^ 5) + (x ^ 6 + x ^ 6) - (x ^ 7 + x ^ 7) +
          x ^ 8 := by
    intro x
    ring
  rw [hL, hR]
  ext n
  simp only [map_add, map_sub, PowerSeries.coeff_mul_X_pow', PowerSeries.coeff_mk,
    PowerSeries.coeff_X_pow]
  rcases Nat.lt_or_ge n 9 with h | h
  · -- the nine coefficients `n = 0, ..., 8`: explicit values of `c 0, ..., c 8`
    interval_cases n <;> decide
  · -- `n = m + 9`: the recurrence
    obtain ⟨m, rfl⟩ : ∃ m, n = m + 9 := ⟨n - 9, by omega⟩
    have hrec := c_rec m
    simp only [le_add_iff_nonneg_left, zero_le, ↓reduceIte, Nat.add_one_sub_one,
      Nat.reduceSubDiff, Nat.add_eq_zero_iff, OfNat.ofNat_ne_zero, and_false, Nat.reduceEqDiff,
      add_zero, sub_self]
    linear_combination hrec

end A299322

theorem OMA.solution : type_of% @OMA.S_oeis_a299322.main := by
  refine ⟨?_, ?_⟩
  · -- the generating function: the series of `a` is `X` times the series of `c`
    have h1 : (PowerSeries.mk fun n => if n = 0 then (0 : ℤ) else (a n : ℤ)) =
        PowerSeries.X * PowerSeries.mk (fun n => (A299322.c n : ℤ)) := by
      ext n
      cases n with
      | zero =>
        simp only [PowerSeries.coeff_mk, ↓reduceIte, PowerSeries.coeff_zero_eq_constantCoeff,
          map_mul, PowerSeries.constantCoeff_X, PowerSeries.constantCoeff_mk, zero_mul]
      | succ k =>
        simp only [PowerSeries.coeff_mk, Nat.add_eq_zero_iff, one_ne_zero, and_false, ↓reduceIte,
          A299322.a_succ, PowerSeries.coeff_succ_X_mul]
    rw [h1]
    linear_combination PowerSeries.X * A299322.gf_c
  · -- the recurrence, with `n = m + 10`
    intro n hn
    obtain ⟨m, rfl⟩ : ∃ m, n = m + 10 := ⟨n - 10, by omega⟩
    have h := A299322.c_rec m
    rw [show m + 10 - 1 = (m + 8) + 1 by omega, show m + 10 - 2 = (m + 7) + 1 by omega,
      show m + 10 - 3 = (m + 6) + 1 by omega, show m + 10 - 4 = (m + 5) + 1 by omega,
      show m + 10 - 5 = (m + 4) + 1 by omega, show m + 10 = (m + 9) + 1 by omega]
    simp only [A299322.a_succ]
    exact h
