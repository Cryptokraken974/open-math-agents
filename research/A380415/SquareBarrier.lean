import LowCore
import Mathlib.NumberTheory.LegendreSymbol.QuadraticReciprocity
import Mathlib.Data.Nat.Factorization.Induction

namespace A380415Square

private theorem signedPow (p j : ℕ) (hp : p%24=23) :
    p^j % 24 = 1 ∨ p^j % 24 = 23 := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [pow_succ,Nat.mul_mod,hp]
    rcases ih with h|h <;> rw [h] <;> decide

theorem odd_not_square_sub_two (x y : ℕ) (odd : Odd x)
    (hy : 4 ≤ y) (four : 4 ∣ y) (three : ¬ 3 ∣ y) : x.totient + 2 ≠ y^2 := by
  have h8 : y^2 % 8=0 := by
    obtain ⟨k,hk⟩ := four
    have h : y^2=8*(2*k^2) := by rw [hk];ring
    simp [h]
  have h3 : y^2 % 3=1 := by
    have dis : y%3=1 ∨ y%3=2 := by omega
    rw [pow_two,Nat.mul_mod];rcases dis with h|h <;> rw [h] <;> decide
  have ys : 16 ≤ y^2 := by nlinarith
  revert odd
  induction x using Nat.recOnPosPrimePosCoprime with
  | zero => simp
  | one => simp; omega
  | coprime a b ha hb hab _ _ =>
    intro odd eq
    obtain ⟨oa,ob⟩ := Nat.odd_mul.mp odd
    have a3 : 2<a := by obtain ⟨k,h⟩:=oa;omega
    have b3 : 2<b := by obtain ⟨k,h⟩:=ob;omega
    obtain ⟨s,hs⟩ := Nat.totient_even a3
    obtain ⟨t,ht⟩ := Nat.totient_even b3
    rw [Nat.totient_mul hab,hs,ht] at eq
    have e : y^2=4*(s*t)+2 := by nlinarith [eq]
    omega
  | prime_pow p j hp hj =>
    intro odd eq
    cases j with
    | zero => omega
    | succ j =>
      rw [Nat.totient_prime_pow_succ hp] at eq
      have p2 := hp.two_le
      have pn : p ≠ 2 := by
        rintro rfl; rw [pow_succ] at odd; exact (by decide : ¬ Odd (2 : Nat)) (Nat.odd_mul.mp odd).2
      cases j with
      | zero =>
        simp at eq
        have yd : y-1+1=y := by omega
        have hyprod := congrArg (fun a : Nat => a*(y+1)) yd
        have ppred : p-1+1=p := by omega
        have fact : p=(y-1)*(y+1) := by nlinarith [eq,hyprod,yd,ppred]
        have dvd : y-1 ∣ p := ⟨y+1,fact⟩
        rcases (Nat.dvd_prime hp).mp dvd with h|h
        · omega
        · nlinarith [eq,yd]
      | succ j =>
        let t := p^(j+1)*(p-1)
        have et : t+2=y^2 := eq
        have pt : p ∣ t := by dsimp [t]; rw [pow_succ]; exact dvd_mul_of_dvd_left (dvd_mul_left _ _) _
        letI : Fact p.Prime := ⟨hp⟩
        have hz := (ZMod.natCast_eq_zero_iff t p).mpr pt
        have ecast := congrArg (fun z : Nat => (z : ZMod p)) et
        push_cast at ecast
        have sq : IsSquare (2 : ZMod p) := ⟨(y : ZMod p),by simpa [hz,pow_two] using ecast⟩
        have pp := (ZMod.exists_sq_eq_two_iff pn).mp sq
        have d : p-1 ∣ t := dvd_mul_left _ _
        have rt : t%24=14 := by omega
        have p7 : p%8=7 := by
          rcases pp with he|he
          · have dd : 8 ∣ p-1 := by omega
            have := dd.trans d;omega
          · exact he
        have p23 : p%24=23 := by
          by_cases h : p%3=1
          · have dd : 3 ∣ p-1 := by omega
            have := dd.trans d;omega
          · by_cases h0 : p%3=0
            · have := (show 3 ∣ p by omega).trans pt; omega
            · omega
        have pm : (p-1)%24=22 := by omega
        change (p^(j+1)*(p-1))%24=14 at rt
        rw [Nat.mul_mod,pm] at rt
        rcases signedPow p (j+1) p23 with h|h <;> rw [h] at rt <;> contradiction
open HorizonCollision LowCertificate TotientBlocks OMA.S_oeis_a380415

theorem every_cut (b n y : ℕ) (hy : 4 ≤ y) (four : 4 ∣ y) (three : ¬ 3 ∣ y) :
    tail b n + 2 ≠ y^2 := by
  unfold tail odds
  cases hd : n-b with
  | zero => simp [eval]; nlinarith
  | succ d =>
    simp only [List.range'_succ,List.map_cons,eval,List.foldr_cons]
    have ev := tailEven (b+1) (b+1+d) (by omega)
    unfold tail odds at ev
    rw [show b+1+d-(b+1)=d by omega] at ev
    obtain ⟨t,ht⟩ := ev
    apply odd_not_square_sub_two _ _ _ hy four three
    exact ⟨b+t,by unfold eval at ht; omega⟩

theorem output (n y : ℕ) (hy : 4 ≤ y) (four : 4 ∣ y) (three : ¬3 ∣ y) :
    a n + 2 ≠ y^2 := by
  rw [splice 0 n (by omega)]
  simpa [eval,odds] using every_cut 0 n y hy four three

end A380415Square
