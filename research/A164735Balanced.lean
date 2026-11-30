import Mathlib.Data.Nat.Digits.Defs
import Mathlib.Data.Multiset.Sort
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Fin.VecNotation
import Mathlib.Tactic.FinCases
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Finite.Sigma

/-!
OEIS A164735 — balanced histogram count. This standalone file reduces the complete H1 count to five inequalities on the digits of each live balanced histogram. The final declaration states the upstream H1 formula with its actual decimal digit and sorting operations. The two remaining assumptions are positivity of h0 and the four interior lower bounds.

Original family and classification by billylubanski, parent reduction by Mapika. Weighted-fiber argument adapted and generalized from Left to Solve PR 139211.
-/

namespace A164735Balanced

namespace KaprekarBorrow

-- Digits are stored least significant first. Signed columns allow us to
-- represent subtraction without prematurely truncating a negative Nat.
def value : List Int → Int
  | [] => 0
  | x :: xs => x + 10 * value xs

inductive Trace : Int → List Int → List Int → Int → Prop
  | nil (b : Int) : Trace b [] [] b
  | col {b c e x d : Int} {xs ds : List Int}
      (eqn : x - b = d - 10*c) (tail : Trace c xs ds e) :
      Trace b (x :: xs) (d :: ds) e

theorem evalTrace {b e : Int} {xs ds : List Int} (h : Trace b xs ds e) :
    value xs - b = value ds - (10 : Int)^xs.length * e := by
  induction h with
  | nil => simp [value]
  | col eqn tail ih =>
    simp only [value, List.length_cons, Int.pow_succ]
    simp only [Int.mul_comm _ (10 : Int), Int.mul_assoc] at *
    omega

-- Signed columns from the two sorted input words give their numerical difference.
theorem valueDifference (pairs : List (Int × Int)) :
    value (pairs.map (fun p => p.1 - p.2)) =
    value (pairs.map Prod.fst) - value (pairs.map Prod.snd) := by
  induction pairs with
  | nil => rfl
  | cons p ps ih => simp only [List.map_cons, value]; omega

theorem passLow (g : List Int) {xs ds : List Int}
    (tail : Trace 1 xs ds 0) :
    Trace 1 (g.map (fun d => -d) ++ xs) (g.map (fun d => 9-d) ++ ds) 0 := by
  induction g with
  | nil => exact tail
  | cons a as ih => exact Trace.col (by dsimp; omega) ih

theorem passHigh (g : List Int) : Trace 0 g g 0 := by
  induction g with
  | nil => exact Trace.nil 0
  | cons a as ih => exact Trace.col (by omega) ih

-- u is the outside gap; l is the inside gap. The two interior lists can
-- be instantiated with any multiplicities. For a sorted word they are
-- the remaining gaps in inward and outward order, respectively.
theorem borrowWord (u l : Int) (inward outward : List Int) :
    value ((-u) :: (inward.map (fun d => -d) ++ l :: outward)) =
    value ((10-u) :: (inward.map (fun d => 9-d) ++ (l-1) :: outward)) := by
  have t := passLow inward (Trace.col (b:=1) (x:=l) (d:=l-1) (by omega) (passHigh outward))
  have f := Trace.col (b:=0) (x:=-u) (d:=10-u) (by omega) t
  simpa using evalTrace f

end KaprekarBorrow

namespace KaprekarWord
open KaprekarBorrow

structure Pair where
  lo : Nat
  hi : Nat
  inc : lo < hi
  bound : hi < 10

def gap (p : Pair) := p.hi - p.lo
theorem gap_good (p : Pair) : 1 ≤ gap p ∧ gap p < 10 := by
  have := p.inc; have := p.bound; unfold gap; omega

-- Each layout consists of strictly unequal outside pairs surrounding an equal center.
-- The list of pairs is ordered from the outside inward. This description also
-- permits unsorted layouts; sorted outside pairs are one instance.
def word (center count : Nat) : List Pair → List Nat
  | [] => List.replicate count center
  | p :: ps => [p.lo] ++ word center count ps ++ [p.hi]

def columns (center count : Nat) : List Pair → List (Nat × Nat)
  | [] => List.replicate count (center,center)
  | p :: ps => [(p.lo,p.hi)] ++ columns center count ps ++ [(p.hi,p.lo)]

def signed (p : Nat × Nat) : Int := (p.1 : Int) - p.2

theorem mapRep (f : α → β) (n : Nat) (x : α) : (List.replicate n x).map f = List.replicate n (f x) := by
  induction n with
  | zero => rfl
  | succ n ih => simp [List.replicate,ih]

theorem repAppend (n : Nat) (x : α) : List.replicate n x ++ [x] = x :: List.replicate n x := by
  induction n with
  | zero => rfl
  | succ n ih => simp [List.replicate,ih]

theorem reverseRep (n : Nat) (x : α) : (List.replicate n x).reverse = List.replicate n x := by
  induction n with
  | zero => rfl
  | succ n ih => simp [List.replicate,List.reverse_cons,ih,repAppend]

theorem projections (c m : Nat) (ps : List Pair) :
    (columns c m ps).map Prod.fst = word c m ps ∧
    (columns c m ps).map Prod.snd = (word c m ps).reverse := by
  induction ps with
  | nil =>
    simp [columns,word,mapRep,reverseRep]
  | cons p ps ih =>
    simp [columns,word,List.map_append,List.reverse_append,ih.1,ih.2]

def iword (ds : List Nat) := ds.map (fun (d : Nat) => (d : Int))
def val : List Nat → Nat
  | [] => 0
  | d :: ds => d + 10 * val ds

theorem eval_cast (ds : List Nat) : value (iword ds) = (val ds : Int) := by
  induction ds with
  | nil => rfl
  | cons d ds ih => simp [val, iword, value, iword] at *; omega

theorem signedEval (ps : List (Nat × Nat)) :
    value (ps.map signed) = value (iword (ps.map Prod.fst)) - value (iword (ps.map Prod.snd)) := by
  induction ps with
  | nil => rfl
  | cons p ps ih => simp only [List.map_cons,iword,value,signed] at *; omega

-- Units place starts with no incoming borrow; all remaining low places carry 1.
-- High places return to zero borrow as soon as the first positive gap is reached.
def output (incoming : Nat) (m : Nat) (p : Pair) : List Pair → List Nat
  | [] => [10-gap p-incoming] ++ List.replicate m 9 ++ [gap p-1]
  | q :: qs => [10-gap p-incoming] ++ output 1 m q qs ++ [gap p]

theorem concatTrace {a b c : Int} {xs ys ds es : List Int}
    (x : Trace a xs ds b) (y : Trace b ys es c) : Trace a (xs++ys) (ds++es) c := by
  induction x with
  | nil => exact y
  | col h t ih => exact Trace.col h (ih y)

theorem centerTrace (c m : Nat) : Trace 1 ((List.replicate m (c,c)).map signed)
    (iword (List.replicate m 9)) 1 := by
  induction m with
  | zero => exact Trace.nil 1
  | succ m ih => exact Trace.col (x:=signed (c,c)) (b:=1) (d:=(9 : Int)) (by simp [signed]) ih

