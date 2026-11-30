import Geometric
open Polynomial Finset
open scoped BigOperators
namespace CentralDyadic

noncomputable def geom (L : ℕ) : ℤ[X] := ∑ j ∈ range L, X^j

theorem geom_double (L : ℕ) : geom (L+L) = geom L * (1+X^L) := by
  simp only [geom, Finset.sum_range_add, mul_add, mul_one, Finset.sum_mul]
  congr 1
  apply Finset.sum_congr rfl
  intro k hk
  rw [pow_add,mul_comm]

theorem geom_repr (r : ℕ) : ∃ p, Represents (2^r-1) p ∧
    geom (2^(r+1)) = (1+X)*p := by
  induction r with
  | zero =>
    refine ⟨1,⟨1,by simp,by simp,?_,by simp [lift]⟩,?_⟩
    · intro j; by_cases h : j=0 <;> simp [coeff_one,h]
    · norm_num [geom,Finset.sum_range_succ]
  | succ r ih =>
    obtain ⟨p,hp,he⟩ := ih
    have hd : 2^(r+1)-1 = (2^r-1)+2^r := by
      have : 0 < 2^r := by positivity
      rw [pow_succ]; omega
    have dl : 2^(r+1+1) = 2^(r+1)+2^(r+1) := by
      rw [pow_succ 2 (r+1)]; omega
    refine ⟨p*(1+X^(2*2^r)),?_,?_⟩
    · rw [hd]; exact represents_mul hp (represents_double_factor r)
    · rw [dl,geom_double,he,pow_succ' 2 r,mul_assoc]

theorem square_repr (r : ℕ) : ∃ f : ℤ[X],
    f.natDegree ≤ 2^(r+1)-1 ∧ f.coeff 0 = 1 ∧ Strong f ∧
    geom (2^(r+1))^2 = lift (2^(r+1)-1) f := by
  obtain ⟨p,⟨h,hd,h0,hw,hl⟩,hg⟩ := geom_repr r
  let a := 2^r-1
  have da : 2^(r+1)-1=2*a+1 := by
    dsimp [a]; have : 0<2^r := by positivity
    rw [pow_succ]; omega
  have hh : (h^2).natDegree ≤ 2*a := natDegree_pow_le_of_le 2 hd
  refine ⟨h^2,by rw [da]; omega,?_,strong_square h hw,?_⟩
  · change Polynomial.constantCoeff (h^2)=1
    rw [map_pow, show Polynomial.constantCoeff h=1 from h0, one_pow]
  · rw [da, lift_pad _ _ hh,hg,← hl,mul_pow,mul_comm 2 a,lift_pow hd]

theorem all_dyadic (r m : ℕ) :
    let k := (2^r-1)*m
    let v := (((∑ j ∈ range (2^r), (X : ℕ[X])^j)^(2*m)).coeff k)
    0 < v ∧ padicValNat 2 v = weight k := by
  cases r with
  | zero => simp [weight]
  | succ r =>
    obtain ⟨f,fd,fc,fs,fg⟩ := square_repr r
    let d := 2^(r+1)-1
    dsimp only
    have h0 : (f^m).coeff 0 = 1 := by
      change Polynomial.constantCoeff (f^m)=1
      rw [map_pow, show Polynomial.constantCoeff f=1 from fc, one_pow]
    apply valuation_of_lift (d*m) _ (f^m) h0 (strong_pow fs m)
    let natToInt : ℕ →+* ℤ := Nat.castRingHom ℤ
    change natToInt _ = _
    rw [← coeff_map]
    simp only [Polynomial.map_pow, Polynomial.map_sum, Polynomial.map_X]
    change ((geom (2^(r+1)))^(2*m)).coeff _ = _
    rw [pow_mul,fg,←lift_pow fd]

#print axioms all_dyadic
end CentralDyadic
