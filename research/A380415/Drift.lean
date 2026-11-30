import Residue
import Mathlib.Tactic.IntervalCases
namespace TotientBlocks

theorem drift (i x y : ℤ) :
  4*(y+2*i-3)+(2*(i-1)-3)^2 =
    4*x+(2*i-3)^2 - 4*(x-1-y) := by ring

theorem prime_path (n i : ℤ) :
    4*(n*(n-1)-i*i+3*i-1) + (2*i-3)^2 = (2*n-1)^2+4 := by ring

theorem no_filter (k i : ℤ) (p : ℕ) (hp : p ∈ [3,5,7,11,13]) :
    ¬ (p:ℤ) ∣ (9+15015*k)*((9+15015*k)-1)-i*i+3*i-1 := by
  intro hd
  let n : ℤ := 9+15015*k
  have hq : (n*(n-1)-i*i+3*i-1) ≡ 0 [ZMOD (p:ℤ)] :=
    Int.modEq_zero_iff_dvd.mpr hd
  have hmod : n ≡ 9 [ZMOD (p:ℤ)] := by
    have hm : (p:ℤ) ∣ 15015 := by
      simp only [List.mem_cons,List.not_mem_nil,or_false] at hp
      rcases hp with h|h|h|h|h <;> subst p <;> decide
    have ht := (Int.modEq_zero_iff_dvd.mpr (dvd_mul_of_dvd_left hm k)).add_left 9
    simpa [n] using ht
  let y := 2*i-3
  have he := (hq.mul_left 4).add_right (y^2)
  rw [prime_path n i] at he
  have hh := ((hmod.mul_left 2).sub_right 1)
  have hw := (hh.mul hh).add_right 4
  norm_num at hw
  have claim : y^2 ≡ 293 [ZMOD (p:ℤ)] := by
    simpa only [Int.reduceMul,Int.zero_add,Int.reduceSub,Int.reduceAdd,pow_two] using he.symm.trans (by simpa only [pow_two] using hw)
  have bound : 0 ≤ y%(p:ℤ) ∧ y%(p:ℤ)<p := by
    have pp : (0:ℤ)<p := by
      simp only [List.mem_cons,List.not_mem_nil,or_false] at hp
      rcases hp with h|h|h|h|h <;> subst p <;> decide
    exact ⟨Int.emod_nonneg _ pp.ne',Int.emod_lt_of_pos _ pp⟩
  have hy : y ≡ y%(p:ℤ) [ZMOD (p:ℤ)] := by show y%_=(y%_)%_; simp
  have ht := (hy.mul hy).symm.trans (by simpa only [pow_two] using claim)
  change ((y%(p:ℤ))*(y%(p:ℤ)))%(p:ℤ) = 293%(p:ℤ) at ht
  generalize y%(p:ℤ)=r at ht bound
  simp only [List.mem_cons,List.not_mem_nil,or_false] at hp
  rcases hp with h|h|h|h|h <;> subst p <;> norm_num at bound ht <;>
    obtain ⟨r0,r1⟩ := bound <;> interval_cases r <;> norm_num at ht
end TotientBlocks