theorem outputTrace (c m : Nat) (p : Pair) (rest : List Pair) (b : Nat) (hb : b ≤ 1) :
    Trace (b : Int) ((columns c m (p :: rest)).map signed) (iword (output b m p rest)) 0 := by
  induction rest generalizing p b with
  | nil =>
    have hp := p.inc
    have hg := gap_good p
    have hlo : signed (p.lo,p.hi) - b = ((10-gap p-b : Nat) : Int) - 10*1 := by
      simp [signed,gap] at *; omega
    have hhi : signed (p.hi,p.lo) - 1 = ((gap p-1 : Nat) : Int) - 10*0 := by
      simp [signed,gap] at *; omega
    simpa [columns, output,iword,List.map_append] using Trace.col hlo
      (concatTrace (centerTrace c m) (Trace.col hhi (Trace.nil 0)))
  | cons q qs ih =>
    have hp := p.inc
    have hg := gap_good p
    have hlo : signed (p.lo,p.hi) - b = ((10-gap p-b : Nat) : Int) - 10*1 := by
      simp [signed,gap] at *; omega
    have hhi : signed (p.hi,p.lo) - 0 = ((gap p : Nat) : Int) - 10*0 := by
      simp [signed,gap] at *; omega
    simpa only [List.nil_append,List.cons_append,columns, output,iword,List.singleton_append,List.map_append,List.map_cons,List.map_nil]
      using Trace.col hlo (concatTrace (ih q 1 (by decide)) (Trace.col hhi (Trace.nil 0)))

theorem decimal_subtraction (c m : Nat) (p : Pair) (rest : List Pair) :
    val (word c m (p::rest)) - val ((word c m (p::rest)).reverse) =
    val (output 0 m p rest) := by
  have h := evalTrace (outputTrace c m p rest 0 (by decide))
  rw [signedEval,(projections c m _).1,(projections c m _).2,eval_cast,eval_cast,eval_cast] at h
  simp at h
  omega

theorem output_canonical (m : Nat) (p : Pair) (rest : List Pair) :
    (∃ pre d, output 0 m p rest = pre ++ [d] ∧ 0 < d) ↔
    rest ≠ [] ∨ 1 < gap p := by
  cases rest with
  | nil =>
    constructor
    · rintro ⟨pre,d,he,hd⟩
      have he2 := congrArg (fun xs : List Nat => xs.reverse.head?) he
      simp [output,List.reverse_append] at he2
      simp at *
      omega
    · intro h
      exact ⟨[10-gap p-0]++List.replicate m 9, gap p-1, rfl, by simp at h; omega⟩
  | cons q qs =>
    have h := (gap_good p).1
    exact iff_of_true ⟨[10-gap p-0]++output 1 m q qs, gap p, rfl, h⟩ (Or.inl (by simp))

end KaprekarWord

namespace KaprekarWord

def mark (i d : Nat) : Int := if i = d then 1 else 0
def occ (i : Nat) : List Nat → Int
  | [] => 0
  | d :: ds => mark i d + occ i ds

theorem occ_append (i : Nat) (a b : List Nat) : occ i (a++b) = occ i a + occ i b := by
  induction a with
  | nil => simp [occ]
  | cons d ds ih => simp [occ,ih,Int.add_assoc]

theorem occ_replicate (i d n : Nat) :
    occ i (List.replicate n d) = (n : Int) * mark i d := by
  induction n with
  | zero => simp [occ,List.replicate]
  | succ n ih => simp [List.replicate,occ,ih, Int.add_mul, Int.add_comm]

def innerGap (p : Pair) : List Pair → Nat
  | [] => gap p
  | q::qs => innerGap q qs

def bulk (i : Nat) : List Pair → Int
  | [] => 0
  | p::ps => mark i (gap p) + mark i (9-gap p) + bulk i ps

theorem output_counts (p : Pair) (ps : List Pair) (m b i : Nat) :
    occ i (output b m p ps) =
      bulk i (p::ps) + (m : Int)*mark i 9 +
      (mark i (10-gap p-b) - mark i (9-gap p)) +
      (mark i (innerGap p ps-1) - mark i (innerGap p ps)) := by
  induction ps generalizing b p with
  | nil => simp [output,innerGap,bulk,occ,occ_append,occ_replicate]; omega
  | cons q qs ih =>
    have he : 10-gap q-1 = 9-gap q := by omega
    have h := ih q 1
    simp only [he,Int.sub_self,Int.add_zero] at h
    simp [output, occ, innerGap, occ_append, bulk] at *
    omega

theorem output_decimal (p : Pair) (ps : List Pair) (m b : Nat) (hb : b ≤ 1) :
    ∀ d ∈ output b m p ps, d < 10 := by
  have hg := gap_good p
  induction ps generalizing p b with
  | nil =>
    intro d hd
    simp [output,List.mem_append] at hd
    rcases hd with h | h | h
    · omega
    · omega
    · omega
  | cons q qs ih =>
    intro d hd
    simp [output,List.mem_append] at hd
    rcases hd with h | h | h
    · omega
    · exact ih q 1 (by decide) (gap_good q) d h
    · omega

theorem width_output (p : Pair) (ps : List Pair) (m b : Nat) :
    (output b m p ps).length = 2*(ps.length+1)+m := by
  induction ps generalizing p b with
  | nil => simp [output,List.length_replicate]; omega
  | cons q qs ih => simp [output,ih]; omega

end KaprekarWord

namespace KaprekarWord

theorem val_eq_ofDigits (ds : List Nat) : val ds = Nat.ofDigits 10 ds := by
  induction ds with
  | nil => rfl
  | cons d ds ih => rw [val, Nat.ofDigits_cons, ih]

theorem actual_digits (c m : Nat) (p : Pair) (rest : List Pair)
    (full : rest ≠ [] ∨ 1 < gap p) :
    Nat.digits 10 (Nat.ofDigits 10 (word c m (p::rest)) -
      Nat.ofDigits 10 (word c m (p::rest)).reverse) = output 0 m p rest := by
  rw [← val_eq_ofDigits, ← val_eq_ofDigits, decimal_subtraction, val_eq_ofDigits]
  apply Nat.digits_ofDigits 10 (by decide)
  · exact output_decimal p rest m 0 (by decide)
  · obtain ⟨pre,d,he,hd⟩ := (output_canonical m p rest).mpr full
    intro hn
    simpa [he] using (show d ≠ 0 by omega)

end KaprekarWord

namespace KaprekarWord

abbrev H := Fin 10 → Nat
def bagOf (h : H) : Multiset Nat := ∑ i : Fin 10, Multiset.replicate (h i) i.val

def listH (ds : List Nat) : H := fun i => ds.count i.val

def deskOutput (h : H) :=
  let ds := (bagOf h).sort (· ≤ ·)
  Nat.ofDigits 10 ds - Nat.ofDigits 10 ds.reverse

def deskStep (h : H) : H := listH (Nat.digits 10 (deskOutput h))

