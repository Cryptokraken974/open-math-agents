import SharedCore
open HorizonCollision A380415Certificate
namespace A380415Shared
theorem active_exact (lo hi d v : ℕ) (hl : lo≤hi) (hd : d≤hi) :
  v ∈ active lo hi d ↔ ∃ n, lo≤n ∧ n≤hi ∧ hi-d≤n ∧ tail (hi-d) n=v := by
  constructor
  · induction d generalizing v with
    | zero =>
      intro h
      simp [active] at h
      exact ⟨hi,hl,le_rfl,by omega,by simp [tail_self,h]⟩
    | succ d ih =>
      let k := hi-(d+1)
      have align : hi-d=k+1 := by dsimp [k];omega
      intro h
      have cont (hh : v ∈ ((active lo hi d).map (fun s => fastPhi (2*k+1+s))).eraseDups) :
          ∃ n, lo≤n ∧ n≤hi ∧ k≤n ∧ tail k n=v := by
        rw [List.mem_eraseDups,List.mem_map] at hh
        obtain ⟨s,hs,he⟩ := hh
        obtain ⟨n,h1,h2,h3,h4⟩ := ih s (by omega) hs
        have hkn : k<n := by omega
        refine ⟨n,h1,h2,hkn.le,?_⟩
        rw [step hkn,←align,h4,Nat.totient_eq_div_primeFactors_mul]
        exact he
      change v ∈ (if lo≤k then _ else _) at h
      split at h
      · rename_i hk
        rcases List.mem_cons.mp h with hv|hv
        · exact ⟨k,hk,by dsimp [k];omega,le_rfl,(tail_self k).trans hv.symm⟩
        · exact cont hv
      · exact cont h
  · rintro ⟨n,h1,h2,h3,rfl⟩
    exact active_covers lo hi d n h1 h2 hd h3
end A380415Shared
