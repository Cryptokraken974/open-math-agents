import Block
import Mathlib.Data.Int.ModEq
namespace TotientBlocks

theorem splitPrimeTriggersHit {x p i : ℕ} (hp : Nat.Prime p) (hd : p ∣ x)
    (hres : p % 3 = 1) (hi : 3 ∣ i) (hpos : 2 ≤ i) :
    3 ∣ 2*(i-1)-1+x.totient := by
  have h1 : 3 ∣ p-1 := by omega
  have h2 : p-1 ∣ x.totient := by
    simpa only [Nat.totient_prime hp] using Nat.totient_dvd_of_dvd hd
  have h3 := h1.trans h2
  omega

-- The hypothetical prime update x ↦ x-1 follows this quadratic.
-- For horizons congruent to 0 or 1 mod 3 its residues never force a hit.
theorem primePathAvoidsThree (n i : ℤ) (h : n%3=0 ∨ n%3=1) :
    (n*(n-1)-i*i+3*i-1)%3 ≠ 0 := by

  have hn : n ≡ n%3 [ZMOD 3] := by show n%3=(n%3)%3; simp
  have hi : i ≡ i%3 [ZMOD 3] := by show i%3=(i%3)%3; simp
  have e := ((((hn.mul (hn.sub_right 1)).sub (hi.mul hi)).add (hi.mul_left 3)).sub_right 1)
  change (n*(n-1)-i*i+3*i-1)%3 = _ at e
  rw [e]
  have hr : i%3=0 ∨ i%3=1 ∨ i%3=2 := by omega
  rcases h with ha | ha <;> rcases hr with hb | hb | hb <;> rw [ha,hb] <;> decide
end TotientBlocks
