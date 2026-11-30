import SharedCut
namespace A380415Interval

def Closed (U : ℕ → ℕ) (b : ℕ) := ∀ k, b≤k → ∀ v, Even v → v≤U (k+1) →
    (2*k+1+v).totient≤U k

private theorem propagate {U : ℕ → ℕ} {b : ℕ} (h : Closed U b) (d k : ℕ) (hk : b≤k)
    (prime : (2*(k+d)+1).Prime) : 2*(k+d)≤U k := by
  induction d generalizing k with
  | zero =>
    have bound := h k hk 0 (by decide) (Nat.zero_le _)
    simpa [Nat.totient_prime (by simpa using prime : (2*k+1).Prime)] using bound
  | succ d prev =>
    have prime' : (2*((k+1)+d)+1).Prime := by convert prime using 1 <;> ring
    have ih := prev (k+1) (by omega) prime'
    have ev : Even (2*(d+1)) := ⟨d+1,by omega⟩
    have bound := h k hk _ ev (show 2*(d+1)≤U (k+1) by omega)
    rw [show 2*k+1+2*(d+1)=2*(k+(d+1))+1 by ring,Nat.totient_prime prime] at bound
    omega

theorem impossible (U : ℕ → ℕ) (b : ℕ) : ¬Closed U b := by
  intro h
  obtain ⟨p,hp,prime⟩ := Nat.exists_infinite_primes (2*b+U b+3)
  have odd := prime.odd_of_ne_two (by omega)
  obtain ⟨m,hm⟩ := odd
  have pr : (2*(b+(m-b))+1).Prime := by convert prime using 1 <;> omega
  have huge := propagate h (m-b) b le_rfl pr
  omega
end A380415Interval
