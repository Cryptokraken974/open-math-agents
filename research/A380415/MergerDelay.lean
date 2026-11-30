import SharedCut
open HorizonCollision
namespace A380415Shared

-- If all the deepest inputs are prime, a longer horizon strictly dominates
-- every shorter horizon still available at the same positive cut.
theorem prime_run_separates (b d n : ℕ) (hb : 0<b) (hn : b+d<n)
    (primeRun : ∀ k, b≤k → k<n → Nat.Prime (2*k+1+tail (k+1) n)) :
    tail b (b+d) < tail b n := by
  induction d generalizing b with
  | zero =>
    simp only [Nat.add_zero] at hn ⊢
    rw [tail_self,step hn]
    exact Nat.totient_pos.mpr (by omega)
  | succ d ih =>
    have eq : b+(d+1)=(b+1)+d := by omega
    have prev := ih (b+1) (by omega) (by omega) (fun k lo hi => primeRun k (by omega) hi)
    have pn := primeRun b le_rfl (by omega)
    have lt := Nat.totient_lt (2*b+1+tail (b+1) (b+(d+1))) (by omega)
    rw [step (by omega : b<b+(d+1)),step (by omega : b<n),Nat.totient_prime pn]
    rw [←eq] at prev
    omega

end A380415Shared
