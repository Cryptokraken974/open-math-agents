import A402146PrimeIndex
import A402146General
import A402146Shapes
import A402146DivisorCount
import Mathlib.Data.List.Permutation

namespace A402146
open RestrictedGrowth

/-- Count distinct restricted-growth orderings of the prime indices of n. -/
noncomputable def sequenceValue (n : ℕ) : ℕ := by
  classical
  exact ((primeIndices n).permutations.toFinset.filter (Growth 0)).card

theorem sequenceValue_one_iff (n : ℕ) :
    sequenceValue n = 1 ↔ ∃! w : List ℕ, Growth 0 w ∧ w.Perm (primeIndices n) := by
  classical
  unfold sequenceValue
  rw [Finset.card_eq_one_iff_existsUnique]
  apply existsUnique_congr
  intro w
  simp [List.mem_permutations, and_comm]

private theorem canonical_counts (as : List ℕ) (j : ℕ) :
    (canonical as).count j = multiplicity as j :=
  ((fits_iff_growth_content as _).mp (canon_fits as)).2 j

private theorem canonical_weight (as : List ℕ) (s : ℕ) :
    ((canonical as).map (s+·)).sum = RestrictedGrowth.indexWeight s as := by
  induction as generalizing s with
  | nil => simp [canonical,RestrictedGrowth.indexWeight]
  | cons a as ih =>
    simp only [canonical, List.map_cons, List.map_append, List.map_replicate,
      List.map_map, List.sum_cons, List.sum_append, List.sum_replicate_nat,
      Nat.add_zero, RestrictedGrowth.indexWeight]
    have eqn : (fun x => s + Nat.succ x) = ((s+1)+·) := by funext x; omega
    simp only [Function.comp_def, eqn, ih]
    ring

private theorem shape_weight_eq {n : ℕ} {as : List ℕ}
    (h : (primeIndices n).Perm (canonical as)) :
    primeIndexWeight n = RestrictedGrowth.indexWeight 1 as := by
  change ((primeIndices n).map (·+1)).sum = _
  have eqn : (fun x : ℕ => x+1) = (1+·) := by funext x; omega
  rw [eqn, (h.map _).sum_eq, canonical_weight]

private theorem shape_unique_eq {n : ℕ} {as : List ℕ}
    (h : (primeIndices n).Perm (canonical as)) :
    sequenceValue n = 1 ↔ ∃! w : List ℕ, Growth 0 w ∧
      ∀ j, w.count j = multiplicity as j := by
  rw [sequenceValue_one_iff]
  apply existsUnique_congr
  intro w
  apply and_congr_right
  intro _
  rw [List.perm_iff_count]
  simp only [fun j => h.count_eq j, canonical_counts]

def UnitNumbers (N : ℕ) := {n : ℕ // 0 < n ∧ sequenceValue n = 1 ∧ primeIndexWeight n = N}

private noncomputable def shapeToNumber {N} (v : UniqueShape N) : UnitNumbers N := by
  let n := fromIndices (canonical v.val : Multiset ℕ)
  have h : (primeIndices n).Perm (canonical v.val) :=
    Multiset.coe_eq_coe.mp (primeIndices_fromIndices _)
  exact ⟨n,fromIndices_pos _, (shape_unique_eq h).mpr v.property.1,
    (shape_weight_eq h).trans v.property.2⟩

private theorem shapeToNumber_bijective (N : ℕ) : Function.Bijective (shapeToNumber (N:=N)) := by
  constructor
  · intro a b hab
    apply Subtype.ext
    apply multiplicity_injective
    have he := congrArg (fun x : UnitNumbers N => (primeIndices x.val : Multiset ℕ)) hab
    change (primeIndices (fromIndices (canonical a.val : Multiset ℕ)) : Multiset ℕ) =
           (primeIndices (fromIndices (canonical b.val : Multiset ℕ)) : Multiset ℕ) at he
    simp only [primeIndices_fromIndices] at he
    intro j
    simpa only [←canonical_counts] using (Multiset.coe_eq_coe.mp he).count_eq j
  · rintro ⟨n,hn,hu,hw⟩
    obtain ⟨w,⟨hg,hc⟩,_⟩ := (sequenceValue_one_iff n).mp hu
    obtain ⟨as,hs⟩ := shape_of_growth hg
    have h : (primeIndices n).Perm (canonical as) := by
      apply List.perm_iff_count.mpr
      intro j
      rw [←hc.count_eq, hs, canonical_counts]
    refine ⟨⟨as, (shape_unique_eq h).mp hu, (shape_weight_eq h).symm.trans hw⟩,?_⟩
    apply Subtype.ext
    change fromIndices (canonical as : Multiset ℕ) = n
    rw [←Multiset.coe_eq_coe.mpr h]
    exact fromIndices_primeIndices _ hn

noncomputable def numberShapeEquiv (N : ℕ) : UnitNumbers N ≃ UniqueShape N :=
  (Equiv.ofBijective shapeToNumber (shapeToNumber_bijective N)).symm

noncomputable def numberOddDivisorEquiv {N : ℕ} (hN : 0<N) : UnitNumbers N ≃ OddDivisor N :=
  (numberShapeEquiv N).trans (uniqueOddEquiv hN)

/-- The A402146 observation, with positions counted as actual positive integers. -/
theorem oddDivisor_identity {N : ℕ} (hN : 0<N) :
    Nat.card {n : ℕ // 0 < n ∧ sequenceValue n = 1 ∧ primeIndexWeight n = N} =
      oddDivisorCount N := by
  exact (Nat.card_congr ((numberShapeEquiv N).trans (shapeIntervalEquiv hN))).trans
    (card_consecutive_eq_oddDivisorCount hN)

#print axioms oddDivisor_identity
end A402146
