import A402146Consecutive
import Mathlib.NumberTheory.Divisors

namespace A402146

/-- A001227, using the finite set of positive divisors of N. -/
def oddDivisorCount (N : ℕ) := (N.divisors.filter (fun d => d%2=1)).card

private def divisorFinsetEquiv {N : ℕ} (hN : 0<N) :
    OddDivisor N ≃ ↥(N.divisors.filter (fun d => d%2=1)) where
  toFun d := ⟨d.val, by
    apply Finset.mem_filter.mpr
    refine ⟨Nat.mem_divisors.mpr ⟨d.property.2,hN.ne'⟩,?_⟩
    obtain ⟨k,hk⟩ := d.property.1
    omega⟩
  invFun d := ⟨d.val, by
    obtain ⟨hdiv,ho⟩ := Finset.mem_filter.mp d.property
    refine ⟨⟨d.val/2,by change d.val%2=1 at ho; omega⟩,(Nat.mem_divisors.mp hdiv).1⟩⟩
  left_inv := by intro d; rfl
  right_inv := by intro d; rfl

theorem card_consecutive_eq_oddDivisorCount {N : ℕ} (hN : 0<N) :
    Nat.card (Consecutive N) = oddDivisorCount N := by
  rw [card_consecutive_eq_odd hN,Nat.card_congr (divisorFinsetEquiv hN)]
  rw [Nat.card_eq_fintype_card, Fintype.card_coe]
  rfl

#print axioms card_consecutive_eq_oddDivisorCount
end A402146
