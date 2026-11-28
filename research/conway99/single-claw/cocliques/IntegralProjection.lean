import Mathlib.Tactic

namespace ConwayCoclique
open scoped BigOperators

/-- A zero-sum integral image of a binary vector under an orthogonal projection
vanishes. The moment hypothesis is the projection identity in coordinates. -/
theorem integralProjectionRigid {ι : Type*} [Fintype ι]
    (b d : ι → ℤ) (binary : ∀ i, b i = 0 ∨ b i = 1)
    (zeroSum : ∑ i, d i = 0)
    (moment : ∑ i, d i ^ 2 = ∑ i, b i * d i) : ∀ i, d i = 0 := by
  classical
  have hpos (i : ι) : 0 ≤ d i ^ 2 - b i * d i := by
    rcases binary i with h | h
    · simp [h, sq_nonneg]
    · by_cases h₁ : d i ≤ 0
      · rw [h, one_mul]
        nlinarith [sq_nonneg (d i)]
      · have h₂ : 0 ≤ d i - 1 := by omega
        rw [h, one_mul]
        nlinarith [mul_nonneg h₂ (show 0 ≤ d i by omega)]
  have hs : (∑ i, (d i ^ 2 - b i * d i)) = 0 := by
    rw [Finset.sum_sub_distrib, moment, sub_self]
  have hzero := (Finset.sum_eq_zero_iff_of_nonneg (fun j _ ↦ hpos j)).mp hs
  have hnon (i : ι) : 0 ≤ d i := by
    have hi := hzero i (Finset.mem_univ _)
    rcases binary i with h | h
    · rw [h, zero_mul, sub_zero] at hi
      nlinarith [sq_nonneg (d i + 1)]
    · rw [h, one_mul] at hi
      nlinarith [sq_nonneg (d i)]
  intro i
  exact (Finset.sum_eq_zero_iff_of_nonneg (fun j _ ↦ hnon j)).mp zeroSum i (Finset.mem_univ _)

#print axioms integralProjectionRigid
end ConwayCoclique
