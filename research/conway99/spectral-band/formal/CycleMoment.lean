import Mathlib.Combinatorics.SimpleGraph.DegreeSum
import Mathlib.Tactic

/-! A short-cycle moment inequality for an unlabeled 84-vertex exterior. -/
namespace ConwayShortCycles
open scoped BigOperators

theorem momentIdentity (A : Fin 84 → Fin 84 → ℤ)
    (hs : ∀ i j, A i j = A j i) (hd : ∀ i, A i i = 0)
    (hb : ∀ i j, A i j * A i j = A i j)
    (hm : (∑ i, ∑ j, A i j) = 1008) :
    let d := fun i => ∑ j, A i j
    let w := fun i j => A i j + ∑ k, A i k * A j k
    (∑ i, ∑ j, if i = j then 0 else w i j * (w i j - 1)) =
      10248 + 2 * ∑ i, (d i - 12)^2 +
      ∑ i, ∑ j, if i = j then 0 else (w i j - 1)*(w i j - 2) := by
  classical
  dsimp only
  let d (i : Fin 84) := ∑ j, A i j
  let w (i j : Fin 84) := A i j + ∑ k, A i k * A j k
  change (∑ i, ∑ j, if i = j then 0 else w i j * (w i j - 1)) =
      10248 + 2 * ∑ i, (d i - 12)^2 +
      ∑ i, ∑ j, if i = j then 0 else (w i j - 1)*(w i j - 2)
  have hcol (j : Fin 84) : ∑ i, A i j = d j :=
    Finset.sum_congr rfl (fun i _ ↦ hs i j)
  have diag (i : Fin 84) : w i i = d i := by simp [w,d,hd,hb]
  have row (i : Fin 84) : ∑ j, w i j = d i + ∑ k, A i k * d k := by
    unfold w
    rw [Finset.sum_add_distrib, Finset.sum_comm (f := fun j k ↦ A i k * A j k)]
    simp_rw [← Finset.mul_sum, hcol]
    rfl
  have total : (∑ i, ∑ j, w i j) = 1008 + ∑ i, (d i)^2 := by
    simp_rw [row]
    rw [Finset.sum_add_distrib, Finset.sum_comm (f := fun i k ↦ A i k * d k)]
    simp_rw [← Finset.sum_mul, hcol, ← sq]
    change (∑ i, ∑ j, A i j) + _ = _
    rw [hm]
  have single (i j : Fin 84) :
      (if i = j then 0 else w i j * (w i j-1)) =
      (if i = j then 0 else (w i j-1)*(w i j-2)) +
      (2*w i j - 2) - (if i = j then 2*d i-2 else 0) := by
    by_cases he : i = j
    · subst j; simp [diag]
    · simp only [he, if_false]; ring
  have sh : (∑ i, (d i - 12)^2) = (∑ i, (d i)^2) - 12096 := by
    have l (i : Fin 84) : (d i - 12)^2 = (d i)^2 - 24*d i + 144 := by ring
    simp_rw [l]
    simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
      Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    have hh : ∑ i, d i = 1008 := hm
    rw [hh]; ring
  simp_rw [single]
  simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
    Finset.sum_ite_eq, Finset.mem_univ, if_true, Finset.sum_const, Finset.card_univ,
    Fintype.card_fin, nsmul_eq_mul]
  have hh : ∑ i, d i = 1008 := hm
  rw [total, hh, sh]
  ring

#print axioms momentIdentity
end ConwayShortCycles
