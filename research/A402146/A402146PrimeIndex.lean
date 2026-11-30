import Mathlib.Data.Nat.Factors
import Mathlib.Data.Nat.PrimeFin
import Mathlib.Data.Nat.Prime.Nth
import Mathlib.Algebra.BigOperators.Group.Multiset.Basic
import Mathlib.Tactic.Ring

namespace A402146

/-- Index zero denotes 2. Index i contributes i+1 to the OEIS weight. -/
noncomputable def indexedPrime (i : ℕ) : ℕ := Nat.nth Nat.Prime i

theorem indexedPrime_prime (i : ℕ) : Nat.Prime (indexedPrime i) :=
  Nat.nth_mem_of_infinite Nat.infinite_setOfPred_prime i

def primeIndices (n : ℕ) : List ℕ := n.primeFactorsList.map (Nat.count Nat.Prime)

noncomputable def fromIndices (s : Multiset ℕ) : ℕ := (s.map indexedPrime).prod

theorem fromIndices_pos (s : Multiset ℕ) : 0 < fromIndices s := by
  induction s using Multiset.induction with
  | empty => simp [fromIndices]
  | cons i s ih =>
    simpa [fromIndices] using Nat.mul_pos (indexedPrime_prime i).pos ih

theorem fromIndices_primeIndices (n : ℕ) (hn : 0 < n) :
    fromIndices (primeIndices n : Multiset ℕ) = n := by
  have h : (n.primeFactorsList.map (fun p => indexedPrime (Nat.count Nat.Prime p))) =
      n.primeFactorsList := by
    conv_rhs => rw [← List.map_id n.primeFactorsList]
    apply List.map_congr_left
    intro p hp
    exact Nat.nth_count (Nat.prime_of_mem_primeFactorsList hp)
  simpa [fromIndices, primeIndices, List.map_map, Function.comp_def, h] using
    (Nat.prod_primeFactorsList hn.ne')

theorem primeIndices_fromIndices (s : Multiset ℕ) :
    (primeIndices (fromIndices s) : Multiset ℕ) = s := by
  induction s using Quotient.inductionOn with
  | h l =>
    change ((primeIndices (fromIndices (l : Multiset ℕ))) : Multiset ℕ) = (l : Multiset ℕ)
    have h : (l.map indexedPrime).Perm (fromIndices (l : Multiset ℕ)).primeFactorsList :=
      Nat.primeFactorsList_unique rfl (by
        intro p hp
        obtain ⟨i,_,rfl⟩ := List.mem_map.mp hp
        exact indexedPrime_prime i)
    apply Multiset.coe_eq_coe.mpr
    have perm := h.symm.map (Nat.count Nat.Prime)
    have canc (i : ℕ) : Nat.count Nat.Prime (indexedPrime i) = i :=
      Nat.count_nth_of_infinite Nat.infinite_setOfPred_prime i
    simpa [primeIndices, List.map_map, Function.comp_def, canc] using perm

noncomputable def primeIndexEquiv : {n : ℕ // 0 < n} ≃ Multiset ℕ where
  toFun n := primeIndices n.val
  invFun s := ⟨fromIndices s, fromIndices_pos s⟩
  left_inv n := Subtype.ext (fromIndices_primeIndices _ n.property)
  right_inv := primeIndices_fromIndices

def indexWeight (s : Multiset ℕ) : ℕ := (s.map (·+1)).sum

def primeIndexWeight (n : ℕ) : ℕ := indexWeight (primeIndices n)

theorem weight_fromIndices (s : Multiset ℕ) : primeIndexWeight (fromIndices s) = indexWeight s := by
  simp [primeIndexWeight, primeIndices_fromIndices]

#print axioms primeIndexEquiv
end A402146
