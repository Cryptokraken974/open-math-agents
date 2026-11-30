import FermatBarrier
open HorizonCollision LowCertificate TotientBlocks OMA.S_oeis_a380415
namespace A380415Square

private theorem peel {b n : ℕ} (h : b < n) :
    tail b n = (2*b+1+tail (b+1) n).totient := by
  unfold tail odds
  rw [show n-b=(n-(b+1))+1 by omega,List.range'_succ]
  rfl

theorem exclude_pair (j n : ℕ) (hn : 2 ≤ n) :
    a n ≠ 2^(2^(j+2)) ∧ a n ≠ 2^(2^(j+2)-1) := by
  let y := 2^(2^(j+1))
  have h1 : 2 ≤ 2^(j+1) := by
    rw [pow_succ]
    have h : 0 < 2^j := by positivity
    omega
  have hy : 4 ≤ y := Nat.pow_le_pow_right (by decide : 0<2) h1
  have dy : 4 ∣ y := pow_dvd_pow 2 h1
  have ty : ¬3 ∣ y := fun h => (by decide : ¬3 ∣ 2) (Nat.prime_three.dvd_of_dvd_pow h)
  have ys : y^2=2^(2^(j+2)) := by
    dsimp [y]
    rw [←pow_mul,show 2^(j+2)=2^(j+1)*2 by rw [pow_succ]]
  have ha : a n=tail 0 n := by
    rw [splice 0 n (by omega)]
    simp [eval,odds]
  have p0 := peel (b:=0) (n:=n) (by omega)
  have p1 := peel (b:=1) (n:=n) (by omega)
  simp only [Nat.reduceMul,Nat.reduceAdd,Nat.zero_add] at p0 p1
  obtain ⟨s,hs⟩ := tailEven 1 n (by decide)
  obtain ⟨t,ht⟩ := tailEven 2 n (by decide)
  have o1 : Odd (1+tail 1 n) := ⟨s,by omega⟩
  have o2 : Odd (3+tail 2 n) := ⟨t+1,by omega⟩
  constructor
  · intro h
    have e := only_preimage o1 (p0.symm.trans (ha.symm.trans h))
    unfold Nat.fermatNumber at e
    have h' : tail 1 n=2^(2^(j+2)) := by omega
    have e' := only_preimage o2 (p1.symm.trans h')
    unfold Nat.fermatNumber at e'
    exact every_cut 2 n y hy dy ty (by omega)
  · intro h
    have e := half_preimage o1 (p0.symm.trans (ha.symm.trans h))
    unfold Nat.fermatNumber at e
    exact every_cut 1 n y hy dy ty (by omega)
end A380415Square
