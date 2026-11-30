import CrossingSparsity
open HorizonCollision A380415Shared LowCertificate OMA.S_oeis_a380415
namespace A380415Crossing

def scale (j : ℕ) := 400*2^j
private theorem scale_succ (j : ℕ) : scale (j+1)=2*scale j := by
  simp [scale,pow_succ];ring

structure BlockEscape (b n : ℕ) : Prop where
  time : 2*b<n
  high : 4*b^2<tail b n
  entry : tail (2*b) n≤4*(2*b)^2

theorem dyadic_locate {n : ℕ} (start : 4*400^2<tail 400 n) :
    ∃ j, BlockEscape (scale j) n := by
  have endpt : ∃ j, tail (scale j) n≤4*(scale j)^2 := by
    refine ⟨n,?_⟩
    have pow := n.lt_two_pow_self
    have le : n≤scale n := by unfold scale;omega
    simp [tail,Nat.sub_eq_zero_of_le le,TotientBlocks.odds,TotientBlocks.eval]
  let j := Nat.find endpt
  have last := Nat.find_spec endpt
  change tail (scale j) n≤4*(scale j)^2 at last
  have nz : j≠0 := by
    intro zero
    simp [zero,scale] at last
    omega
  let i := j-1
  have ij : i+1=j := by dsimp [i];omega
  have prev : 4*(scale i)^2<tail (scale i) n := by
    have before := Nat.find_min endpt (show i<j by omega)
    omega
  change _ ≤ _ at last
  rw [←ij,scale_succ] at last
  refine ⟨i,?_,prev,last⟩
  by_contra short
  by_cases far : n≤scale i
  · simp [tail,Nat.sub_eq_zero_of_le far,TotientBlocks.odds,TotientBlocks.eval] at prev
  · have cap := potential (scale i) n n (by omega) le_rfl
    rw [tail_self] at cap
    have sq := Nat.pow_le_pow_left (show n≤2*scale i by omega) 2
    nlinarith

theorem dyadic_large {b n k : ℕ} (h : BlockEscape b n) (lo : b≤k) (hi : k<2*b) :
    b^2 < input k n := by
  have outer := potential b k n lo (by have := h.time;omega)
  have link : tail k n=(input k n).totient := step (by have := h.time;omega)
  have bound := Nat.totient_le (input k n)
  have sq := Nat.pow_le_pow_left hi.le 2
  nlinarith only [outer,link,h.high,sq,bound]

theorem dyadic_sparsity {b n R : ℕ} (h : BlockEscape b n) (size : R^3≤b) :
    R*marked (heavy n) b b < 15*b := by
  have time := h.time
  have budget := charge_sum (heavy n) (b:=b) (L:=b) (n:=n) (w:=b*R) (by omega) (by
    intro k lo hi hit
    let x := input k n
    let p := x.minFac
    have big : b^2<x := dyadic_large h lo (by omega)
    have bp : 0<b := by omega
    have prime : p.Prime := Nat.minFac_prime (by change x≠1; nlinarith only [big,bp])
    obtain ⟨m,eq⟩ := Nat.minFac_dvd x
    change x=p*m at eq
    have pc : p^3≤x := of_decide_eq_true hit
    have p2 : p^2≤m := Nat.le_of_mul_le_mul_left (by calc
        p*p^2=p^3 := by ring
        _≤p*m := eq ▸ pc) prime.pos
    have fee : b*R≤m := by
      by_contra small
      have cm := Nat.pow_le_pow_left (show m≤b*R by omega) 3
      have sq := Nat.pow_lt_pow_left big (by decide : (2:Nat)≠0)
      rw [eq] at sq
      have mid := Nat.mul_le_mul_right (m^2) p2
      have scaleBound := Nat.mul_le_mul_left (b^3) size
      nlinarith only [cm,sq,mid,scaleBound]
    have cost := prime_loss p prime m
    rw [←eq] at cost
    change x.totient+b*R≤x
    omega)
  rw [show b+b=2*b by omega] at budget
  by_contra neg
  have t := Nat.mul_le_mul_left b (show 15*b≤R*marked (heavy n) b b by omega)
  nlinarith only [budget,h.entry,h.high,t]

def Dip : Prop := ∀ j n, let b:=scale j
    2*b<n → tail (2*b) n≤4*(2*b)^2 →
    ∃ k, b≤k ∧ k<2*b ∧ input k n≤b^2

theorem parent_from_dips (base : OMA.R_oeis_a380415_R1.H2) (dip : Dip) :
    type_of% @OMA.S_oeis_a380415.main := by
  have stable (n : ℕ) (lo : 320≤n) : a n=20 := by
    by_cases small : n<400
    · exact (OMA.solution n (by omega) small).2 lo
    by_cases fits : tail 400 n≤4*400^2
    · have he := base (tail 400 n) (by norm_num at fits ⊢;omega)
      rw [cutRun 400 n (by omega),A380415Certificate.run_eq]
      exact he
    obtain ⟨j,h⟩ := dyadic_locate (by omega : 4*400^2<tail 400 n)
    obtain ⟨k,l,u,bound⟩ := dip j n h.time h.entry
    exact False.elim ((Nat.not_le_of_lt (dyadic_large h l u)) bound)
  refine ⟨?_,stable⟩
  intro n hn
  by_cases short : n<400
  · exact (OMA.solution n hn short).1
  · rw [stable n (by omega)];decide
end A380415Crossing
