import Block
namespace A380415Inverse

theorem odd_le_phi_sq (n : ℕ) (ho : Odd n) : n ≤ n.totient ^ 2 := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases h1 : n = 1
    · simp [h1]
    have hp := Nat.minFac_prime h1
    obtain ⟨m, hmul⟩ := Nat.minFac_dvd n
    have oddprod : Odd (n.minFac * m) := hmul ▸ ho
    obtain ⟨hop,hom⟩ := Nat.odd_mul.mp oddprod
    have pos : 0 < m := by obtain ⟨k,hk⟩ := hom; omega
    have gt := hp.one_lt
    have lt : m < n := by nlinarith [hmul]
    have im := ih m lt hom
    have pge : 3 ≤ n.minFac := by obtain ⟨k,hk⟩ := hop; omega
    have mult (a : ℕ) (ha : n.minFac ≤ a^2) : n ≤ (a*m.totient)^2 := by
      calc
        n = n.minFac*m := hmul
        _ ≤ a^2*m.totient^2 := Nat.mul_le_mul ha im
        _ = _ := by ring
    by_cases hd : n.minFac ∣ m
    · have eq := Nat.totient_mul_of_prime_of_dvd hp hd
      rw [← hmul] at eq
      rw [eq]; exact mult _ (by nlinarith)
    · have eq := Nat.totient_mul_of_prime_of_not_dvd hp hd
      rw [← hmul] at eq
      rw [eq]; apply mult
      have w : (n.minFac-1)+1=n.minFac := by omega
      nlinarith [Nat.zero_le (((n.minFac-1)-2)^2), Nat.sub_add_cancel (show 2 ≤ n.minFac-1 by omega)]
end A380415Inverse
