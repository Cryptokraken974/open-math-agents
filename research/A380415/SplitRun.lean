import CrossingWindow
open HorizonCollision A380415Shared
namespace A380415Crossing

def level (k n : ℕ) : ℤ := (input k n : ℤ) + (k : ℤ)*((k : ℤ)-1)

theorem sameLevel {k n : ℕ} (hn : k+1<n) (hp : (input (k+1) n).Prime) :
    level k n = level (k+1) n := by
  have h := step hn
  change tail (k+1) n = (input (k+1) n).totient at h
  rw [Nat.totient_prime hp] at h
  have pos := hp.two_le
  have eq : tail (k+1) n + 1 = input (k+1) n := by omega
  unfold level
  unfold input at *
  push_cast
  have he := congrArg Nat.cast (α := ℕ) (β := ℤ) eq
  push_cast at he
  linarith

theorem flat {a L n : ℕ} (hn : a+L<n)
    (pr : ∀ j, a≤j → j≤a+L → (input j n).Prime) :
    level a n = level (a+L) n := by
  induction L with
  | zero => simp
  | succ L ih =>
    exact (ih (by omega) (fun j lo hi => pr j lo (by omega))).trans
      (sameLevel (by omega) (pr _ (by omega) (by omega)))

theorem noRoot {a L n j p : ℕ} (hn : a+L<n)
    (pr : ∀ (idx : ℕ), a ≤ idx → idx ≤ a + L → (input idx n).Prime)
    (lo : a≤j) (hi : j≤a+L) (hp : 1 < p) (small : p < input j n) :
    ¬ (p : ℤ) ∣ level a n - (j : ℤ)*((j : ℤ)-1) := by
  have eq := flat (a:=a) (L:=j-a) (n:=n) (by omega)
    (fun i il ir => pr i il (by omega))
  rw [show a+(j-a)=j by omega] at eq
  rw [eq,level,add_sub_cancel_right]
  intro hd
  have hnat : p ∣ input j n := by exact_mod_cast hd
  rcases (Nat.dvd_prime (pr j lo hi)).mp hnat with h | h <;> omega

end A380415Crossing
