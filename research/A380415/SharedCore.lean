import SharedCut
open HorizonCollision A380415Certificate
namespace A380415Shared

def active (lo hi : ℕ) : ℕ → List ℕ
  | 0 => [0]
  | d+1 =>
    let k := hi-(d+1)
    let next := ((active lo hi d).map (fun s => fastPhi (2*k+1+s))).eraseDups
    if lo≤k then 0::next else next

theorem active_covers (lo hi d n : ℕ) (hl : lo≤n) (hn : n≤hi) (hd : d≤hi)
    (hc : hi-d≤n) : tail (hi-d) n ∈ active lo hi d := by
  induction d with
  | zero =>
    have eq : n=hi := by omega
    simp [eq,tail_self,active]
  | succ d ih =>
    let k := hi-(d+1)
    have align : hi-d=k+1 := by dsimp [k];omega
    by_cases eq : k=n
    · have hk : lo≤k := by omega
      change tail k n ∈ _
      rw [←eq,tail_self]
      simp [active,k] at hk ⊢
      simp [hk]
    · have less : k<n := by dsimp [k] at *;omega
      have old := ih (by omega) (by omega)
      have link : tail k n ∈ ((active lo hi d).map (fun s => fastPhi (2*k+1+s))).eraseDups := by
        rw [List.mem_eraseDups,List.mem_map]
        refine ⟨tail (hi-d) n,old,?_⟩
        rw [align,step less]
        exact (Nat.totient_eq_div_primeFactors_mul _).symm
      change tail k n ∈ (if lo≤k then _ else _)
      split
      · exact List.mem_cons_of_mem _ link
      · exact link

end A380415Shared
