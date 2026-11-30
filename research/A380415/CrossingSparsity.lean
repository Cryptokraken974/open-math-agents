import LastCrossing
open HorizonCollision A380415Shared
namespace A380415Crossing

def marked (P : ℕ → Bool) (b : ℕ) : ℕ → ℕ
  | 0 => 0
  | d+1 => marked P b d + if P (b+d) then 1 else 0

def heavy (n k : ℕ) : Bool := decide ((input k n).minFac^3 ≤ input k n)

theorem charge_sum (P : ℕ → Bool) {b L n w : ℕ} (hn : b+L≤n)
    (pay : ∀ k, b≤k → k<b+L → P k=true → (input k n).totient+w ≤ input k n) :
    tail b n+b^2+w*marked P b L ≤ tail (b+L) n+(b+L)^2 := by
  have cover (d : ℕ) (hd : d≤L) :
      tail b n+b^2+w*marked P b d ≤ tail (b+d) n+(b+d)^2 := by
    induction d with
    | zero => simp [marked]
    | succ d ih =>
      let k := b+d
      have prev := ih (by omega)
      change _ ≤ tail k n+k^2 at prev
      have hi : k<b+L := by dsimp [k];omega
      have lo : b≤k := by dsimp [k];omega
      have next : tail k n=(input k n).totient := step (by omega)
      have exactSum : input k n+k^2=tail (k+1) n+(k+1)^2 := by unfold input;ring
      have localPay : tail k n+w*(if P k then 1 else 0) ≤ input k n := by
        cases z : P k with
        | false => simpa [next] using Nat.totient_le (input k n)
        | true => simpa [next] using pay k lo hi z
      change _+w*(marked P b d+(if P k then 1 else 0))≤tail (k+1) n+(k+1)^2
      rw [Nat.mul_add]
      omega
  exact cover L le_rfl

theorem sparsity {b L n R : ℕ} (h : lastAt b n) (hl : 0<L)
    (narrow : 5*L≤b) (size : 216*R^3≤b) :
    R*marked (heavy n) b L<L := by
  have hn := enough_length h narrow
  obtain ⟨bb,_,over,stay⟩ := h
  have inside := stay (b+L) (by omega) hn
  have budget := charge_sum (heavy n) (w:=11*b*R) hn (by
    intro k lo hi mark
    let x := input k n
    let p := x.minFac
    have large : 3*b^2<x := (local_bounds hl narrow hn over inside lo hi).1
    have prime : p.Prime := Nat.minFac_prime (by change x≠1; nlinarith only [large,bb])
    obtain ⟨m,eq⟩ := Nat.minFac_dvd x
    change x=p*m at eq
    have cube : p^3≤x := of_decide_eq_true mark
    have pp : p^2≤m := by
      apply Nat.le_of_mul_le_mul_left _ prime.pos
      · calc
          p*p^2 = p^3 := by ring
          _ ≤ p*m := eq ▸ cube
    have fee : 11*b*R ≤ m := by
      by_contra small
      have cm := Nat.pow_le_pow_left (show m≤11*b*R by omega) 3
      have sq := Nat.pow_le_pow_left large.le 2
      rw [eq] at sq
      have sm := Nat.mul_le_mul_right (m^2) pp
      have scaled := Nat.mul_le_mul_left (b^3) size
      have pos : 0<b^4 := by positivity
      nlinarith only [cm,sq,sm,scaled,pos]
    have loss := prime_loss p prime m
    rw [←eq] at loss
    change x.totient+11*b*R≤x
    omega)
  have ll := Nat.mul_le_mul_right L narrow
  by_contra neg
  have t := Nat.mul_le_mul_left (11*b) (show L≤R*marked (heavy n) b L by omega)
  nlinarith only [budget,over,inside,ll,t]

theorem unmarked {n k : ℕ} (big : 1 < input k n) (hm : heavy n k=false) :
    (input k n).Prime ∨ ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ input k n=p*q := by
  apply prime_or_pair big
  rintro ⟨p,m,prime,eq,pp⟩
  have div : p ∣ input k n := ⟨m,eq⟩
  have le := Nat.minFac_le_of_dvd prime.two_le div
  have lc := Nat.pow_le_pow_left le 3
  have cube : (input k n).minFac^3 ≤ input k n := by
    have z := Nat.mul_le_mul_left p pp
    nlinarith only [lc,z,eq]
  simp [heavy,cube] at hm
end A380415Crossing
