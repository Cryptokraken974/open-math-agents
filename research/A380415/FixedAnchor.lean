import Horizon
namespace HorizonCollision

def Hits16 (n : Nat) : Prop :=
  ∃ b : Nat, 320 ≤ b+16 ∧ b+16 < n ∧ n ≤ 2*b ∧ tail b n = tail b (b+16)

theorem fixedAnchorSuffices (h : ∀ n : Nat, 400 ≤ n → Hits16 n) :
    type_of% @OMA.S_oeis_a380415.main := by
  apply reduction
  intro n hn
  obtain ⟨b,base,smaller,half,eq⟩ := h n hn
  exact ⟨b+16,b,base,smaller,half,by omega,eq⟩
end HorizonCollision
