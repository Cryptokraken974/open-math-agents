import Mathlib.LinearAlgebra.Matrix.Symmetric
import Mathlib.Tactic

/-! Saturation at 504 edges on the 84 labelled exterior vertices. -/

namespace ConwayPacking
open scoped BigOperators
open Matrix

/-- The label overlap matrix W has diagonal 2 and total 2016, since each of the
fourteen labels is incident with twelve pairs. No mixed codegree hypotheses occur. -/
theorem outerSaturation (A W : Matrix (Fin 84) (Fin 84) ℤ)
    (sym : ∀ x y, A x y = A y x) (diag : ∀ x, A x x = 0)
    (bin : ∀ x y, A x y * A x y = A x y)
    (total : (∑ i, ∑ j, A i j) = 1008)
    (wdiag : ∀ i, W i i = 2) (wtotal : (∑ i, ∑ j, W i j) = 2016)
    (cap : ∀ x y, x ≠ y → (A * A) x y + A x y + W x y ≤ 2) :
    (∀ i, ∑ j, A i j = 12) ∧
    ∀ x y, (A*A) x y + A x y = (if x=y then 12 else 0) + 2 - W x y := by
  classical
  let d (x : Fin 84) := ∑ y, A x y
  have sumd : ∑ x, d x = 1008 := total
  have dc (x : Fin 84) : (A*A) x x = d x := by
    change (∑ y, A x y*A y x) = ∑ y, A x y
    apply Finset.sum_congr rfl
    intro y _
    rw [sym y x, bin]
  have col (z : Fin 84) : ∑ x, A x z = d z :=
    Finset.sum_congr rfl (fun x _ ↦ sym x z)
  have cc (x : Fin 84) : ∑ y, (A*A) x y = ∑ z, A x z * d z := by
    simp only [Matrix.mul_apply]
    rw [Finset.sum_comm]
    simp_rw [← Finset.mul_sum]
    rfl
  have sq : ∑ x, ∑ y, (A*A) x y = ∑ z, d z ^ 2 := by
    simp_rw [cc]
    rw [Finset.sum_comm]
    simp_rw [← Finset.sum_mul, col, pow_two]
  let slack (x y : Fin 84) := (if x = y then d x else 0) + 2 - (A*A) x y - A x y - W x y
  have nonneg (x y : Fin 84) : 0 ≤ slack x y := by
    by_cases h : x = y
    · subst y; simp [slack, dc, diag, wdiag]
    · have hc := cap x y h
      simp only [slack, if_neg h]; omega
  have tt : ∑ x, ∑ y, slack x y = 12096 - ∑ z, d z ^ 2 := by
    simp only [slack, Finset.sum_sub_distrib, Finset.sum_add_distrib, Finset.sum_const,
      Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, Finset.sum_ite_eq, Finset.mem_univ,
      if_true, sq, sumd, total, wtotal]
    ring
  have lin (x : Fin 84) : (d x - 12)^2 = d x^2 - 24 * d x + 144 := by ring
  have ss : ∑ x, (d x - 12)^2 = ∑ x, d x^2 - 12096 := by
    simp_rw [lin]
    simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, sumd,
      Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    ring
  have pos : 0 ≤ ∑ x, (d x - 12)^2 := Finset.sum_nonneg (fun i _ ↦ sq_nonneg _)
  have slpos : 0 ≤ ∑ x, ∑ y, slack x y :=
    Finset.sum_nonneg (fun i _ ↦ Finset.sum_nonneg (fun j _ ↦ nonneg i j))
  have zero : ∑ x, ∑ y, slack x y = 0 := by omega
  have zsq : ∑ x, (d x - 12)^2 = 0 := by omega
  have deg (x : Fin 84) : d x = 12 := by
    have h := (Finset.sum_eq_zero_iff_of_nonneg (fun k _ ↦ sq_nonneg (d k-12))).mp zsq x
      (Finset.mem_univ x)
    nlinarith
  refine ⟨deg, ?_⟩
  intro i j
  have zr := (Finset.sum_eq_zero_iff_of_nonneg (fun k _ ↦
    Finset.sum_nonneg (fun l _ ↦ nonneg k l))).mp zero i (Finset.mem_univ i)
  have zv := (Finset.sum_eq_zero_iff_of_nonneg (fun k _ ↦ nonneg i k)).mp zr j (Finset.mem_univ j)
  simp only [slack, deg i] at zv
  linarith

#print axioms outerSaturation
end ConwayPacking
