import Horizon
open HorizonCollision TotientBlocks OMA.S_oeis_a380415
namespace A380415Shared

theorem tail_self (n : ℕ) : tail n n=0 := by simp [tail,odds,eval]

theorem step {k n : ℕ} (h : k<n) :
    tail k n = (2*k+1+tail (k+1) n).totient := by
  unfold tail odds
  rw [show n-k=(n-(k+1))+1 by omega,List.range'_succ]
  rfl

-- The entire dyadic interval must share a single cut, which may depend on the scale.
def band (N : ℕ) : Prop := ∃ b, min 31 (N/2) ≤ b ∧ (3200≤N → N/2≤b) ∧ b<N ∧ ∀ n, N≤n → n≤2*N → tail b n=tail b N

private theorem base400 : a 400=20 := by
  rw [A380415Certificate.eval_a]
  set_option maxRecDepth 10000 in decide +kernel

theorem dyadic (h : ∀ j, band (400*2^j)) :
    type_of% @OMA.S_oeis_a380415.main := by
  have stable : ∀ j n : ℕ, 400≤n → n≤400*2^j → a n=20 := by
    intro j
    induction j with
    | zero =>
      intro n hn ht
      simp at ht
      have eq : n=400 := by omega
      simpa [eq] using base400
    | succ j ih =>
      intro n hn ht
      let N := 400*2^j
      have hN : 400≤N := by
        dsimp [N]; have hp : 0<2^j := by positivity
        omega
      by_cases small : n≤N
      · exact ih n hn small
      obtain ⟨b,_,_,hb,he⟩ := h j
      change b<N at hb
      have ub : n≤2*N := by dsimp [N]; rw [pow_succ] at ht; omega
      exact (same hb.le (show b≤n by omega) (he n (by omega) ub)).trans (ih N hN le_rfl)
  have all : ∀ n : ℕ, 320≤n → a n=20 := by
    intro n hn
    by_cases sm : n<400
    · exact (OMA.solution n (by omega) sm).2 hn
    have big := Nat.lt_two_pow_self (n:=n)
    exact stable n n (by omega) (by omega)
  refine ⟨?_, all⟩
  intro n hn
  by_cases sm : n<400
  · exact (OMA.solution n hn sm).1
  · rw [all n (by omega)];decide

end A380415Shared
