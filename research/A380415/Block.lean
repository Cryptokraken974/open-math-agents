import Mathlib.Data.Nat.Totient
import Mathlib.Tactic.Linarith
namespace TotientBlocks

def eval (xs : List ℕ) (s : ℕ) : ℕ :=
  xs.foldr (fun x v => (x+v).totient) s

def hit : List ℕ → ℕ → Prop
  | [], _ => False
  | x :: xs, s => 3 ∣ x + eval xs s ∨ hit xs s

theorem phi_contraction (x : ℕ) (hx : 3 ∣ x) : 3*x.totient ≤ 2*x := by
  induction x using Nat.strong_induction_on with
  | h x ih =>
    obtain ⟨k,rfl⟩ := hx
    by_cases hz : k = 0
    · simp [hz]
    by_cases hd : 3 ∣ k
    · rw [Nat.totient_mul_of_prime_of_dvd (by decide : Nat.Prime 3) hd]
      have := ih k (by omega) hd
      omega
    · rw [Nat.totient_mul_of_prime_of_not_dvd (by decide : Nat.Prime 3) hd]
      have := Nat.totient_le k
      omega

theorem eval_le (xs : List ℕ) (s : ℕ) : eval xs s ≤ s + xs.sum := by
  induction xs with
  | nil => simp [eval]
  | cons x xs ih =>
    change (x+eval xs s).totient ≤ s + (x+xs.sum)
    have := Nat.totient_le (x+eval xs s)
    omega

theorem hit_le (xs : List ℕ) (s : ℕ) (h : hit xs s) :
    3*eval xs s ≤ 2*s+3*xs.sum := by
  induction xs with
  | nil => exact False.elim h
  | cons x xs ih =>
    change 3*(x+eval xs s).totient ≤ 2*s+3*(x+xs.sum)
    rcases h with hh | hh
    · have := phi_contraction _ hh
      have := eval_le xs s
      omega
    · have := ih hh
      have := Nat.totient_le (x+eval xs s)
      omega

theorem block_bound (xs : List ℕ) (b c s : ℕ) (hscale : 6*c ≤ 7*b)
    (hadd : xs.sum + b^2 ≤ c^2) (hseed : s ≤ 4*c^2) (h : hit xs s) :
    eval xs s ≤ 4*b^2 := by
  have hsq := Nat.pow_le_pow_left hscale 2
  have hratio : 11*c^2 ≤ 15*b^2 := by nlinarith only [hsq, Nat.zero_le (b^2)]
  have hc := hit_le xs s h
  omega
end TotientBlocks
