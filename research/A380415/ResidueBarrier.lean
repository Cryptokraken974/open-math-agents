import IntervalBarrier
namespace A380415Residue

-- A k is an outer approximation to states at cut k.
structure Envelope (q : Nat) (A : Nat → Nat → Prop) (b : Nat) : Prop where
  seed : ∀ n, b≤n → A n 0
  down : ∀ k x y, b≤k → A k x → y≤x → Even y → y%q=x%q → A k y
  step : ∀ k v, b≤k → A (k+1) v → A k (2*k+1+v).totient

theorem finite_path {q b n : Nat} {A : Nat → Nat → Prop} (h : Envelope q A b)
    (p : Nat → Nat) (hn : b≤n) (initial : p n=2*n+1)
    (pr : ∀ k, b≤k → k≤n → (p k).Prime)
    (fit : ∀ k, b≤k → k<n →
      2*k+1≤p k ∧ p k-(2*k+1)≤p (k+1)-1 ∧
      Even (p k-(2*k+1)) ∧ (p k-(2*k+1))%q=(p (k+1)-1)%q) :
    A b (p b-1) := by
  have gen (d k : Nat) (hk : b≤k) (endAt : k+d=n) : A k (p k-1) := by
    induction d generalizing k with
    | zero =>
      have eq : k=n := by omega
      subst k
      have ok := h.step n 0 hn (h.seed _ (by omega))
      rw [Nat.add_zero,←initial,Nat.totient_prime (pr n hn le_rfl)] at ok
      exact ok
    | succ d ih =>
      have previous := ih (k+1) (by omega) (by omega)
      obtain ⟨lo,le,ev,cong⟩ := fit k hk (by omega)
      have ok := h.step k _ hk (h.down (k+1) _ _ (by omega) previous le ev cong)
      rw [show 2*k+1+(p k-(2*k+1))=p k by omega,Nat.totient_prime (pr k hk (by omega))] at ok
      exact ok
  exact gen (n-b) b le_rfl (by omega)
end A380415Residue
