import SquareBarrier
import Mathlib.NumberTheory.Fermat
import Mathlib.Data.Nat.Squarefree
open Finset
namespace A380415Square

private theorem pure_sqfree {x k : ℕ} (ho : Odd x) (he : x.totient=2^k) : Squarefree x := by
  apply Nat.squarefree_iff_prime_squarefree.mpr
  intro p hp hpp
  have hd := Nat.totient_dvd_of_dvd hpp
  rw [← pow_two,Nat.totient_prime_pow_succ hp,he,pow_one] at hd
  have pp : p ∣ 2^k := (dvd_mul_right _ _).trans hd
  have p2 := (Nat.dvd_prime Nat.prime_two).mp (hp.dvd_of_dvd_pow pp)
  have hx : p ∣ x := (dvd_mul_right _ _).trans hpp
  rcases p2 with one|two
  · exact hp.ne_one one
  · exact ho.not_two_dvd_nat (two ▸ hx)

private theorem factorData {x k p : ℕ} (ho : Odd x) (he : x.totient=2^k)
    (hm : p ∈ x.primeFactors) : ∃ i, p=Nat.fermatNumber i ∧ 2^i ≤ k := by
  have hp := Nat.prime_of_mem_primeFactors hm
  have hd := Nat.dvd_of_mem_primeFactors hm
  have hn : p≠2 := fun h => ho.not_two_dvd_nat (h ▸ hd)
  have h := Nat.totient_dvd_of_dvd hd
  rw [Nat.totient_prime hp,he] at h
  obtain ⟨e,le,eq⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp h
  have base : p=2^e+1 := by have := hp.two_le;omega
  have ne : e≠0 := by rintro rfl; simp at base;omega
  obtain ⟨i,hi⟩ := Nat.pow_of_pow_add_prime (by decide : 1<2) ne (base ▸ hp)
  exact ⟨i,by simpa [Nat.fermatNumber,hi] using base,hi ▸ le⟩

private theorem smallDiv {x k j : ℕ} (ho : Odd x) (he : x.totient=2^k)
    (sub : ∀ p ∈ x.primeFactors, ∃ i<j, p=Nat.fermatNumber i) :
    x ∣ Nat.fermatNumber j-2 := by
  have incl : x.primeFactors ⊆ (range j).image Nat.fermatNumber := by
    intro p hp
    obtain ⟨i,ij,rfl⟩ := sub p hp
    exact mem_image.mpr ⟨i,mem_range.mpr ij,rfl⟩
  have prod := prod_dvd_prod_of_subset _ _ (fun i : Nat => i) incl
  rw [Nat.prod_primeFactors_of_squarefree (pure_sqfree ho he),Finset.prod_image (fun _ _ _ _ h => Nat.fermatNumber_injective h),Nat.prod_fermatNumber] at prod
  exact prod

theorem only_preimage {x j : Nat} (ho : Odd x) (he : x.totient=2^(2^j)) :
    x=Nat.fermatNumber j := by
  by_cases top : Nat.fermatNumber j ∈ x.primeFactors
  · have hp := Nat.prime_of_mem_primeFactors top
    have eq : (Nat.fermatNumber j).totient = x.totient := by
      rw [Nat.totient_prime hp,he,Nat.fermatNumber];omega
    rcases Nat.eq_or_eq_of_totient_eq_totient (Nat.dvd_of_mem_primeFactors top) eq with h|h
    · exact h.symm
    · exact False.elim (ho.not_two_dvd_nat ⟨_,h.symm⟩)
  · have hd : x ∣ Nat.fermatNumber j-2 := smallDiv ho he (by
          intro p hm
          obtain ⟨i,rfl,le⟩ := factorData ho he hm
          have ij : i≤j := (Nat.pow_le_pow_iff_right (by decide : 1<2)).mp le
          exact ⟨i,lt_of_le_of_ne ij (fun h => top (h ▸ hm)),rfl⟩)
    have hi := Nat.three_le_fermatNumber j
    have hx := Nat.le_of_dvd (show 0<Nat.fermatNumber j-2 by omega) hd
    have hl := Nat.totient_le x
    unfold Nat.fermatNumber at hx hi
    omega

theorem half_preimage {x j : Nat} (ho : Odd x) (he : x.totient=2^(2^j-1)) :
    x=Nat.fermatNumber j-2 := by
  have pos : 0 < 2^j := by positivity
  have hd := smallDiv (j:=j) ho he (by
    intro p hm
    obtain ⟨i,rfl,le⟩ := factorData ho he hm
    exact ⟨i,(Nat.pow_lt_pow_iff_right (by decide : 1<2)).mp (by omega),rfl⟩)
  have twice : 2^(2^j)=2^(2^j-1)*2 := by
    conv_lhs => rw [show 2^j=2^j-1+1 by omega]
    rw [pow_succ]
  obtain ⟨c,hc⟩ := hd
  have hi := Nat.three_le_fermatNumber j
  have hl := Nat.totient_le x
  by_contra ne
  have hc2 : 2 ≤ c := by
    by_contra hc'
    have cases : c=0 ∨ c=1 := by omega
    rcases cases with rfl|rfl <;> simp_all <;> omega
  have ineq := Nat.mul_le_mul_left x hc2
  unfold Nat.fermatNumber at hc hi ne
  rw [twice] at hc
  rw [he] at hl
  omega
end A380415Square