theorem bagOf_listH (ds : List Nat) (bounded : ∀ d ∈ ds, d < 10) :
    bagOf (listH ds) = (ds : Multiset Nat) := by
  apply Multiset.ext.mpr
  intro d
  simp only [bagOf, Multiset.count_sum', Multiset.count_replicate, Multiset.coe_count]
  by_cases hd : d < 10
  · let j : Fin 10 := ⟨d,hd⟩
    change (∑ i : Fin 10, if i.val = j.val then listH ds i else 0) = listH ds j
    simp only [Fin.val_inj, Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte]
  · have hm : d ∉ ds := fun h => hd (bounded d h)
    have he (i : Fin 10) : i.val ≠ d := fun e => hd (e ▸ i.isLt)
    simp [he, List.count_eq_zero_of_not_mem hm]

theorem layout_bounded (c m : Nat) (hc : c < 10) (ps : List Pair) :
    ∀ d ∈ word c m ps, d < 10 := by
  induction ps with
  | nil =>
    intro d h
    have hd : d = c := List.eq_of_mem_replicate h
    simpa [hd] using hc
  | cons p ps ih =>
    intro d h
    have hp := p.inc
    have hq := p.bound
    simp only [word, List.mem_append, List.mem_singleton] at h
    rcases h with ((h|h)|h)
    · omega
    · exact ih d h
    · omega

theorem deskDigits_of_layout (c m : Nat) (hc : c < 10) (p : Pair) (ps : List Pair)
    (sorted : (word c m (p::ps)).Pairwise (· ≤ ·)) (full : ps ≠ [] ∨ 1 < gap p) :
    Nat.digits 10 (deskOutput (listH (word c m (p::ps)))) = output 0 m p ps := by
  rw [deskOutput, bagOf_listH _ (layout_bounded c m hc _), Multiset.coe_sort,
      List.mergeSort_eq_self _ sorted]
  exact actual_digits c m p ps full

theorem occ_eq_count (i : Nat) (ds : List Nat) : occ i ds = (ds.count i : Int) := by
  induction ds with
  | nil => rfl
  | cons d ds ih =>
    by_cases h : i = d
    · subst d; simp [occ,mark,ih,Int.add_comm]
    · simp [occ,mark,ih,h,Ne.symm h]

theorem deskStep_layout (c m : Nat) (hc : c < 10) (p : Pair) (ps : List Pair)
    (sorted : (word c m (p::ps)).Pairwise (· ≤ ·)) (full : ps ≠ [] ∨ 1 < gap p) (i : Fin 10) :
    (deskStep (listH (word c m (p::ps))) i : Int) =
      bulk i (p::ps) + (m : Int) * mark i 9 +
      (mark i (10-gap p) - mark i (9-gap p)) +
      (mark i (innerGap p ps-1) - mark i (innerGap p ps)) := by
  rw [deskStep, deskDigits_of_layout c m hc p ps sorted full]
  unfold listH
  rw [← occ_eq_count, output_counts]
  simp

end KaprekarWord

namespace KaprekarWord

theorem allEqualRep (ds : List Nat) (d : Nat) (h : ∀ x ∈ ds, x = d) :
    ds = List.replicate ds.length d := by
  induction ds with
  | nil => rfl
  | cons a as ih =>
    have ha := h a (by simp)
    have ht := ih (by intro x hx; exact h x (by simp [hx]))
    simpa [List.replicate,ha] using congrArg (fun t => a::t) ht

/-- Peeling two ends terminates at a single equal-digit run. Output counts,
    digit bounds and numerical correctness therefore apply to all sorted
    decimal words having at least two distinct input digits. -/
theorem decompose (ds : List Nat) (hs : ds.Pairwise (· ≤ ·)) (hd : ∀ x ∈ ds, x < 10) :
    ∃ c m ps, c < 10 ∧ ds = word c m ps := by
  cases ds with
  | nil => exact ⟨0,0,[],by decide,rfl⟩
  | cons a tail =>
    rcases List.eq_nil_or_concat tail with ht | ⟨inner,b,ht⟩
    · subst tail; exact ⟨a,1,[],hd a (by simp),rfl⟩
    · rw [List.concat_eq_append] at ht
      subst tail
      have hp := List.pairwise_cons.mp hs
      have hi := List.pairwise_append.mp hp.2
      have hb : b < 10 := hd b (by simp)
      have hab : a ≤ b := hp.1 b (by simp)
      by_cases he : a = b
      · refine ⟨a, (a :: (inner++[b])).length, [], hd a (by simp), ?_⟩
        apply allEqualRep
        intro x hx
        simp at hx
        rcases hx with h | h | h
        · exact h
        · have hlo := hp.1 x (by simp [h])
          have hhi := hi.2.2 x h b (by simp)
          omega
        · omega
      · have hab' : a < b := by omega
        obtain ⟨c,m,ps,hc,hps⟩ := decompose inner hi.1 (by
          intro x hx
          exact hd x (by simp [hx]))
        exact ⟨c,m,⟨a,b,hab',hb⟩::ps, hc, by simp [word,hps]⟩
termination_by ds.length
decreasing_by subst_vars; simp <;> omega

end KaprekarWord

namespace KaprekarWord

def sortedDigits (h : H) : List Nat := (bagOf h).sort (· ≤ ·)

theorem histogram_bag_count (h : H) (i : Fin 10) :
    (bagOf h).count i.val = h i := by
  simp only [bagOf, Multiset.count_sum', Multiset.count_replicate, Fin.val_inj,
    Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte]

theorem histogram_bag_bounded (h : H) (d : Nat) (hd : d ∈ sortedDigits h) : d < 10 := by
  by_contra! hn
  have hv (i : Fin 10) : i.val ≠ d := by have := i.isLt; omega
  have hz : (bagOf h).count d = 0 := by simp [bagOf,Multiset.count_sum',hv,Multiset.count_replicate]
  have hm : d ∈ bagOf h := by simpa [sortedDigits] using hd
  have hp := Multiset.count_pos.mpr hm
  omega

theorem histogram_sort_recover (h : H) : listH (sortedDigits h) = h := by
  funext i
  change (sortedDigits h).count i.val = _
  rw [← Multiset.coe_count]
  simp only [sortedDigits,Multiset.sort_eq,histogram_bag_count]

/-- Complete interface: every histogram is the exact histogram of a sorted
    layout and the numerical desk function actually sorts to that layout. -/
theorem histogram_decompose (h : H) :
    ∃ c m ps, c < 10 ∧ sortedDigits h = word c m ps ∧
        (word c m ps).Pairwise (· ≤ ·) ∧ listH (word c m ps) = h := by
  have hs : (sortedDigits h).Pairwise (· ≤ ·) := Multiset.pairwise_sort _ _
  obtain ⟨c,m,ps,hc,he⟩ := decompose _ hs (histogram_bag_bounded h)
  exact ⟨c,m,ps,hc,he,he ▸ hs, he ▸ histogram_sort_recover h⟩

end KaprekarWord

namespace KaprekarWord

def numericOutput (c m : Nat) (p : Pair) (ps : List Pair) :=
  Nat.ofDigits 10 (word c m (p::ps)) - Nat.ofDigits 10 (word c m (p::ps)).reverse

theorem singleton_gap_one (c m : Nat) (p : Pair) (hg : gap p = 1) :
    Nat.digits 10 (numericOutput c m p []) = List.replicate (m+1) 9 := by
  unfold numericOutput
  rw [← val_eq_ofDigits, ← val_eq_ofDigits, decimal_subtraction, val_eq_ofDigits]
  have he : output 0 m p [] = List.replicate (m+1) 9 ++ [0] := by
    simp [output,hg,List.replicate_succ]
  rw [he, Nat.ofDigits_append_zero]
  apply Nat.digits_ofDigits 10 (by decide)
  · intro d hd
    have hh := List.eq_of_mem_replicate hd
    omega
  · intro hn
    simp

theorem width_word (c m : Nat) (ps : List Pair) :
    (word c m ps).length = 2*ps.length + m := by
  induction ps with
  | nil => simp [word]
  | cons p ps ih => simp [word, ih]; omega

theorem exact_width_iff (c m : Nat) (p : Pair) (ps : List Pair) :
    (Nat.digits 10 (numericOutput c m p ps)).length = (word c m (p::ps)).length ↔
      ps ≠ [] ∨ 1 < gap p := by
  by_cases h : ps ≠ [] ∨ 1 < gap p
  · rw [numericOutput, actual_digits c m p ps h, width_output, width_word]
    simp [h]
  · have hps : ps = [] := by by_contra q; exact h (Or.inl q)
    subst ps
    have hpos := (gap_good p).1
    have hg : gap p = 1 := by
      by_contra q; exact h (Or.inr (by omega))
    simp [singleton_gap_one c m p hg, width_word, hg]
    omega

end KaprekarWord

namespace KaprekarWord

def decimalLength (x : Nat) := if x = 0 then 1 else (Nat.digits 10 x).length

def deskLive (n : Nat) (h : H) :=
  deskStep (deskStep (deskStep h)) = h ∧ deskStep h ≠ h ∧
  decimalLength (deskOutput (deskStep (deskStep h))) = n ∧
  decimalLength (deskOutput h) = n ∧ decimalLength (deskOutput (deskStep h)) = n

theorem deskStep_zero : deskStep (0 : H) = 0 := by
  funext i
  simp [deskStep, deskOutput, bagOf, listH]

theorem live_output_ne_zero (n : Nat) (h : H) (hl : deskLive n h) :
    deskOutput h ≠ 0 := by
  intro he
  have h0 : deskStep h = 0 := by
    funext i; simp [deskStep, he, listH]
  obtain ⟨hc,hn,_⟩ := hl
  rw [h0,deskStep_zero,deskStep_zero] at hc
  exact hn (h0.trans hc)

theorem live_next {n : Nat} {h : H} (hl : deskLive n h) : deskLive n (deskStep h) := by
  obtain ⟨h3,hn,w2,w0,w1⟩ := hl
  refine ⟨congrArg deskStep h3,?_,by simpa [h3] using w0,w1,w2⟩
  intro hf
  have h4 := congrArg deskStep hf
  rw [h3,hf] at h4
  exact hn h4.symm

theorem word_h_length (ds : List Nat) (hd : ∀ d ∈ ds, d < 10) :
    (sortedDigits (listH ds)).length = ds.length := by
  rw [sortedDigits, bagOf_listH _ hd, Multiset.length_sort, Multiset.coe_card]

theorem live_layout (n : Nat) (h : H) (hl : deskLive n h) :
    ∃ c m p ps, c < 10 ∧ sortedDigits h = word c m (p::ps) ∧
    (word c m (p::ps)).Pairwise (· ≤ ·) ∧ listH (word c m (p::ps)) = h ∧
    (ps ≠ [] ∨ 1 < gap p) ∧ Nat.digits 10 (deskOutput h) = output 0 m p ps ∧
    (word c m (p::ps)).length = n := by
  obtain ⟨c,m,r,hc,he,hs,hin⟩ := histogram_decompose h
  have hn0 := live_output_ne_zero n h hl
  have hn2 := live_output_ne_zero n _ (live_next (live_next hl))
  obtain ⟨h3,_,w2,w0,_⟩ := hl
  rw [decimalLength, if_neg hn0] at w0
  rw [decimalLength, if_neg hn2] at w2
  have pre := word_h_length (Nat.digits 10 (deskOutput (deskStep (deskStep h))))
    (fun d hd => Nat.digits_lt_base (by decide) hd)
  change (sortedDigits (deskStep (deskStep (deskStep h)))).length = _ at pre
  rw [h3,he,w2] at pre
  cases r with
  | nil =>
    have hz : deskOutput h = 0 := by
      change Nat.ofDigits 10 (sortedDigits h) - Nat.ofDigits 10 (sortedDigits h).reverse = 0
      simp [he,word]
    exact False.elim (hn0 hz)
  | cons p ps =>
    have oe : deskOutput h = numericOutput c m p ps := by
      change Nat.ofDigits 10 (sortedDigits h) - Nat.ofDigits 10 (sortedDigits h).reverse = _
      rw [he]; rfl
    have full := (exact_width_iff c m p ps).mp (by rw [← oe,w0,pre])
    exact ⟨c,m,p,ps,hc,he,hs,hin,full,by rw [← hin]; exact deskDigits_of_layout c m hc p ps hs full,pre⟩

end KaprekarWord

namespace KaprekarWord
def adj (u l i : Nat) : Int :=
  (mark i (10-u)-mark i (9-u)) + (mark i (l-1)-mark i l)

theorem boundary_repair :
    ∀ u l : Fin 10, 0 < u.val → 0 < l.val →
      adj u l 1 = adj u l 8 → adj u l 0 = adj u l 9 := by decide

theorem bulk_symmetric (i : Nat) (hi : i≤9) (ps : List Pair) :
    bulk i ps = bulk (9-i) ps := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    have hg := gap_good p
    have h1 : i=gap p ↔ 9-i=9-gap p := by omega
    have h2 : i=9-gap p ↔ 9-i=gap p := by omega
    simp only [bulk,mark,h1,h2,ih]; omega

theorem inner_good (p : Pair) (ps : List Pair) :
    0 < innerGap p ps ∧ innerGap p ps < 10 := by
  induction ps generalizing p with
  | nil => exact gap_good p
  | cons a as ih => exact ih a

/-- Interior symmetry at digits 1,8 alone forces the endpoint surplus to equal
    the number of central positions in the preceding subtraction. -/
theorem endpoint_surplus (n : Nat) (h : H) (live : deskLive n h)
    (matched : h 1=h 8) : ∃ m : Nat, (h 9 : Int) - h 0 = m := by
  let pre := deskStep (deskStep h)
  have prelive : deskLive n pre := live_next (live_next live)
  obtain ⟨c,m,p,ps,hc,_,sorted,hist,full,_,_⟩ := live_layout n pre prelive
  have pre_eq : deskStep pre=h := live.1
  let u := gap p
  let l := innerGap p ps
  have eq (i : Fin 10) : (h i : Int) = bulk i (p::ps) + (m:Int)*mark i 9 + adj u l i := by
    rw [← pre_eq,← hist,deskStep_layout c m hc p ps sorted full]
    simp [adj,u,l]; omega
  have e0 := eq 0
  have e1 := eq 1
  have e8 := eq 8
  have e9 := eq 9
  have b0 := bulk_symmetric 0 (by decide) (p::ps)
  have b1 := bulk_symmetric 1 (by decide) (p::ps)
  change bulk 0 (p::ps) = bulk 9 (p::ps) at b0
  change bulk 1 (p::ps) = bulk 8 (p::ps) at b1
  simp only [Fin.isValue,Fin.val_zero,Fin.val_one,Fin.reduceFinMk] at *
  norm_num [mark] at e0 e1 e8 e9
  have hu := gap_good p
  have hl := inner_good p ps
  have same := boundary_repair (⟨u,hu.2⟩) (⟨l,hl.2⟩) hu.1 hl.1
  simp only at same
  have ha : adj u l 1 = adj u l 8 := by omega
  have := same ha
  exact ⟨m,by omega⟩

end KaprekarWord

namespace FamilyColumns

structure Col where
  x : Nat
  y : Nat
  z : Nat
  n : Nat
  b : Nat
  c : Nat

def flat (f : Col → Nat) : List Col → List Nat
  | [] => []
  | r :: rs => List.replicate r.n (f r) ++ flat f rs

def val : List Nat → Nat
  | [] => 0
  | x :: t => x + 10 * val t

def good (b : Nat) : List Col → Prop
  | [] => b = 0
  | r :: rs => r.b = b ∧ r.x+10*r.c = r.y+r.z+r.b ∧
      (r.n = 1 ∨ r.c = r.b) ∧ good r.c rs

theorem repVal (x y z b n : Nat) (law : x+10*b=y+z+b)
    (s t u : List Nat) (tail : val s = val t + val u + b) :
    val (List.replicate n x ++ s) = val (List.replicate n y ++ t) +
      val (List.replicate n z ++ u) + b := by
  induction n with
  | zero => exact tail
  | succ n ih => simp only [List.replicate_succ,List.cons_append,val]; omega

theorem subtraction (rs : List Col) (b : Nat) (h : good b rs) :
    val (flat Col.x rs) = val (flat Col.y rs) + val (flat Col.z rs) + b := by
  induction rs generalizing b with
  | nil => simpa [flat,val,good] using h.symm
  | cons r rs ih =>
    obtain ⟨rfl,law,size,tail⟩ := h
    have ht := ih _ tail
    rcases size with one|same
    · simp only [flat,one,List.replicate_one,List.singleton_append,val]; omega
    · simp only [flat]
      rw [same] at ht law
      exact repVal _ _ _ _ _ law _ _ _ ht

def ordered (lo : Nat) : List Col → Prop
  | [] => True
  | r :: rs => lo ≤ r.x ∧ ordered r.x rs

theorem monoFlat (rs : List Col) (lo : Nat) (h : ordered lo rs) :
    (flat Col.x rs).Pairwise (· ≤ ·) ∧ ∀ d ∈ flat Col.x rs, lo ≤ d := by
  induction rs generalizing lo with
  | nil => simp [flat]
  | cons r rs ih =>
    obtain ⟨hr,hs⟩ := h
    obtain ⟨sorted,lb⟩ := ih _ hs
    simp only [flat,List.pairwise_append,List.mem_append]
    constructor
    · refine ⟨?_, sorted, ?_⟩
      · exact List.pairwise_replicate.mpr (.inr (Nat.le_refl _))
      · intro x hx y hy
        have q := (List.mem_replicate.mp hx).2
        simpa only [q] using lb y hy
    · intro x hx
      rcases hx with hx|hx
      · have q := (List.mem_replicate.mp hx).2
        omega
      · exact Nat.le_trans hr (lb _ hx)
def certified (rs : List Col) :=
  good 0 rs ∧ ordered 0 rs ∧ flat Col.y rs = (flat Col.x rs).reverse

theorem number (rs : List Col) (h : certified rs) :
    val (flat Col.x rs) - val (flat Col.x rs).reverse = val (flat Col.z rs) := by
  have hv := subtraction rs 0 h.1
  rw [← h.2.2]
  omega

end FamilyColumns

namespace FamilyColumns
open KaprekarWord (listH bagOf deskStep deskOutput bagOf_listH)

def allDigits (f : Col → Nat) : List Col → Prop
  | [] => True
  | r :: t => f r < 10 ∧ allDigits f t

theorem boundFlat (rs : List Col) (f : Col → Nat) (h : allDigits f rs) :
    ∀ d ∈ flat f rs, d < 10 := by
  induction rs with
  | nil => simp [flat]
  | cons r t ih =>
    intro d hm
    rcases List.mem_append.mp hm with h1|h2
    · rw [List.eq_of_mem_replicate h1]; exact h.1
    · exact ih h.2 d h2

theorem evalNat (ds : List Nat) : val ds = Nat.ofDigits 10 ds := by
  induction ds with
  | nil => rfl
  | cons x l ih => rw [val,Nat.ofDigits_cons,ih]

def decimalWidth (m : Nat) := if m=0 then 1 else (Nat.digits 10 m).length

def Live (n : Nat) (h : Fin 10 → Nat) := deskStep (deskStep (deskStep h)) = h ∧
  deskStep h ≠ h ∧ decimalWidth (deskOutput (deskStep (deskStep h))) = n ∧
  decimalWidth (deskOutput h) = n ∧ decimalWidth (deskOutput (deskStep h)) = n

end FamilyColumns

namespace KaprekarRegular
open FamilyColumns
open KaprekarWord (listH bagOf deskStep deskOutput bagOf_listH)

def regular (Q m T U V W : Nat) : Fin 10 → Nat :=
  ![Q+1,m+T+1,m+U+1,m+V,m+W+1,m+W+1,m+V,m+U+1,m+T+1,Q+1+m]

def cols (Q m T U V W : Nat) : List Col :=
  [⟨0,9,1,1,0,1⟩,
   ⟨0,9,0,Q,1,1⟩,
   ⟨1,9,1,m,1,1⟩,
   ⟨1,8,2,T+1,1,1⟩,
   ⟨2,8,3,m,1,1⟩,
   ⟨2,7,4,U+1,1,1⟩,
   ⟨3,7,5,m,1,1⟩,
   ⟨3,6,6,V,1,1⟩,
   ⟨4,6,7,m,1,1⟩,
   ⟨4,5,8,W,1,1⟩,
   ⟨4,5,8,1,1,1⟩,
   ⟨5,5,9,m,1,1⟩,
   ⟨5,4,0,1,1,0⟩,
   ⟨5,4,1,W,0,0⟩,
   ⟨6,4,2,m,0,0⟩,
   ⟨6,3,3,V,0,0⟩,
   ⟨7,3,4,m,0,0⟩,
   ⟨7,2,5,U+1,0,0⟩,
   ⟨8,2,6,m,0,0⟩,
   ⟨8,1,7,T+1,0,0⟩,
   ⟨9,1,8,m,0,0⟩,
   ⟨9,0,9,Q,0,0⟩,
   ⟨9,0,9,1,0,0⟩]

set_option maxRecDepth 8192 in
theorem good_cols (Q m T U V W : Nat) :
    certified (cols Q m T U V W) ∧ allDigits Col.x (cols Q m T U V W) ∧
    allDigits Col.z (cols Q m T U V W) ∧ (flat Col.z (cols Q m T U V W)).getLast? = some 9 := by
  refine ⟨?_,?_,?_,?_⟩
  · simp [cols,certified,ordered,good,flat,List.reverse_append,List.append_assoc,-List.replicate_append_replicate]
  · simp [cols,allDigits]
  · simp [cols,allDigits]
  · simp only [cols,flat,List.getLast?_append]; simp

set_option maxRecDepth 8192 in
set_option maxHeartbeats 6000000 in
theorem hist_cols (Q m T U V W : Nat) :
    listH (flat Col.x (cols Q m T U V W)) = regular Q m T U V W ∧
    listH (flat Col.z (cols Q m T U V W)) = regular Q m W T V U := by
  constructor <;> funext i <;> fin_cases i <;>
    simp [listH,flat,cols,regular,List.count_append,List.count_replicate] <;> omega

theorem actual_regular_digits (Q m T U V W : Nat) :
    Nat.digits 10 (deskOutput (regular Q m T U V W)) = flat Col.z (cols Q m T U V W) := by
  obtain ⟨cer,bx,bz,last⟩ := good_cols Q m T U V W
  have hx := (hist_cols Q m T U V W).1
  rw [← hx, deskOutput, bagOf_listH _ (boundFlat _ _ bx), Multiset.coe_sort,
    List.mergeSort_eq_self _ (monoFlat _ 0 cer.2.1).1, ← evalNat, ← evalNat,
    number _ cer, evalNat]
  apply Nat.digits_ofDigits _ (by decide) _ (boundFlat _ _ bz)
  intro hn
  have last' := List.getLast?_eq_some_getLast hn
  rw [last] at last'
  simp only [Option.some.injEq] at last'
  omega

theorem step_regular (Q m T U V W : Nat) :
    deskStep (regular Q m T U V W) = regular Q m W T V U := by
  rw [deskStep,actual_regular_digits]
  exact (hist_cols Q m T U V W).2

def width (Q m T U V W : Nat) := 8+9*m+2*(Q+T+U+V+W)

set_option maxRecDepth 8192 in
theorem width_regular (Q m T U V W : Nat) :
    decimalWidth (deskOutput (regular Q m T U V W)) = width Q m T U V W := by
  have ed := actual_regular_digits Q m T U V W
  have sz : (flat Col.z (cols Q m T U V W)).length = width Q m T U V W := by
    simp [flat,cols,width]; omega
  have hn : deskOutput (regular Q m T U V W) ≠ 0 := by
    intro hz; rw [hz,Nat.digits_zero] at ed
    rw [← ed] at sz; simp [width] at sz; omega
  simp [decimalWidth,hn,ed,sz]

theorem regular_live_iff (Q m T U V W : Nat) :
    Live (width Q m T U V W) (regular Q m T U V W) ↔ ¬(T=U ∧ U=W) := by
  constructor
  · rintro ⟨_,h,_,_,_⟩ ⟨rfl,rfl⟩; exact h (step_regular ..)
  · intro off
    refine ⟨by rw [step_regular,step_regular,step_regular],?_,?_,width_regular ..,?_⟩
    · rw [step_regular]
      intro he
      have h1 := congrFun he 1
      have h2 := congrFun he 2
      simp [regular] at h1 h2
      exact off ⟨by omega,by omega⟩
    · rw [step_regular,step_regular,width_regular]; unfold width; omega
    · rw [step_regular,width_regular]; unfold width; omega

end KaprekarRegular

noncomputable section
open scoped Classical

namespace KaprekarWeights

abbrev Allowed (d : Nat) := d=2 ∨ d=6 ∨ d=9

def Coords : List Nat → Type
  | [] => Unit
  | _::ds => Nat × Coords ds

def wt : (ds : List Nat) → Coords ds → Nat
  | [], _ => 0
  | d::ds, x => d*x.1 + wt ds x.2

def ways (ds : List Nat) := ds.foldr
  (fun d (next : Nat → Nat) m => ∑ i ∈ Finset.range (m+1), if d ∣ i then next (m-i) else 0)
  (fun m => if m=0 then 1 else 0)

theorem sigma_ext {I A : Type} {p : I → A → Prop} {i j : I}
    {x : {a // p i a}} {y : {a // p j a}} (hi : i=j) (hv : x.val=y.val) :
    (⟨i,x⟩ : Σ k, {a // p k a})=⟨j,y⟩ := by
  subst j; exact congrArg (Sigma.mk i) (Subtype.ext hv)

-- Extend the fixed-weight equivalence in billylubanski's H2 counting reduction
-- (PR 139211) uniformly to the regular family's three distinct weights.
theorem fiber {A : Type} (w : A → Nat) (d : Nat) (good : Allowed d)
    (fin : ∀ k, Finite {x : A // w x = k}) (m : Nat) :
    Finite {z : Nat × A // d*z.1+w z.2=m} ∧
    Nat.card {z : Nat × A // d*z.1+w z.2=m} =
    ∑ i ∈ Finset.range (m+1), if d ∣ i then Nat.card {x : A // w x=m-i} else 0 := by
  classical
  let F (i : Fin (m+1)) := {x : A // d ∣ (i:Nat) ∧ w x=m-i}
  let e : {z : Nat × A // d*z.1+w z.2=m} ≃ Σ i : Fin (m+1), F i := {
    toFun := fun ⟨⟨a,x⟩,hx⟩ => ⟨⟨d*a,by dsimp at hx; omega⟩,⟨x,by
      change d ∣ d*a ∧ w x=m-d*a
      change d*a+w x=m at hx
      exact ⟨by simp,by omega⟩⟩⟩
    invFun := fun ⟨i,x⟩ => ⟨(i.val/d,x.val),by
      obtain ⟨hd,hx⟩ := x.property
      change d*(i.val/d)+w x.val=m
      have hi := i.isLt
      rcases good with rfl|rfl|rfl <;> omega⟩
    left_inv := by rintro ⟨⟨a,x⟩,hx⟩; rcases good with rfl|rfl|rfl <;> simp
    right_inv := by
      rintro ⟨⟨i,hi⟩,⟨x,hd,hx⟩⟩
      refine sigma_ext (p := fun (j : Fin (m+1)) y => d ∣ j.val ∧ w y=m-j.val) ?_ ?_
      · apply Fin.ext
        change d*(i/d)=i
        change d ∣ i at hd
        rcases good with rfl|rfl|rfl <;> omega
      · rfl }
  letI (i : Fin (m+1)) : Finite (F i) := by
    have := fin (m-i)
    exact Finite.of_injective (fun (x : F i) => (⟨x.1,x.2.2⟩ : {y : A // w y=m-i}))
      (fun _ _ h => Subtype.ext (congrArg (fun z : {y : A // w y=m-i} => z.val) h))
  refine ⟨Finite.of_equiv _ e.symm,?_⟩
  rw [Nat.card_congr e,Nat.card_sigma,← Fin.sum_univ_eq_sum_range]
  apply Finset.sum_congr rfl
  intro i _
  by_cases hd : d ∣ (i:Nat)
  · simp only [hd,if_true]
    exact Nat.card_congr (Equiv.subtypeEquivRight (fun _ => by simp [hd]))
  · simp only [hd,if_false]
    let : IsEmpty (F i) := ⟨fun x => hd x.2.1⟩
    exact Nat.card_of_isEmpty

theorem all_counts (ds : List Nat) (ok : ∀ d ∈ ds, Allowed d) (m : Nat) :
    Finite {x : Coords ds // wt ds x=m} ∧
      Nat.card {x : Coords ds // wt ds x=m} = ways ds m := by
  induction ds generalizing m with
  | nil =>
    change Finite {x : Unit // 0=m} ∧ Nat.card {x : Unit // 0=m} = (if m=0 then 1 else 0)
    refine ⟨inferInstance,?_⟩
    by_cases h : m=0
    · subst m; simp
    · letI : IsEmpty {x : Unit // 0=m} := ⟨fun x => h x.property.symm⟩
      simp [h]
  | cons d ds ih =>
    have ih' := ih (fun k hk => ok k (List.mem_cons_of_mem _ hk))
    have h := fiber (wt ds) d (ok d (by simp)) (fun k => (ih' k).1) m
    refine ⟨h.1, h.2.trans ?_⟩
    unfold ways
    simp only [List.foldr_cons]
    apply Finset.sum_congr rfl
    intro i _
    split
    · exact (ih' (m-i)).2
    · rfl

def shifted (ds : List Nat) (n : Nat) := if 8 ≤ n then ways ds (n-8) else 0

theorem shifted_counts (ds : List Nat) (ok : ∀ d ∈ ds, Allowed d) (n : Nat) :
    Finite {x : Coords ds // 8+wt ds x=n} ∧
    Nat.card {x : Coords ds // 8+wt ds x=n} = shifted ds n := by
  by_cases hn : 8≤n
  · let e := Equiv.subtypeEquivRight (fun (x : Coords ds) => show 8+wt ds x=n ↔ wt ds x=n-8 by omega)
    have f := all_counts ds ok (n-8)
    haveI := f.1
    exact ⟨Finite.of_equiv _ e.symm,(Nat.card_congr e).trans (by simpa [shifted,hn] using f.2)⟩
  · letI : IsEmpty {x : Coords ds // 8+wt ds x=n} := ⟨fun x => by have := x.property; omega⟩
    exact ⟨inferInstance,by simp [shifted,hn]⟩

end KaprekarWeights
end

noncomputable section
open scoped Classical

namespace KaprekarRegular
open KaprekarWeights FamilyColumns

def balanced (h : Fin 10 → Nat) : Prop := h 1=h 8 ∧ h 2=h 7 ∧ h 3=h 6 ∧ h 4=h 5

def domain (h : Fin 10 → Nat) : Prop :=
  let ind (i j : ℕ) : ℤ := if j=i then 1 else 0
  let cor (H L i : ℕ) := ind i (10-H) - ind i (9-H) + ind i (L-1) - ind i L
  let sig (H L : ℕ) (i : Fin 4) := cor H L (9-(i.val+1)) - cor H L (i.val+1)
  (fun i : Fin 4 => (h ⟨9-(i.val+1),by omega⟩ : ℤ) - h ⟨i.val+1,by omega⟩) ∈
    (Finset.Icc 1 9).biUnion (fun H => (Finset.Icc 1 H).image (sig H)) ∧ (-2 : ℤ) ≤ (h 9 : ℤ) - h 0

abbrev P := Coords [9,2,2,2,2,2]
abbrev D := Coords [9,2,2,6]
def draw : P → (Fin 10 → Nat)
  | (m,Q,T,U,V,W,()) => regular Q m T U V W
def diag : P → Prop
  | (_,_,T,U,_,W,()) => T=U ∧ U=W
def embed : D → P
  | (m,Q,V,T,()) => (m,Q,T,T,V,T,())
abbrev coeff (x : P) := 8 + wt [9,2,2,2,2,2] x
abbrev diagCoeff (x : D) := 8 + wt [9,2,2,6] x

theorem draw_injective : Function.Injective draw := by
  rintro ⟨m,Q,T,U,V,W,⟨⟩⟩ ⟨m',Q',T',U',V',W',⟨⟩⟩ h
  have h0 := congrFun h 0
  have h1 := congrFun h 1
  have h2 := congrFun h 2
  have h3 := congrFun h 3
  have h4 := congrFun h 4
  have h9 := congrFun h 9
  simp [draw,regular] at h0 h1 h2 h3 h4 h9
  have em : m = m' := by omega
  have eq : Q = Q' := by omega
  have et : T = T' := by omega
  have eu : U = U' := by omega
  have ev : V = V' := by omega
  have ew : W = W' := by omega
  subst_vars; rfl

theorem sound (x : P) :
    domain (draw x) ∧ balanced (draw x) ∧ (Live (coeff x) (draw x) ↔ ¬ diag x) := by
  rcases x with ⟨m,Q,T,U,V,W,⟨⟩⟩
  have hw : coeff (m,Q,T,U,V,W,()) = width Q m T U V W := by simp [coeff,wt,width]; omega
  refine ⟨?_,by simp [draw,regular,balanced],?_⟩
  · constructor
    · apply Finset.mem_biUnion.mpr
      refine ⟨9,by decide,Finset.mem_image.mpr ⟨1,by decide,?_⟩⟩
      funext i; fin_cases i <;> simp [draw,regular]
    · simp [draw,regular]
  · simpa [hw,draw,diag] using regular_live_iff Q m T U V W

abbrev Eligible (n : Nat) (h : Fin 10 → Nat) := domain h ∧ Live n h ∧ balanced h

/-- Coverage only. The width equation and non-diagonal condition are consequences of liveness. -/
def Coverage := ∀ n h, Eligible n h → ∃ x : P, draw x=h

theorem live_width_unique {n : Nat} {x : P} (hx : Live n (draw x)) : coeff x=n := by
  rcases x with ⟨m,Q,T,U,V,W,⟨⟩⟩
  have he := hx.2.2.2.1
  change decimalWidth (KaprekarWord.deskOutput (regular Q m T U V W))=n at he
  rw [width_regular] at he; simp [coeff,wt,width] at *; omega

theorem embed_diag (x : D) : diag (embed x) ∧ coeff (embed x) = diagCoeff x := by
  rcases x with ⟨m,Q,V,T,⟨⟩⟩; simp [embed,diag,coeff,diagCoeff,wt]; omega

def diagonal_equiv (n : Nat) :
    {z : D // diagCoeff z=n} ≃ {z : {x : P // coeff x=n} // diag z.val} := by
  let f (z : {z : D // diagCoeff z=n}) : {z : {x : P // coeff x=n} // diag z.val} :=
    ⟨⟨embed z.val,(embed_diag _).2.trans z.property⟩,(embed_diag _).1⟩
  apply Equiv.ofBijective f
  constructor
  · rintro ⟨⟨m,Q,V,T,⟨⟩⟩,h⟩ ⟨⟨m',Q',V',T',⟨⟩⟩,h'⟩ hh
    have he := congrArg (fun z : {z : {x : P // coeff x=n} // diag z.val} => z.val.val) hh
    simp [f,embed] at he
    apply Subtype.ext; cases he; rfl
  · rintro ⟨⟨⟨m,Q,T,U,V,W,⟨⟩⟩,hw⟩,hd⟩
    change T=U ∧ U=W at hd
    obtain ⟨rfl,rfl⟩ := hd
    refine ⟨⟨(m,Q,V,T,()),(embed_diag (m,Q,V,T,())).2.symm.trans hw⟩,?_⟩
    rfl

def live_equiv (cover : Coverage) (n : Nat) :
    {z : {x : P // coeff x=n} // ¬ diag z.val} ≃ {h // Eligible n h} := by
  let f (z : {z : {x : P // coeff x=n} // ¬ diag z.val}) : {h // Eligible n h} :=
    ⟨draw z.val.val, (sound _).1, Eq.mp (congrArg (fun k => Live k (draw z.val.val)) z.val.property) ((sound _).2.2.mpr z.property),(sound _).2.1⟩
  apply Equiv.ofBijective f
  constructor
  · intro a b h
    exact Subtype.ext (Subtype.ext (draw_injective (congrArg Subtype.val h)))
  · rintro ⟨h,hh⟩
    obtain ⟨x,rfl⟩ := cover n h hh
    have hw := live_width_unique hh.2.1
    exact ⟨⟨⟨x,hw⟩,(sound x).2.2.mp (hw ▸ hh.2.1)⟩,rfl⟩

theorem reduction (cover : Coverage) (n : Nat) :
    Nat.card {h // Eligible n h} + shifted [9,2,2,6] n = shifted [9,2,2,2,2,2] n := by
  classical
  have cd := shifted_counts [9,2,2,6] (by simp [Allowed]) n
  have cf := shifted_counts [9,2,2,2,2,2] (by simp [Allowed]) n
  haveI := cf.1
  rw [← cd.2,← cf.2,← Nat.card_congr (live_equiv cover n),Nat.card_congr (diagonal_equiv n)]
  rw [Nat.add_comm,← Nat.card_sum]
  exact Nat.card_congr (Equiv.sumCompl (fun z : {x : P // coeff x=n} => diag z.val))

end KaprekarRegular
end

namespace KaprekarRegular

/-- Endpoint and interior conditions for regular balanced histograms, both
    expressed on raw desk coordinates with no existential parameters. -/
def endpoints (h : Fin 10 → Nat) : Prop := 0 < h 0 ∧ h 0 ≤ h 9
def interior (h : Fin 10 → Nat) : Prop :=
  let m := h 9 - h 0
  m < h 1 ∧ m < h 2 ∧ m ≤ h 3 ∧ m < h 4

theorem range_iff (h : Fin 10 → Nat) :
    (∃ x : P, draw x = h) ↔ balanced h ∧ endpoints h ∧ interior h := by
  constructor
  · rintro ⟨⟨m,Q,T,U,V,W,⟨⟩⟩,rfl⟩
    simp [draw,regular,balanced,endpoints,interior] <;> omega
  · rintro ⟨⟨h1,h2,h3,h4⟩,⟨h0,h9⟩,hmid⟩
    let m := h 9 - h 0
    change m < h 1 ∧ m < h 2 ∧ m ≤ h 3 ∧ m < h 4 at hmid
    obtain ⟨i1,i2,i3,i4⟩ := hmid
    refine ⟨(m,h 0 - 1,h 1-m-1,h 2-m-1,h 3-m,h 4-m-1,()),?_⟩
    funext i
    fin_cases i <;> simp [draw,regular] <;> dsimp [m] at * <;> omega

theorem h1_two_tests
    (ep : ∀ n h, Eligible n h → endpoints h)
    (mid : ∀ n h, Eligible n h → interior h) (n : Nat) :
    Nat.card {h // Eligible n h} + KaprekarWeights.shifted [9,2,2,6] n =
      KaprekarWeights.shifted [9,2,2,2,2,2] n := by
  exact reduction (fun k h hh => (range_iff h).mpr ⟨hh.2.2,ep k h hh,mid k h hh⟩) n

/-- The endpoint surplus is already forced by the previous step. Only
    positivity of the zero count and four lower bounds on interior counts remain. -/
theorem h1_from_five_inequalities
    (pos : ∀ n h, Eligible n h → 0 < h 0)
    (mid : ∀ n h, Eligible n h → interior h) (n : Nat) :
    Nat.card {h // Eligible n h} + KaprekarWeights.shifted [9,2,2,6] n =
      KaprekarWeights.shifted [9,2,2,2,2,2] n := by
  apply h1_two_tests _ mid
  intro k h hh
  obtain ⟨m,hm⟩ := KaprekarWord.endpoint_surplus k h hh.2.1 hh.2.2.1
  exact ⟨pos k h hh,by omega⟩

end KaprekarRegular

namespace KaprekarRegular
open FamilyColumns (decimalWidth)
open scoped Classical

-- Verbatim upstream H1 body with the same reducible decimal-width definition.
def RegisteredH1 : Prop := ∀ n : ℕ,
  let W (ds : List ℕ) := if 8 ≤ n then
    ds.foldr (fun d (next : ℕ → ℕ) m => ∑ i ∈ Finset.range (m+1),
      if d ∣ i then next (m-i) else 0) (fun m => if m=0 then 1 else 0) (n-8) else 0
  let output (h : Fin 10 → ℕ) :=
    let ds := (∑ i : Fin 10, Multiset.replicate (h i) i.val).sort (· ≤ ·)
    Nat.ofDigits 10 ds - Nat.ofDigits 10 ds.reverse
  let step (h : Fin 10 → ℕ) (i : Fin 10) := (Nat.digits 10 (output h)).count i.val
  let live (h : Fin 10 → ℕ) := step (step (step h))=h ∧ step h≠h ∧
    decimalWidth (output (step (step h)))=n ∧ decimalWidth (output h)=n ∧ decimalWidth (output (step h))=n
  let ind (i j : ℕ) : ℤ := if j=i then 1 else 0
  let cor (H L i : ℕ) := ind i (10-H) - ind i (9-H) + ind i (L-1) - ind i L
  let sig (H L : ℕ) (i : Fin 4) := cor H L (9-(i.val+1)) - cor H L (i.val+1)
  let domain (h : Fin 10 → ℕ) :=
    (fun i : Fin 4 => (h ⟨9-(i.val+1),by omega⟩ : ℤ) - h ⟨i.val+1,by omega⟩) ∈
      (Finset.Icc 1 9).biUnion (fun H => (Finset.Icc 1 H).image (sig H)) ∧ (-2 : ℤ) ≤ (h 9 : ℤ) - h 0
  let balanced (h : Fin 10 → ℕ) := h 1 = h 8 ∧ h 2 = h 7 ∧ h 3 = h 6 ∧ h 4 = h 5
  Nat.card {h // domain h ∧ live h ∧ balanced h} + W [9,2,2,6] = W [9,2,2,2,2,2]

theorem registered_from_coverage (hc : Coverage) : RegisteredH1 := reduction hc

theorem registered_from_five_inequalities
    (pos : ∀ n h, Eligible n h → 0 < h 0)
    (mid : ∀ n h, Eligible n h → interior h) : RegisteredH1 :=
  h1_from_five_inequalities pos mid

end KaprekarRegular

#print axioms KaprekarRegular.registered_from_coverage
#print axioms KaprekarRegular.registered_from_five_inequalities
end A164735Balanced
