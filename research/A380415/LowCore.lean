import Horizon
import OddBound
open A380415Certificate HorizonCollision TotientBlocks OMA.S_oeis_a380415
namespace LowCertificate
theorem phiFast (n : Nat) : n.totient = fastPhi n := Nat.totient_eq_div_primeFactors_mul n

def audit (k cap : Nat) (pre post : List Nat) : Bool :=
  pre.all (fun t => decide (t ≤ cap)) &&
  (List.range (cap^2+1)).all (fun x =>
    !(x % 2 == 1 && decide (2*k+1 ≤ x) && pre.contains (fastPhi x)) ||
        post.contains (x-(2*k+1)))

theorem back {k cap v : Nat} {pre post : List Nat} (checked : audit k cap pre post = true)
    (even : Even v) (belongs : fastPhi (2*k+1+v) ∈ pre) : v ∈ post := by
  simp only [audit,Bool.and_eq_true] at checked
  let x := 2*k+1+v
  have hphi : fastPhi x ≤ cap := by simpa using List.all_eq_true.mp checked.1 _ belongs
  have odd : Odd x := by obtain ⟨t,ht⟩ := even; exact ⟨k+t,by dsimp [x];omega⟩
  have bound := A380415Inverse.odd_le_phi_sq x odd
  rw [phiFast] at bound
  have hsq := Nat.pow_le_pow_left hphi 2
  have inrange : x ∈ List.range (cap^2+1) := List.mem_range.mpr (by omega)
  have h := List.all_eq_true.mp checked.2 _ inrange
  have mod2 : x % 2 = 1 := by obtain ⟨t,ht⟩ := odd; omega
  have add : 2*k+1 ≤ x := by dsimp [x];omega
  have mem : pre.contains (fastPhi x) = true := List.contains_iff_mem.mpr belongs
  have sub : x-(2*k+1)=v := by dsimp [x]; omega
  have yes : fastPhi x ∈ pre := belongs
  simpa [mod2,add,sub,List.contains_iff_mem,yes] using h

theorem forward {k cap v : Nat} {pre post targets : List Nat}
    (hk : 0 < k) (checked : audit k cap pre post = true)
    (prev : ∀ w, Even w → run k w ∈ targets → w ∈ pre)
    (ev : Even v) (bad : run (k+1) v ∈ targets) : v ∈ post := by
  apply back checked ev
  apply prev _ _ bad
  rw [← phiFast]; exact Nat.totient_even (by omega)

theorem tailEven (b n : Nat) (h : 0 < b) : Even (tail b n) := by
  unfold tail odds
  cases n-b with
  | zero => simp [eval]
  | succ d =>
    simp only [List.range'_succ,List.map_cons,eval,List.foldr_cons]
    exact Nat.totient_even (by omega)

theorem cutRun (b n : Nat) (h : b ≤ n) : a n = run b (tail b n) := by
  rw [splice b n h,run_eq]
  simp [odds,eval,List.foldr_map,List.range_eq_range',Function.comp_def]
end LowCertificate
