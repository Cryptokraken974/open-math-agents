import Mathlib.LinearAlgebra.Matrix.Symmetric
import Mathlib.Tactic

/-! Integral rigidity for the two seven-dimensional mate spaces in the rooted 99-graph. -/

namespace ConwayPacking
open scoped BigOperators
open Matrix

/-- A square-sum identity for the rows of a symmetric matrix satisfying a quadratic relation. -/
private lemma offdiagEnergy {n : ℕ} {A : Matrix (Fin n) (Fin n) ℤ} {c : ℤ}
    (sym : ∀ i j, A i j = A j i) (rel : A * A = c • A) (i : Fin n) :
    ∑ j ∈ Finset.univ.erase i, A i j ^ 2 = c*A i i - A i i^2 := by
  classical
  have he := congrArg (fun B : Matrix (Fin n) (Fin n) ℤ => B i i) rel
  change (∑ j, A i j*A j i) = c*A i i at he
  have sqr : (∑ j, A i j*A j i) = ∑ j, A i j^2 := by
    apply Finset.sum_congr rfl; intro j _; rw [sym j i, pow_two]
  rw [sqr] at he
  have hh := Finset.add_sum_erase Finset.univ (fun j => A i j^2) (Finset.mem_univ i)
  linarith

/-- Given the two integral mate-block identities and their common parity, all corrections vanish. -/
theorem mateRigidity {n : ℕ} (hn : 4 ≤ n) (E T : Matrix (Fin n) (Fin n) ℤ)
    (symE : ∀ i j, E i j = E j i) (symT : ∀ i j, T i j = T j i)
    (relE : E * E = (3 : ℤ) • E) (relT : T * T = (-1 : ℤ) • T)
    (rowE : ∀ i, ∑ j, E i j = 0)
    (parity : ∃ p : ℤ, (p=0 ∨ p=1) ∧ ∀ i j, ∃ k : ℤ, E i j = T i j + 2*k + p) :
    E = 0 ∧ T = 0 := by
  classical
  have boundsT (i : Fin n) : T i i = 0 ∨ T i i = -1 := by
    have h := offdiagEnergy symT relT i
    have hnon : 0 ≤ ∑ j ∈ Finset.univ.erase i, T i j ^ 2 :=
      Finset.sum_nonneg (fun _ _ ↦ sq_nonneg _)
    have ha : -1 ≤ T i i := by nlinarith [sq_nonneg (T i i+1)]
    have hb : T i i ≤ 0 := by nlinarith [sq_nonneg (T i i)]
    omega
  have tz (i j : Fin n) (hij : i ≠ j) : T i j = 0 := by
    have h := offdiagEnergy symT relT i
    have hsum : ∑ k ∈ Finset.univ.erase i, T i k^2 = 0 := by
      rcases boundsT i with hz|hz <;> rw [hz] at h <;> omega
    have hh := (Finset.sum_eq_zero_iff_of_nonneg (fun k _ ↦ sq_nonneg (T i k))).mp hsum j
      (Finset.mem_erase.mpr ⟨Ne.symm hij, Finset.mem_univ j⟩)
    exact pow_eq_zero_iff (by decide : 2 ≠ 0) |>.mp hh
  have boundE (i : Fin n) : ∑ j ∈ Finset.univ.erase i, E i j ^ 2 ≤ 2 := by
    rw [offdiagEnergy symE relE]
    by_cases hi : E i i ≤ 1
    · nlinarith [mul_nonneg_of_nonpos_of_nonpos (show E i i-1 ≤ 0 by omega)
          (show E i i-2 ≤ 0 by omega)]
    · nlinarith [mul_nonneg (show 0 ≤ E i i-1 by omega) (show 0 ≤ E i i-2 by omega)]
  obtain ⟨p, hp, hpar⟩ := parity
  have pz : p=0 := by
    rcases hp with hp|hp
    · exact hp
    subst p
    let i : Fin n := ⟨0, by omega⟩
    have sm : ∑ _j ∈ Finset.univ.erase i, (1:ℤ) ≤ ∑ j ∈ Finset.univ.erase i, E i j ^ 2 := by
      apply Finset.sum_le_sum
      intro j hj
      have hij : i ≠ j := (Finset.ne_of_mem_erase hj).symm
      obtain ⟨k,hk⟩ := hpar i j
      rw [tz i j hij] at hk
      by_cases hk' : 0 ≤ k
      · have ha : 1 ≤ E i j := by omega
        nlinarith [mul_self_le_mul_self (show (0:ℤ) ≤ 1 by decide) ha]
      · have ha : 1 ≤ -E i j := by omega
        nlinarith [mul_self_le_mul_self (show (0:ℤ) ≤ 1 by decide) ha]
    have hc : (Finset.univ.erase i).card = n - 1 := by simp
    simp only [Finset.sum_const, nsmul_eq_mul, mul_one, hc] at sm
    have := boundE i
    omega
  subst p
  have ez (i j : Fin n) (hij : i ≠ j) : E i j = 0 := by
    obtain ⟨k,hk⟩ := hpar i j
    rw [tz i j hij] at hk
    have hh := Finset.single_le_sum (fun k (_ : k ∈ Finset.univ.erase i) ↦ sq_nonneg (E i k))
      (Finset.mem_erase.mpr ⟨Ne.symm hij, Finset.mem_univ j⟩)
    have ha := hh.trans (boundE i)
    by_contra hne
    rcases lt_or_gt_of_ne hne with hneg|hpos
    · have hm : 2 ≤ -E i j := by omega
      nlinarith [mul_self_le_mul_self (show (0:ℤ) ≤ 2 by decide) hm]
    · have hm : 2 ≤ E i j := by omega
      nlinarith [mul_self_le_mul_self (show (0:ℤ) ≤ 2 by decide) hm]
  have ezAll (i j : Fin n) : E i j = 0 := by
    by_cases hij : i = j
    · subst j
      have h := rowE i
      rw [Finset.sum_eq_single i (by intro j _ hji; exact ez i j hji.symm) (by simp)] at h
      exact h
    · exact ez i j hij
  constructor
  · ext i j
    exact ezAll i j
  · ext i j
    by_cases hij : i = j
    · subst j
      obtain ⟨k,hk⟩ := hpar i i
      rw [ezAll] at hk
      change T i i = 0
      rcases boundsT i with h|h <;> omega
    · exact tz i j hij



