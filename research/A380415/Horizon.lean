import Global
import H1
open TotientBlocks OMA.S_oeis_a380415
namespace HorizonCollision

def tail (b n : ℕ) : ℕ := eval (odds b (n-b)) 0

theorem splice (b n : ℕ) (h : b ≤ n) : a n = eval (odds 0 b) (tail b n) := by
  have split : odds 0 b ++ odds b (n-b) = odds 0 n := by
    unfold odds
    rw [← List.map_append]
    have eq := List.range'_append_1 (s := 0) (m := b) (n := n-b)
    simpa [Nat.add_sub_of_le h] using congrArg (List.map (fun i : ℕ => 2*i+1)) eq
  unfold a
  rw [List.range_eq_range', nestEval]
  change eval (odds 0 n) 0 = _
  rw [← split]
  simp only [eval, List.foldr_append,tail]

theorem same {m n b : ℕ} (hm : b ≤ m) (hn : b ≤ n)
    (he : tail b n = tail b m) : a n = a m := by
  rw [splice b n hn, splice b m hm, he]

-- The cut must be in the inner half for this to be a genuinely local hypothesis.
def LocalReturn : Prop := ∀ n : ℕ, 400 ≤ n →
    ∃ m b : ℕ, 320 ≤ m ∧ m < n ∧ n ≤ 2*b ∧ b ≤ m ∧ tail b n = tail b m

theorem reduction (returns : LocalReturn) : type_of% @OMA.S_oeis_a380415.main := by
  have stable (n : ℕ) : 320 ≤ n → a n = 20 := by
    induction n using Nat.strong_induction_on with
    | h n ih =>
      intro hn
      by_cases hs : n < 400
      · exact (OMA.solution n (by omega) hs).2 hn
      · obtain ⟨m,b,hm,lt,_,cut,he⟩ := returns n (by omega)
        exact (same cut (by omega) he).trans (ih m lt hm)
  refine ⟨?_,stable⟩
  intro n hn
  by_cases h : n < 400
  · exact (OMA.solution n hn h).1
  · rw [stable n (by omega)]; decide
end HorizonCollision
