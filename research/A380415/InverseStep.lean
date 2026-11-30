import InverseList
open A380415Certificate
namespace LowCertificate

def test (k : Nat) (pre post : List Nat) : Bool :=
  pre.all fun t => (invList t t).all fun x =>
    decide (x < 2*k+1) || post.contains (x-(2*k+1))

theorem backList {k v : Nat} {pre post : List Nat} (hc : test k pre post = true)
    (ev : Even v) (hv : fastPhi (2*k+1+v) ∈ pre) : v ∈ post := by
  let x := 2*k+1+v
  have odd : Odd x := by obtain ⟨t,ht⟩ := ev; exact ⟨k+t,by dsimp [x];omega⟩
  have mem : x.totient ∈ pre := by simpa only [phiFast] using hv
  have h := List.all_eq_true.mp (List.all_eq_true.mp hc _ mem) _ (invComplete _ x odd le_rfl)
  have lo : ¬ x < 2*k+1 := by dsimp [x];omega
  have sub : x-(2*k+1)=v := by dsimp [x];omega
  simpa [lo,sub,List.contains_iff_mem] using h

theorem stepList {k v : Nat} {pre post targets : List Nat}
    (hk : 0 < k) (hc : test k pre post = true)
    (prev : ∀ w, Even w → run k w ∈ targets → w ∈ pre)
    (ev : Even v) (bad : run (k+1) v ∈ targets) : v ∈ post := by
  apply backList hc ev
  apply prev _ _ bad
  rw [← phiFast]; exact Nat.totient_even (by omega)
end LowCertificate
