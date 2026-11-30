import CrossingWindow
open HorizonCollision A380415Shared
namespace A380415Crossing

def light (b k n : ℕ) : Prop := 11*(input k n).minFac≤b
instance (b k n : ℕ) : Decidable (light b k n) := inferInstanceAs (Decidable (_≤_))

def count (b n : ℕ) : ℕ → ℕ
  | 0 => 0
  | d+1 => count b n d + if light b (b+d) n then 1 else 0

theorem density {b L n : ℕ} (hl : 0<L) (narrow : 5*L≤b)
    (hn : b+L≤n) (hb : 4*b^2<tail b n) (inside : tail (b+L) n≤4*(b+L)^2) :
    3*count b n L<L := by
  have accumulated (d : ℕ) (hd : d≤L) :
      tail b n+b^2+33*b*count b n d ≤ tail (b+d) n+(b+d)^2 := by
    induction d with
    | zero => simp [count]
    | succ d ih =>
      let k := b+d
      have prev := ih (by omega)
      change tail b n+b^2+33*b*count b n d ≤ tail k n+k^2 at prev
      have hk : k<n := by dsimp [k];omega
      have step' : tail k n=(input k n).totient := step hk
      have ineq : input k n+k^2=tail (k+1) n+(k+1)^2 := by unfold input;ring
      have budget : tail k n+33*b*(if light b k n then 1 else 0) ≤ input k n := by
        split
        · rename_i small
          let p := (input k n).minFac
          have big := (local_bounds hl narrow hn hb inside (by dsimp [k];omega : b≤k)
                        (by dsimp [k];omega : k<b+L)).1
          have bpos : 0<b := by omega
          have xgt : 1 < input k n := by nlinarith only [big,bpos]
          have prime : p.Prime := Nat.minFac_prime (by omega)
          obtain ⟨m,eq⟩ := Nat.minFac_dvd (input k n)
          change input k n=p*m at eq
          change 11*p≤b at small
          have mgt : 33*b<m := by
            by_contra neg
            have a := Nat.mul_le_mul_left p (show m≤33*b by omega)
            have z := Nat.mul_le_mul_left (3*b) small
            nlinarith only [a,z,eq,big]
          have loss := prime_loss p prime m
          rw [←eq,←step'] at loss
          omega
        · simp [step',Nat.totient_le]
      change tail b n+b^2+33*b*(count b n d+_)≤tail (k+1) n+(k+1)^2
      rw [Nat.mul_add]
      change tail b n+b^2+(33*b*count b n d+33*b*(if light b k n then 1 else 0))≤_
      omega
  have all := accumulated L le_rfl
  have ll := Nat.mul_le_mul_right L narrow
  by_contra neg
  have t := Nat.mul_le_mul_left (11*b) (show L≤3*count b n L by omega)
  nlinarith only [all,ll,t,hb,inside]

theorem prime_or_pair {x : ℕ} (large : 1<x)
    (h : ¬∃ p m : ℕ, p.Prime ∧ x=p*m ∧ p^2≤m) :
    x.Prime ∨ ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ x=p*q := by
  let p := x.minFac
  have prime : p.Prime := Nat.minFac_prime (by omega)
  obtain ⟨m,eq⟩ := Nat.minFac_dvd x
  change x=p*m at eq
  by_cases one : m=1
  · left; simpa [eq,one] using prime
  right
  refine ⟨p,m,prime,?_,eq⟩
  by_contra notPrime
  have pos : 0<m := by
    by_contra neg
    have zero : m=0 := by omega
    simp_all
  have md : m∣x := eq ▸ dvd_mul_left m p
  have le : p≤m.minFac := Nat.minFac_le_of_dvd (Nat.minFac_prime one).two_le ((Nat.minFac_dvd m).trans md)
  exact h ⟨p,m,prime,eq,(Nat.pow_le_pow_left le 2).trans (Nat.minFac_sq_le_self pos notPrime)⟩
end A380415Crossing
