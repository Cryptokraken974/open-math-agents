import RestrictedGrowth
import A402146Consecutive
import Mathlib.Tactic.Ring

namespace RestrictedGrowth

def shapeAt (k r : ℕ) : List ℕ := List.replicate k 0 ++ [r]

theorem shapeAt_final (k r : ℕ) : finalExtrasOnly (shapeAt k r) := by
  induction k with
  | zero => simp [shapeAt,finalExtrasOnly]
  | succ k ih => simpa [shapeAt,List.replicate_succ,finalExtrasOnly] using ih

theorem final_shape {as : List ℕ} (hn : as ≠ []) (hf : finalExtrasOnly as) :
    ∃ k r, as = shapeAt k r := by
  induction as with
  | nil => contradiction
  | cons a as ih =>
    by_cases h : as=[]
    · subst as; exact ⟨0,a,rfl⟩
    · obtain ⟨hc,ht⟩ := hf
      obtain ⟨k,r,eqn⟩ := ih h ht
      rcases hc with rfl | q
      · exact ⟨k+1,r,by simp [shapeAt,List.replicate_succ,eqn]⟩
      · contradiction

/-- Sum of the (one-based) labels with their multiplicities, starting at s. -/
def indexWeight : ℕ → List ℕ → ℕ
  | _,[] => 0
  | s,a::as => s*(a+1)+indexWeight (s+1) as

theorem shape_weight (k r s : ℕ) :
    2*indexWeight s (shapeAt k r)=(k+1)*(2*s+k)+2*r*(s+k) := by
  induction k generalizing s with
  | zero => simp [shapeAt,indexWeight]; ring
  | succ k ih =>
    change 2*(s*(0+1)+indexWeight (s+1) (shapeAt k r))=_
    have hh := ih (s+1)
    nlinarith

theorem shape_weight_one (k r : ℕ) :
    2*indexWeight 1 (shapeAt k r)=(k+1)*(2*(r+1)+(k+1)-1) := by
  rw [shape_weight]
  have : 2*(r+1)+(k+1)-1=2*(r+1)+k := by omega
  rw [this]
  ring

abbrev UniqueShape (N : ℕ) := {as : List ℕ //
    (∃! w : List ℕ, Growth 0 w ∧ ∀ j, w.count j = multiplicity as j) ∧
    indexWeight 1 as = N}

@[simp] theorem shapeAt_length (k r : ℕ) : (shapeAt k r).length=k+1 := by simp [shapeAt]
@[simp] theorem shapeAt_last (k r : ℕ) : (shapeAt k r).getLast?=some r := by simp [shapeAt]

def shapeToInterval {N : ℕ} (hN : 0<N) (v : UniqueShape N) : A402146.Consecutive N := by
  refine ⟨(v.val.length, v.val.getLast?.getD 0 + 1),?_⟩
  rcases v with ⟨as,hu,hw⟩
  have hn : as≠[] := by rintro rfl; simp [indexWeight] at hw; omega
  obtain ⟨k,r,rfl⟩ := final_shape hn ((literal_unique_iff as).mp hu)
  simp only [shapeAt_length,shapeAt_last,Option.getD_some]
  exact ⟨by omega,by omega,by rw [←shape_weight_one,hw]⟩

def intervalToShape {N : ℕ} (v : A402146.Consecutive N) : UniqueShape N := by
  refine ⟨shapeAt (v.val.1-1) (v.val.2-1),?_⟩
  rcases v with ⟨⟨k,r⟩,hk,hr,hw⟩
  cases k with
  | zero => contradiction
  | succ k =>
    cases r with
    | zero => contradiction
    | succ r =>
      refine ⟨(literal_unique_iff _).mpr (shapeAt_final _ _),?_⟩
      dsimp at *
      have h := shape_weight_one k r
      nlinarith

def shapeIntervalEquiv {N : ℕ} (hN : 0<N) : UniqueShape N ≃ A402146.Consecutive N where
  toFun := shapeToInterval hN
  invFun := intervalToShape
  left_inv := by
    rintro ⟨as,hu,hw⟩
    have hn : as≠[] := by rintro rfl; simp [indexWeight] at hw; omega
    obtain ⟨k,r,rfl⟩ := final_shape hn ((literal_unique_iff as).mp hu)
    apply Subtype.ext
    simp [intervalToShape,shapeToInterval]
  right_inv := by
    rintro ⟨⟨k,r⟩,hk,hr,hw⟩
    apply Subtype.ext
    simp only [intervalToShape,shapeToInterval,shapeAt_length,shapeAt_last,Option.getD_some]
    congr 1 <;> omega

def uniqueOddEquiv {N : ℕ} (hN : 0<N) : UniqueShape N ≃ A402146.OddDivisor N :=
  (shapeIntervalEquiv hN).trans (A402146.consecutiveOddEquiv hN)

theorem unique_count {N : ℕ} (hN : 0<N) :
    Nat.card (UniqueShape N) = Nat.card (A402146.OddDivisor N) :=
  Nat.card_congr (uniqueOddEquiv hN)

end RestrictedGrowth
