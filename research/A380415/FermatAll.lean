import FermatOutput
open OMA.S_oeis_a380415
namespace A380415Square
theorem all_horizons (j n : ℕ) :
    a n ≠ 2^(2^(j+2)) ∧ a n ≠ 2^(2^(j+2)-1) := by
  by_cases hn : 2 ≤ n
  · exact exclude_pair j n hn
  have h : 2 ≤ 2^(j+2) := by
    rw [pow_succ]
    have h : 0 < 2^(j+1) := by positivity
    omega
  have u : 1 < (2:ℕ)^(2^(j+2)) := one_lt_pow₀ (by decide) (by omega)
  have v : 1 < (2:ℕ)^(2^(j+2)-1) := one_lt_pow₀ (by decide) (by omega)
  have low : n=0 ∨ n=1 := by omega
  rcases low with rfl|rfl
  · have ha : a 0=0 := by decide
    omega
  · have ha : a 1=1 := by decide
    omega
end A380415Square