abbrev RootLabel := Fin 7 × Fin 2

/-- Two labels always have a common nonmate axis. -/
private lemma otherAxis (a b : Fin 7) : ∃ z : Fin 7, z ≠ a ∧ z ≠ b := by
  by_cases h0 : (0 : Fin 7) ≠ a ∧ (0 : Fin 7) ≠ b
  · exact ⟨0,h0⟩
  by_cases h1 : (1 : Fin 7) ≠ a ∧ (1 : Fin 7) ≠ b
  · exact ⟨1,h1⟩
  exact ⟨2, by omega⟩

/-- If every entry of UC is integral for the unsigned incidence matrix U, symmetry forces
a common fractional part, zero or one half, for all entries of C. -/
theorem commonHalf (C : RootLabel → RootLabel → ℚ)
    (sym : ∀ i j, C i j = C j i)
    (sums : ∀ a b j : RootLabel, a.1 ≠ b.1 → ∃ z : ℤ, C a j + C b j = z) :
    ∃ p : ℤ, (p=0 ∨ p=1) ∧ ∀ a b, ∃ k : ℤ, C a b = (k : ℚ) + (p : ℚ)/2 := by
  let o : RootLabel := (0,0)
  have diff (a b j : RootLabel) : ∃ z : ℤ, C a j - C b j = z := by
    obtain ⟨axis, ha, hb⟩ := otherAxis a.1 b.1
    let c : RootLabel := (axis,0)
    obtain ⟨u, hu⟩ := sums a c j ha.symm
    obtain ⟨v, hv⟩ := sums b c j hb.symm
    exact ⟨u-v, by push_cast; linarith⟩
  have diffAll (a b : RootLabel) : ∃ z : ℤ, C a b - C o o = z := by
    obtain ⟨u, hu⟩ := diff a o b
    obtain ⟨v, hv⟩ := diff b o o
    rw [sym o b] at hu
    exact ⟨u+v, by push_cast; linarith⟩
  let b : RootLabel := (1,0)
  obtain ⟨u, hu⟩ := sums o b o (by decide)
  obtain ⟨v, hv⟩ := diffAll b o
  let t := u-v
  have ht : 2 * C o o = (t:ℚ) := by dsimp [t]; push_cast; linarith
  let p := t%2
  have hp : p=0 ∨ p=1 := by dsimp [p]; omega
  refine ⟨p,hp,?_⟩
  intro i j
  obtain ⟨z,hz⟩ := diffAll i j
  have hh : 2*(t/2)+p=t := by dsimp [p]; omega
  have hh' := congrArg (fun w : ℤ => (w : ℚ)) hh
  push_cast at hh'
  refine ⟨z+t/2,?_⟩
  push_cast
  linarith


