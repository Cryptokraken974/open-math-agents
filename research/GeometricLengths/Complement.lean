import PriorLift

namespace CentralDyadic

local instance : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩

theorem weight_odd (m : ℕ) : weight (1 + 2 * m) = 1 + weight m := by
  simp only [weight, Nat.digits_add 2 (by decide) 1 m (by decide) (Or.inl (by decide)), List.sum_cons]

/-- Complementation in a block of binary digits. -/
theorem weight_complement (r j : ℕ) (hj : j < 2^r) :
    weight (2^r - 1 - j) + weight j = r := by
  induction r generalizing j with
  | zero =>
    have : j = 0 := by simpa using hj
    simp [this]
  | succ r ih =>
    rw [pow_succ] at hj ⊢
    have hp : 0 < 2^r := pow_pos (by decide) _
    have hsmall : j / 2 < 2^r := by omega
    have h := ih (j / 2) hsmall
    rcases Nat.mod_two_eq_zero_or_one j with he | ho
    · have e : 2^r * 2 - 1 - j = 1 + 2 * (2^r - 1 - j / 2) := by omega
      have f : j = 2*(j/2) := by omega
      rw [e, weight_odd, show weight j = weight (j / 2) by conv_lhs => rw [f, weight_double]]
      omega
    · have e : 2^r * 2 - 1 - j = 2 * (2^r - 1 - j / 2) := by omega
      have f : j = 1+2*(j/2) := by omega
      rw [e, weight_double, show weight j = 1 + weight (j / 2) by conv_lhs => rw [f, weight_odd]]
      omega

/-- Exact two-adic valuation of a nonzero binomial coefficient in the
    Chebyshev expansion of the dyadic geometric series. -/
theorem dyadic_basis_binomial_val (r j : ℕ) (hj : 2*j < 2^r) :
    padicValNat 2 ((2^r - 1 - j).choose j) = weight j := by
  have c := carry (2^r - 1 - 2*j) j
  rw [show 2^r - 1 - 2*j + j = 2^r - 1 - j by omega] at c
  have a := weight_complement r j (by omega)
  have b := weight_complement r (2*j) hj
  rw [weight_double] at b
  omega

/-- A single valuation at exponent two detects power-of-two lengths. -/
theorem dyadic_of_val_eq_weight_pred (L : ℕ) (hL : 0 < L)
    (h : padicValNat 2 L = weight (L - 1)) : ∃ r : ℕ, L = 2^r := by
  induction L using Nat.strong_induction_on with
  | h L ih =>
    by_cases h1 : L = 1
    · exact ⟨0, by simpa using h1⟩
    by_cases he : 2 ∣ L
    · obtain ⟨m, hm⟩ := he
      have hm0 : 0 < m := by omega
      rw [hm, padicValNat.mul (by decide) hm0.ne', padicValNat_self,
          show 2*m-1 = 1+2*(m-1) by omega, weight_odd] at h
      obtain ⟨r, hr⟩ := ih m (by omega) hm0 (by omega)
      exact ⟨r+1, by rw [hm, hr, pow_succ']⟩
    · have h0 := padicValNat.eq_zero_of_not_dvd he
      have hp := weight_pos (n := L - 1) (by omega)
      omega

open Polynomial Finset
open scoped BigOperators

/-- At the second power there is exactly one ordered complementary pair
    for each possible first exponent. -/
theorem central_square_geometric (L : ℕ) (hL : 0 < L) :
    ((∑ i ∈ Finset.range L, (X : ℕ[X])^i)^2).coeff (L-1) = L := by
  let P := ∑ i ∈ Finset.range L, (X : ℕ[X])^i
  change (P^2).coeff (L-1) = L
  have hc (i : ℕ) (hi : i < L) : P.coeff i = 1 := by
    simp [P, finsetSum_coeff, coeff_X_pow, hi]
  rw [pow_two, coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  calc
    _ = ∑ _i ∈ Finset.range (L-1+1), 1 := by
      apply Finset.sum_congr rfl
      intro i hi
      have hi' := Finset.mem_range.mp hi
      simp [hc i (by omega), hc (L-1-i) (by omega)]
    _ = L := by simp; omega

/-- Necessity direction of the length classification. -/
theorem length_dyadic_of_central_law (L : ℕ) (hL : 0 < L)
    (h : ∀ k : ℕ, padicValNat 2
      (((∑ i ∈ Finset.range L, (X : ℕ[X])^i)^(2*k)).coeff ((L-1)*k))
      = weight ((L-1)*k)) : ∃ r : ℕ, L = 2^r := by
  apply dyadic_of_val_eq_weight_pred L hL
  simpa only [Nat.mul_one, central_square_geometric L hL] using h 1

#print axioms weight_complement
#print axioms dyadic_basis_binomial_val
#print axioms length_dyadic_of_central_law
end CentralDyadic
