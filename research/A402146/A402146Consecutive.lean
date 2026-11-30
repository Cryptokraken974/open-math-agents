import Mathlib.Data.Nat.Prime.Basic
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace A402146
/-- The two coordinates are the length and starting value. -/
abbrev Consecutive (N : ℕ) :=
  {p : ℕ × ℕ // 0 < p.1 ∧ 0 < p.2 ∧ p.1 * (2*p.2 + p.1 - 1) = 2*N}
abbrev OddDivisor (N : ℕ) := {d : ℕ // Odd d ∧ d ∣ N}
private abbrev SortedFactors (N : ℕ) :=
  {p : ℕ × ℕ // 0 < p.1 ∧ p.1 < p.2 ∧ p.1 % 2 ≠ p.2 % 2 ∧ p.1*p.2 = 2*N}
private abbrev OddEven (N : ℕ) :=
  {p : ℕ × ℕ // 0 < p.1 ∧ 0 < p.2 ∧ p.1%2=1 ∧ p.2%2=0 ∧ p.1*p.2=2*N}

private def consecutiveToSorted {N} (s : Consecutive N) : SortedFactors N := by
  refine ⟨(s.val.1,2*s.val.2+s.val.1-1),?_⟩
  rcases s with ⟨⟨k,r⟩,hk,hr,h⟩
  dsimp at *
  exact ⟨hk,by omega,by omega,h⟩
private def sortedToConsecutive {N} (s : SortedFactors N) : Consecutive N := by
  refine ⟨(s.val.1,(s.val.2-s.val.1+1)/2),?_⟩
  rcases s with ⟨⟨k,b⟩,hk,hb,hp,h⟩
  dsimp at *
  refine ⟨hk,by omega,?_⟩
  have eqn : 2*((b-k+1)/2)+k-1 = b := by omega
  rwa [eqn]
private def sortedEquiv (N : ℕ) : Consecutive N ≃ SortedFactors N where
  toFun := consecutiveToSorted
  invFun := sortedToConsecutive
  left_inv := by
    rintro ⟨⟨k,r⟩,hk,hr,h⟩
    apply Subtype.ext
    apply Prod.ext
    · rfl
    · dsimp [consecutiveToSorted, sortedToConsecutive] at *
      omega
  right_inv := by
    rintro ⟨⟨k,b⟩,hk,hb,hp,h⟩
    apply Subtype.ext
    apply Prod.ext
    · rfl
    · dsimp [consecutiveToSorted, sortedToConsecutive] at *
      omega

private def orient {N} (s : SortedFactors N) : OddEven N := by
  refine ⟨if s.val.1%2=1 then s.val else s.val.swap,?_⟩
  rcases s with ⟨⟨a,b⟩,ha,hb,hp,h⟩
  dsimp at *
  split
  · exact ⟨ha,by dsimp;omega,by dsimp;assumption,by dsimp;omega,h⟩
  · exact ⟨by dsimp;omega,ha,by dsimp;omega,by dsimp;omega,by simpa [Nat.mul_comm] using h⟩
private def unorient {N} (s : OddEven N) : SortedFactors N := by
  refine ⟨if s.val.1<s.val.2 then s.val else s.val.swap,?_⟩
  rcases s with ⟨⟨a,b⟩,ha,hb,oa,eb,h⟩
  dsimp at *
  split
  · exact ⟨ha,by dsimp;assumption,by dsimp;omega,h⟩
  · exact ⟨hb,by dsimp;omega,by dsimp;omega,by simpa [Nat.mul_comm] using h⟩
private def orientEquiv (N : ℕ) : SortedFactors N ≃ OddEven N where
  toFun := orient
  invFun := unorient
  left_inv := by
    rintro ⟨⟨a,b⟩,ha,hb,hp,h⟩
    apply Subtype.ext
    by_cases oa : a%2=1
    · simp [orient,unorient,oa,hb]
    · simp [orient,unorient,oa,Nat.not_lt.mpr hb.le]
  right_inv := by
    rintro ⟨⟨a,b⟩,ha,hb,oa,eb,h⟩
    apply Subtype.ext
    by_cases lt : a<b
    · simp [orient,unorient,oa,lt]
    · simp [orient,unorient,eb,lt]

private def oddEvenToDivisor {N} (s : OddEven N) : OddDivisor N := by
  refine ⟨s.val.1,?_⟩
  rcases s with ⟨⟨a,b⟩,ha,hb,oa,eb,h⟩
  dsimp at *
  refine ⟨⟨a/2,by omega⟩,b/2,?_⟩
  have he : b = 2*(b/2) := by omega
  have h2 : 2*N = 2*(a*(b/2)) := calc
    2*N = a*b := h.symm
    _ = a*(2*(b/2)) := congrArg (a*·) he
    _ = _ := by ring
  omega
private def divisorToOddEven {N} (hN : 0<N) (s : OddDivisor N) : OddEven N := by
  refine ⟨(s.val,2*(N/s.val)),?_⟩
  rcases s with ⟨d,⟨m,hm⟩,hd⟩
  have nz : 0<d := by omega
  have eqn := Nat.mul_div_cancel' hd
  have pos : 0<N/d := by cases hq : N/d with
    | zero => rw [hq, Nat.mul_zero] at eqn; omega
    | succ q => omega
  refine ⟨nz,by dsimp;omega,by dsimp;omega,by dsimp;omega,?_⟩
  dsimp
  rw [show d*(2*(N/d))=2*(d*(N/d)) by ring,eqn]
private def divisorEquiv {N} (hN : 0<N) : OddEven N ≃ OddDivisor N where
  toFun := oddEvenToDivisor
  invFun := divisorToOddEven hN
  left_inv := by
    rintro ⟨⟨a,b⟩,ha,hb,oa,eb,h⟩
    apply Subtype.ext
    apply Prod.ext
    · rfl
    · change 2*(N/a)=b
      have d : a ∣ N := (oddEvenToDivisor (N:=N) ⟨(a,b),ha,hb,oa,eb,h⟩).property.2
      have eqn := Nat.mul_div_cancel' d
      apply Nat.eq_of_mul_eq_mul_left ha
      calc a*(2*(N/a)) = 2*(a*(N/a)) := by ring
           _ = a*b := by rw [eqn,h]
  right_inv := by rintro ⟨d,hd⟩; rfl

def consecutiveOddEquiv {N : ℕ} (hN : 0<N) : Consecutive N ≃ OddDivisor N :=
  ((sortedEquiv N).trans (orientEquiv N)).trans (divisorEquiv hN)

theorem card_consecutive_eq_odd {N : ℕ} (hN : 0<N) :
    Nat.card (Consecutive N) = Nat.card (OddDivisor N) :=
  Nat.card_congr (consecutiveOddEquiv hN)

theorem interval_sum_twice (r k : ℕ) (hr : 0 < r) :
    2 * (∑ j ∈ Finset.range k, (r+j)) = k*(2*r+k-1) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, Nat.mul_add, ih]
    let u := 2*r+k-1
    have hu : u+1 = 2*r+k := by dsimp [u]; omega
    change k*u+2*(r+k) = (k+1)*(2*r+(k+1)-1)
    have hu' : 2*r+(k+1)-1 = u+1 := by omega
    rw [hu']
    nlinarith [hu]

theorem consecutive_iff_sum {N k r : ℕ} (hr : 0<r) :
    k*(2*r+k-1)=2*N ↔ (∑ j ∈ Finset.range k, (r+j))=N := by
  rw [← interval_sum_twice r k hr]
  omega

theorem oddDivisor_finite {N : ℕ} (hN : 0<N) : Finite (OddDivisor N) := by
  let f (d : OddDivisor N) : Fin (N+1) := ⟨d.val, Nat.lt_succ_of_le (Nat.le_of_dvd hN d.property.2)⟩
  exact Finite.of_injective f (by intro a b h; exact Subtype.ext (congrArg Fin.val h))

theorem consecutive_finite {N : ℕ} (hN : 0<N) : Finite (Consecutive N) := by
  let := oddDivisor_finite hN
  exact Finite.of_injective _ (consecutiveOddEquiv hN).injective

#print axioms card_consecutive_eq_odd

end A402146