/-- The rational quotient on the fourteen root labels is forced by its two scalar
annihilating polynomials, its mate symmetry, and the integrality of the incidence product. -/
theorem quotientEntries (C : RootLabel → RootLabel → ℚ)
    (sym : ∀ i j, C i j = C j i)
    (sums : ∀ a b j : RootLabel, a.1 ≠ b.1 → ∃ z : ℤ, C a j + C b j = z)
    (mates : ∀ i j : Fin 7, ∀ s : Fin 2, C (i,1) (j,s) = C (i,0) (j,1-s))
    (F D : Matrix (Fin 7) (Fin 7) ℚ)
    (fdef : ∀ i j, F i j = C (i,0) (j,0) + C (i,0) (j,1) +
          (if i = j then 0 else -2))
    (ddef : ∀ i j, D i j = C (i,0) (j,0) - C (i,0) (j,1))
    (fe : F*F = (3:ℚ) • F) (dt : D*D = (-1:ℚ) • D)
    (fr : ∀ i, ∑ j, F i j = 0) :
    ∀ a b : RootLabel, C a b = if a.1=b.1 then 0 else 1 := by
  classical
  obtain ⟨p,hp,hh⟩ := commonHalf C sym sums
  choose Z hZ using hh
  let E : Matrix (Fin 7) (Fin 7) ℤ := fun i j => Z (i,0) (j,0) + Z (i,0) (j,1) + p +
    (if i=j then 0 else -2)
  let T : Matrix (Fin 7) (Fin 7) ℤ := fun i j => Z (i,0) (j,0) - Z (i,0) (j,1)
  have exE (i j : Fin 7) : (E i j : ℚ) = F i j := by
    rw [fdef, hZ, hZ]
    by_cases he : i=j <;> simp [E,he] <;> ring
  have exT (i j : Fin 7) : (T i j : ℚ) = D i j := by
    rw [ddef, hZ, hZ]; simp [T]
  have cs (i j : Fin 7) : C (i,0) (j,1) = C (j,0) (i,1) := by
    rw [sym, mates]; rfl
  have es (i j : Fin 7) : E i j = E j i := by
    apply Int.cast_injective (α := ℚ)
    rw [exE, exE, fdef, fdef, sym (i,0) (j,0), cs i j]
    by_cases hh : i=j <;> simp [hh, Ne.symm]
  have ts (i j : Fin 7) : T i j = T j i := by
    apply Int.cast_injective (α := ℚ)
    rw [exT, exT, ddef, ddef, sym (i,0) (j,0), cs i j]
  have castRel (A : Matrix (Fin 7) (Fin 7) ℤ) (B : Matrix (Fin 7) (Fin 7) ℚ)
      (hw : ∀ i j, (A i j : ℚ) = B i j) (k : ℤ) (hm : B*B = (k:ℚ) • B) : A*A = k • A := by
    ext i j
    have orig := congrArg (fun M : Matrix (Fin 7) (Fin 7) ℚ => M i j) hm
    change (∑ t, B i t * B t j) = (k:ℚ)*B i j at orig
    change (∑ t, A i t * A t j) = k*A i j
    apply Int.cast_injective (α := ℚ)
    push_cast
    simpa only [hw] using orig
  have ereg : ∀ i, ∑ j, E i j = 0 := by
    intro i; apply Int.cast_injective (α := ℚ); push_cast; simpa only [exE] using fr i
  have par : ∀ i j, ∃ k : ℤ, E i j = T i j + 2*k + p := by
    intro i j; by_cases he : i=j
    · exact ⟨Z (i,0) (j,1), by simp [E,T,he]; ring⟩
    · exact ⟨Z (i,0) (j,1)-1, by simp [E,T,he]; ring⟩
  obtain ⟨hE, hT⟩ := mateRigidity (by decide) E T es ts
    (castRel E F exE 3 (by simpa using fe))
    (castRel T D exT (-1) (by simpa using dt)) ereg ⟨p,hp,par⟩
  have cz (i j : Fin 7) (s : Fin 2) : C (i,0) (j,s) = if i=j then 0 else 1 := by
    have a := exE i j
    have b := exT i j
    rw [hE] at a
    rw [hT] at b
    simp only [Matrix.zero_apply, Int.cast_zero, fdef] at a
    simp only [Matrix.zero_apply, Int.cast_zero, ddef] at b
    have hcases : s=0 ∨ s=1 := by omega
    rcases hcases with hs|hs <;> rw [hs] <;> by_cases he : i=j <;>
      simp only [he, if_true, if_false] at a b ⊢ <;> linarith
  rintro ⟨i,s⟩ ⟨j,t⟩
  fin_cases s
  · exact cz i j t
  · change C (i,1) (j,t) = if i=j then 0 else 1
    rw [mates]; exact cz i j (1-t)
#print axioms quotientEntries

end ConwayPacking
