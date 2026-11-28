import Mathlib.Tactic

namespace ConwayClaw

/-- Finite scalar obstruction to a low-boundary strip in the auxiliary graph.
The hypotheses are the cut inequality and the two-clique boundary estimate. -/
theorem no_small_boundary (s cut : ℝ) (hlo : 23 ≤ s) (hhi : s ≤ 69)
    (hexp : 47*s*(84-s) ≤ 336*cut) (hcut : cut ≤ 72) : False := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hlo) (sub_nonneg.mpr hhi)]

/-- Distinct cliques of size twelve are either nearly identical or meet in
at most two points. Here s is their one-sided difference. -/
theorem clique_difference (s b : ℤ) (hs : 1 ≤ s) (h1 : b ≤ s*s)
    (h2 : 11*s - 12 ≤ b) : s = 1 ∨ 10 ≤ s := by
  by_contra! hn
  have hlo : 2 ≤ s := by omega
  have hhi : s ≤ 9 := by omega
  nlinarith [mul_nonneg (sub_nonneg.mpr hlo) (sub_nonneg.mpr hhi)]

/-- Trace mismatch for a 13-set with all pair scores equal to one. -/
theorem no_thirteen (y : Fin 84 → ℤ) (S : Finset (Fin 84)) (hcard : S.card = 13)
    (hpar : ∀ i ∈ S, 1 ≤ (y i - 4)^2)
    (henergy : ∑ i, (y i - 4)^2 = 5) : False := by
  have h₁ : (13:ℤ) ≤ ∑ i ∈ S, (y i - 4)^2 := by
    calc
      (13:ℤ) = ∑ i ∈ S, (1:ℤ) := by simp [hcard]
      _ ≤ ∑ i ∈ S, (y i - 4)^2 := Finset.sum_le_sum hpar
  have h₂ : (∑ i ∈ S, (y i - 4)^2) ≤ ∑ i, (y i - 4)^2 :=
    Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ S)
      (by intro i _ _; exact sq_nonneg _)
  omega

/-- Once the six pair scores are in {1,2}, failure of the signed
four-coordinate test is exactly one induced claw in the auxiliary graph. -/
theorem four_point_test (a b c d e f : ℤ)
    (ha : 1 ≤ a ∧ a ≤ 2) (hb : 1 ≤ b ∧ b ≤ 2) (hc : 1 ≤ c ∧ c ≤ 2)
    (hd : 1 ≤ d ∧ d ≤ 2) (he : 1 ≤ e ∧ e ≤ 2) (hf : 1 ≤ f ∧ f ≤ 2) :
    52 < 48 + 2*(a+b+c-d-e-f) ↔
      a=2 ∧ b=2 ∧ c=2 ∧ d=1 ∧ e=1 ∧ f=1 := by omega

/-- Triangle inequality from summing the four-point bound before the
pair-score restrictions have been established. -/
theorem averaged_triangle (dist legs : ℤ) (cap : dist ≤ 13)
    (hav : 79*dist - 81*legs ≤ 18) : dist ≤ legs := by omega

/-- The signed cut estimate excludes both one- and two-ended strips. -/
theorem no_signed_strip (size boundary : ℝ) (lo : 18 ≤ size) (hi : size ≤ 66)
    (expands : 47*size*(84-size) ≤ 672*boundary) (ends : boundary ≤ 72) : False := by
  nlinarith [mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr hi)]

#print axioms averaged_triangle
#print axioms no_signed_strip
#print axioms four_point_test
#print axioms no_small_boundary
#print axioms clique_difference
#print axioms no_thirteen
end ConwayClaw
