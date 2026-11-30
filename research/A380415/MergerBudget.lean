import MergerDelay
open HorizonCollision
namespace A380415Shared

def energy (n : ℕ) := n*(n-1)

private theorem energy_succ (k : ℕ) : energy (k+1)=energy k+2*k := by
  cases k <;> simp [energy] <;> ring

def loss (b : ℕ) : ℕ → ℕ
  | 0 => 0
  | d+1 =>
    let x := 2*b+1+tail (b+1) (b+(d+1))
    (x-1-x.totient)+loss (b+1) d

theorem energy_balance (b d : ℕ) (hb : 0<b) :
    tail b (b+d)+loss b d+energy b=energy (b+d) := by
  induction d generalizing b with
  | zero => simp [loss,tail_self]
  | succ d ih =>
    have eq : b+(d+1)=b+1+d := by omega
    have inner := ih (b+1) (by omega)
    rw [←eq,energy_succ] at inner
    have lt := Nat.totient_lt (2*b+1+tail (b+1) (b+(d+1))) (by omega)
    rw [step (by omega : b<b+(d+1)),loss]
    omega

theorem necessary_loss (b d e : ℕ) (hb : 0<b)
    (sameState : tail b (b+d)=tail b (b+e)) :
    loss b d+energy (b+e)=loss b e+energy (b+d) := by
  have hx := energy_balance b d hb
  have hy := energy_balance b e hb
  omega
theorem loss_iff (b d e : ℕ) (hb : 0<b) :
    tail b (b+d)=tail b (b+e) ↔
    loss b d+energy (b+e)=loss b e+energy (b+d) := by
  constructor
  · exact necessary_loss b d e hb
  · intro h
    have hx := energy_balance b d hb
    have hy := energy_balance b e hb
    omega
end A380415Shared
