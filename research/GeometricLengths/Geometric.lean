import PriorLift

open Polynomial Finset
open scoped BigOperators
namespace CentralDyadic

def Weak (f : ℤ[X]) := ∀ j, (2 : ℤ) ^ weight j ∣ f.coeff j

theorem weak_mul {f g : ℤ[X]} (hf : Weak f) (hg : Weak g) : Weak (f*g) := by
  intro j
  rw [coeff_mul]
  apply Finset.dvd_sum
  intro p hp
  have h : p.1+p.2=j := mem_antidiagonal.mp hp
  apply dvd_trans (pow_dvd_pow (2:ℤ) (h ▸ weight_add_le p.1 p.2))
  rw [pow_add]
  exact mul_dvd_mul (hf _) (hg _)

def Represents (d : ℕ) (p : ℤ[X]) :=
  ∃ f : ℤ[X], f.natDegree ≤ d ∧ f.coeff 0 = 1 ∧ Weak f ∧ lift d f = p

theorem represents_mul {d e : ℕ} {p q : ℤ[X]} (hp : Represents d p) (hq : Represents e q) :
    Represents (d+e) (p*q) := by
  obtain ⟨f,fd,fc,fw,fl⟩ := hp
  obtain ⟨g,gd,gc,gw,gl⟩ := hq
  exact ⟨f*g,natDegree_mul_le_of_le fd gd,by simp [fc,gc],weak_mul fw gw,
    by rw [lift_mul fd gd,fl,gl]⟩

theorem lift_mono_top (d : ℕ) (k : ℤ) : lift d (monomial d k) = C k * X^d := by
  rw [lift, homogenize_monomial (le_refl d), MvPolynomial.aeval_monomial, Finsupp.prod_fintype, Fin.prod_univ_two] <;> simp

theorem weight_two_pow (r : ℕ) : weight (2^r) = 1 := by
  induction r with
  | zero => decide
  | succ r ih => simpa [pow_succ', weight_double] using ih

theorem weak_sub_mono {f : ℤ[X]} (hf : Weak f) (r : ℕ) :
    Weak (f - monomial (2^r) 2) := by
  intro j
  rw [coeff_sub]
  refine dvd_sub (hf j) ?_
  by_cases hj : j=2^r
  · subst j; simp [weight_two_pow]
  · simp [coeff_monomial,Ne.symm hj]

theorem represents_double_factor (r : ℕ) : Represents (2^r) (1 + X^(2*2^r)) := by
  induction r with
  | zero =>
    let f : ℤ[X] := 1 - monomial 1 2
    refine ⟨f, ?_, ?_, ?_, ?_⟩
    · exact (natDegree_sub_le ..).trans (max_le (by simp) (natDegree_monomial_le _))
    · simp [f,coeff_monomial]
    · apply weak_sub_mono (r:=0)
      intro j
      by_cases hj : j = 0 <;> simp [coeff_one,hj]
    · change lift 1 (1 - monomial 1 2) = 1 + X ^ 2
      rw [show lift 1 (1 - monomial 1 2) = lift 1 1 - lift 1 (monomial 1 2) by
        simp [lift,homogenize_sub],lift_mono_top]
      simp [lift,homogenize_one]
      ring
  | succ r ih =>
    obtain ⟨f,fd,fc,fw,fl⟩ := ih
    let d := 2^r
    have hp : 2^(r+1) = d + d := by dsimp [d]; rw [pow_succ]; omega
    have hn : 2^(r+1) ≠ 0 := by positivity
    let g : ℤ[X] := f*f - monomial (2^(r+1)) 2
    refine ⟨g,?_,?_,weak_sub_mono (weak_mul fw fw) (r+1),?_⟩
    · apply (natDegree_sub_le ..).trans
      apply max_le _ (natDegree_monomial_le _)
      rw [hp]
      exact natDegree_mul_le_of_le fd fd
    · simp [g,coeff_sub,fc,coeff_monomial,hn]
    · change lift _ (f*f - monomial _ 2) = _
      rw [show lift (2^(r+1)) (f*f - monomial (2^(r+1)) 2) =
        lift (2^(r+1)) (f*f) - lift (2^(r+1)) (monomial (2^(r+1)) 2) by simp [lift,homogenize_sub],
        lift_mono_top,hp,lift_mul fd fd,fl]
      change (1+X^(2*d))*(1+X^(2*d))-C 2*X^(d+d) = 1+X^(2*(d+d))
      simp only [map_ofNat] 
      rw [← two_mul d, mul_comm 2 (2*d), pow_mul]
      ring
end CentralDyadic
