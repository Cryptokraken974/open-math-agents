import SharedCut
open HorizonCollision A380415Shared
namespace A380415Crossing

theorem prime_loss (p : ℕ) (hp : p.Prime) (m : ℕ) :
    (p*m).totient + m ≤ p*m := by
  induction m using Nat.strong_induction_on with
  | h m ih =>
    by_cases zero : m=0
    · simp [zero]
    by_cases hd : p ∣ m
    · obtain ⟨t,ht⟩ := hd
      have pos : 0<t := by
        by_contra h
        have e : t=0 := by omega
        simp_all
      have lt : t<m := by rw [ht]; nlinarith only [hp.two_le,pos]
      have prev := Nat.mul_le_mul_left p (ih t lt)
      rw [Nat.totient_mul_of_prime_of_dvd hp (ht ▸ dvd_mul_right p t),ht]
      simpa [Nat.mul_add] using prev
    · rw [Nat.totient_mul_of_prime_of_not_dvd hp hd]
      have le := Nat.mul_le_mul_left (p-1) (Nat.totient_le m)
      have e : p=p-1+1 := by have := hp.two_le; omega
      calc
        _ ≤ (p-1)*m+m := by omega
        _ = p*m := by conv_rhs => rw [e]; simp [Nat.add_mul]

theorem potential (a c n : ℕ) (ha : a≤c) (hc : c≤n) :
    tail a n+a^2 ≤ tail c n+c^2 := by
  induction c with
  | zero =>
    have h : a=0 := by omega
    simp [h]
  | succ k ih =>
    by_cases eq : a=k+1
    · simp [eq]
    have prev := ih (by omega) (by omega)
    have loss := Nat.totient_le (2*k+1+tail (k+1) n)
    rw [←step (by omega : k<n)] at loss
    nlinarith

def input (k n : ℕ) := 2*k+1+tail (k+1) n

theorem local_bounds {b L k n : ℕ} (hl : 0<L) (narrow : 5*L≤b)
    (hn : b+L≤n) (hb : 4*b^2<tail b n)
    (inside : tail (b+L) n≤4*(b+L)^2) (lo : b≤k) (hi : k<b+L) :
    3*b^2 < input k n ∧ ∀ p m : Nat, p.Prime → input k n=p*m → m<11*b*L := by
  have outer := potential b k n lo (by omega)
  have inner := potential (k+1) (b+L) n (by omega) hn
  have ksq : k^2 ≤ (b+L)^2 := Nat.pow_le_pow_left (by omega) _
  have ll := Nat.mul_le_mul_right L narrow
  have bl := Nat.mul_le_mul_right b narrow
  have arg : tail k n=(input k n).totient := step (by omega)
  have nogain := Nat.totient_le (input k n)
  have upper : input k n+k^2 ≤ 5*(b+L)^2 := by unfold input; nlinarith only [inner,inside]
  constructor
  · nlinarith only [outer,hb,ksq,(show tail k n ≤ input k n by rw [arg]; exact nogain),ll,bl]
  · intro p m prime eq
    have pl := prime_loss p prime m
    rw [←eq,←arg] at pl
    nlinarith only [outer,hb,upper,pl,ll]

theorem thin_window {b L k n : ℕ} (hl : 0<L) (narrow : 5*L≤b)
    (scale : 216*L^3≤b) (hn : b+L≤n) (hb : 4*b^2<tail b n)
    (inside : tail (b+L) n≤4*(b+L)^2) (lo : b≤k) (hi : k<b+L) :
    ¬∃ p m, p.Prime ∧ input k n=p*m ∧ p^2≤m := by
  obtain ⟨large,co⟩ := local_bounds hl narrow hn hb inside lo hi
  rintro ⟨p,m,prime,eq,small⟩
  have cm := co p m prime eq
  have sq := Nat.pow_le_pow_left large.le 2
  have cube := Nat.pow_le_pow_left cm.le 3
  have pp := Nat.mul_le_mul_right (m^2) small
  have scaled := Nat.mul_le_mul_left (b^3) scale
  have bp : 0<b := by omega
  have bp4 : 0<b^4 := by positivity
  rw [eq] at sq
  nlinarith only [sq,cube,pp,scaled,bp4]
end A380415Crossing
