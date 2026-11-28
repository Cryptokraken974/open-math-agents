import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Tactic

/-! Moment rigidity for the integral 84 by 84 matrix of row sum 22. -/
namespace ConwayPacking
open Matrix
open scoped BigOperators

/-- The first two moments coincide. Integrality makes the term t(t−1) nonnegative
entrywise, forcing every entry to lie in {0,1}. The diagonal assumption is unnecessary. -/
theorem momentBinary {n : ℕ} (D : Matrix (Fin n) (Fin n) ℤ)
    (sym : ∀ i j, D i j = D j i) (k : ℤ)
    (rows : ∀ i, ∑ j, D i j = k) (sq : (D*D).trace = n*k) :
    ∀ i j, D i j = 0 ∨ D i j = 1 := by
  classical
  have tr : (∑ i, ∑ j, D i j * D i j) = n*k := by
    calc
      _ = (D*D).trace := by
        simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply]
        apply Finset.sum_congr rfl
        intro i _
        apply Finset.sum_congr rfl
        intro j _
        rw [sym j i]
      _ = n*k := sq
  have tot : ∑ i, ∑ j, D i j = n*k := by simp [rows]
  let f (i j : Fin n) := D i j * D i j - D i j
  have hn (i j : Fin n) : 0 ≤ f i j := by
    by_cases h : D i j ≤ 0
    · have hh := mul_nonneg_of_nonpos_of_nonpos h (show D i j -1 ≤ 0 by omega)
      dsimp [f]; linarith
    · have hh := mul_nonneg (show 0 ≤ D i j by omega) (show 0 ≤ D i j-1 by omega)
      dsimp [f]; linarith
  have hz : (∑ i, ∑ j, f i j) = 0 := by simp only [f, Finset.sum_sub_distrib, tr, tot, sub_self]
  intro i j
  have hi := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ ↦
    Finset.sum_nonneg (fun j _ ↦ hn i j))).mp hz i (Finset.mem_univ i)
  have hij := (Finset.sum_eq_zero_iff_of_nonneg (fun j _ ↦ hn i j)).mp hi j (Finset.mem_univ j)
  have hf : D i j * (D i j - 1) = 0 := by dsimp [f] at hij; linarith
  rcases mul_eq_zero.mp hf with h|h
  · exact Or.inl h
  · exact Or.inr (by omega)

#print axioms momentBinary
end ConwayPacking
