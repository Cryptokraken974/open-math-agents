import Block
import OMAReductions.R_oeis_a380415_R1
namespace TotientBlocks

def odds (b d : ℕ) := (List.range' b d).map (fun i => 2*i+1)

theorem oddsSum (b d : ℕ) : (odds b d).sum + b^2 = (b+d)^2 := by
  induction d with
  | zero => simp [odds]
  | succ d ih =>
    simp only [odds,List.range'_1_concat,List.map_append,List.sum_append,List.map_cons,
      List.map_nil,List.sum_cons,List.sum_nil,Nat.add_zero] at *
    nlinarith only [ih]

def SingleHit : Prop := ∀ b : ℕ, 400 ≤ b → ∀ s : ℕ, s ≤ 4*(b+b/6)^2 →
    hit (odds b (b/6)) s

theorem uniformSeed (h : SingleHit) (d b : ℕ) (hb : 400 ≤ b) :
    eval (odds b d) 0 ≤ 4*b^2 := by
  induction d using Nat.strong_induction_on generalizing b with
  | h d ih =>
    have hd := oddsSum b d
    by_cases short : d ≤ b/6
    · have hl : b+d ≤ 2*b := by omega
      have hs := Nat.pow_le_pow_left hl 2
      have hv := eval_le (odds b d) 0
      nlinarith only [hd,hs,hv,Nat.zero_le (b^2)]
    · let k := b/6
      have hk : 0 < k := by dsimp [k]; omega
      have hk' : k ≤ d := by dsimp [k]; omega
      have hi := ih (d-k) (by omega) (b+k) (by omega)
      have hab := block_bound (odds b k) b (b+k) (eval (odds (b+k) (d-k)) 0)
        (by dsimp [k]; omega) (oddsSum b k).le hi (h b hb _ hi)
      have split : odds b d = odds b k ++ odds (b+k) (d-k) := by
        unfold odds
        rw [← List.map_append, List.range'_append_1, Nat.add_sub_of_le hk']
      rw [split]; exact (by simpa only [eval,List.foldr_append] using hab)

theorem nestEval (l : List ℕ) : OMA.S_oeis_a380415.nest l = eval l 0 := by
  induction l with
  | nil => rfl
  | cons x l ih => simp only [OMA.S_oeis_a380415.nest,eval,List.foldr_cons] at *; rw [ih]

theorem impliesH3 (h : SingleHit) : OMA.R_oeis_a380415_R1.H3 := by
  intro n hn
  have hu := uniformSeed h (n-400) 400 (by decide)
  rw [nestEval,List.range_eq_range',List.drop_range']
  norm_num only [Nat.mul_one,Nat.zero_add]
  exact hu.trans (by decide)
end TotientBlocks
