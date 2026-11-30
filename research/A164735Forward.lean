/- Exceptional-family realization for A164735. Uses the parametrization of billylubanski and the histogram construction of Mapika. Verified with Lean 4.33.1. -/
import Mathlib.Data.Nat.Digits.Defs
import Mathlib.Data.Multiset.Sort
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Fin.VecNotation
import Mathlib.Tactic.FinCases

namespace A164735Forward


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
-- Generated descriptions of the three sorted column traces.

def A (a b c : Nat) : List Col :=
  [⟨0, 8, 2, 1, 0, 1⟩,
   ⟨1, 8, 2, a, 1, 1⟩,
   ⟨3, 6, 6, b+1, 1, 1⟩,
   ⟨4, 6, 7, 1, 1, 1⟩,
   ⟨4, 5, 8, c, 1, 1⟩,
   ⟨4, 5, 8, 1, 1, 1⟩,
   ⟨5, 4, 0, 1, 1, 0⟩,
   ⟨5, 4, 1, c, 0, 0⟩,
   ⟨6, 4, 2, 1, 0, 0⟩,
   ⟨6, 3, 3, b+1, 0, 0⟩,
   ⟨8, 1, 7, a, 0, 0⟩,
   ⟨8, 0, 8, 1, 0, 0⟩]

def B (a b c : Nat) : List Col :=
  [⟨0, 8, 2, 1, 0, 1⟩,
   ⟨1, 8, 2, c, 1, 1⟩,
   ⟨2, 8, 3, 1, 1, 1⟩,
   ⟨2, 7, 4, a+1, 1, 1⟩,
   ⟨3, 6, 6, b, 1, 1⟩,
   ⟨3, 6, 6, 1, 1, 1⟩,
   ⟨6, 3, 2, 1, 1, 0⟩,
   ⟨6, 3, 3, b, 0, 0⟩,
   ⟨7, 2, 5, a+1, 0, 0⟩,
   ⟨8, 2, 6, 1, 0, 0⟩,
   ⟨8, 1, 7, c, 0, 0⟩,
   ⟨8, 0, 8, 1, 0, 0⟩]

def C (a b c : Nat) : List Col :=
  [⟨2, 8, 4, 1, 0, 1⟩,
   ⟨2, 7, 4, c, 1, 1⟩,
   ⟨2, 6, 5, 1, 1, 1⟩,
   ⟨3, 6, 6, b+1, 1, 1⟩,
   ⟨4, 5, 8, a, 1, 1⟩,
   ⟨4, 5, 8, 1, 1, 1⟩,
   ⟨5, 4, 0, 1, 1, 0⟩,
   ⟨5, 4, 1, a, 0, 0⟩,
   ⟨6, 3, 3, b+1, 0, 0⟩,
   ⟨6, 2, 4, 1, 0, 0⟩,
   ⟨7, 2, 5, c, 0, 0⟩,
   ⟨8, 2, 6, 1, 0, 0⟩]

def certified (rs : List Col) :=
  good 0 rs ∧ ordered 0 rs ∧ flat Col.y rs = (flat Col.x rs).reverse

set_option maxRecDepth 4096 in
theorem certificates (a b c : Nat) :
    certified (A a b c) ∧ certified (B a b c) ∧ certified (C a b c) := by
  simp [certified,good,ordered,flat,A,B,C,List.reverse_append,List.append_assoc]

theorem number (rs : List Col) (h : certified rs) :
    val (flat Col.x rs) - val (flat Col.x rs).reverse = val (flat Col.z rs) := by
  have hv := subtraction rs 0 h.1
  rw [← h.2.2]
  omega

end FamilyColumns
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

end KaprekarWord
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

def conditions (rs : List Col) := certified rs ∧ allDigits Col.x rs ∧
    allDigits Col.z rs ∧ (flat Col.z rs).getLast? = some 8 ∨
    certified rs ∧ allDigits Col.x rs ∧ allDigits Col.z rs ∧ (flat Col.z rs).getLast? = some 6

theorem conditions_abc (a b c : Nat) :
    conditions (A a b c) ∧ conditions (B a b c) ∧ conditions (C a b c) := by
  obtain ⟨a0,b0,c0⟩ := certificates a b c
  exact ⟨Or.inl ⟨a0, by simp [A,allDigits], by simp [A,allDigits], by simp only [A,flat,List.getLast?_append]; simp⟩,
         Or.inl ⟨b0, by simp [B,allDigits], by simp [B,allDigits], by simp only [B,flat,List.getLast?_append]; simp⟩,
         Or.inr ⟨c0, by simp [C,allDigits], by simp [C,allDigits], by simp only [C,flat,List.getLast?_append]; simp⟩⟩

theorem digitsAt (rs : List Col) (h : conditions rs) :
    Nat.digits 10 (deskOutput (listH (flat Col.x rs))) = flat Col.z rs := by
  obtain ⟨cer,bx,bz,last⟩ : certified rs ∧ allDigits Col.x rs ∧ allDigits Col.z rs ∧
      ((flat Col.z rs).getLast? = some 8 ∨ (flat Col.z rs).getLast? = some 6) := by
    rcases h with ⟨c,x,z,l⟩|⟨c,x,z,l⟩
    · exact ⟨c,x,z,Or.inl l⟩
    · exact ⟨c,x,z,Or.inr l⟩
  rw [deskOutput,bagOf_listH _ (boundFlat _ _ bx),Multiset.coe_sort,
      List.mergeSort_eq_self _ (monoFlat rs 0 cer.2.1).1,← evalNat,← evalNat,
      number rs cer,evalNat]
  apply Nat.digits_ofDigits _ (by decide) _ (boundFlat _ _ bz)
  intro hn
  have t := List.getLast?_eq_some_getLast hn
  rcases last with l|l <;> rw [l] at t <;> simp only [Option.some.injEq] at t <;> omega

def phaseA (a b c : Nat) : Fin 10 → Nat := ![1,a,0,b+1,c+2,c+1,b+2,0,a+1,0]
def phaseB (a b c : Nat) : Fin 10 → Nat := ![1,c,a+2,b+1,0,0,b+1,a+1,c+2,0]
def phaseC (a b c : Nat) : Fin 10 → Nat := ![0,0,c+2,b+1,a+1,a+1,b+2,c,1,0]

set_option maxRecDepth 4096 in
set_option maxHeartbeats 4000000 in
theorem histograms (a b c : Nat) :
    listH (flat Col.x (A a b c)) = phaseA a b c ∧
    listH (flat Col.x (B a b c)) = phaseB a b c ∧
    listH (flat Col.x (C a b c)) = phaseC a b c ∧
    listH (flat Col.z (A a b c)) = phaseB a b c ∧
    listH (flat Col.z (B a b c)) = phaseC a b c ∧
    listH (flat Col.z (C a b c)) = phaseA a b c := by
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> funext i <;> fin_cases i <;>
    simp [listH,flat,A,B,C,phaseA,phaseB,phaseC,List.count_append,List.count_replicate]


def decimalWidth (m : Nat) := if m=0 then 1 else (Nat.digits 10 m).length

theorem step_width (a b c : Nat) :
    deskStep (phaseA a b c) = phaseB a b c ∧
    deskStep (phaseB a b c) = phaseC a b c ∧
    deskStep (phaseC a b c) = phaseA a b c ∧
    decimalWidth (deskOutput (phaseA a b c)) = 8+2*(a+b+c) ∧
    decimalWidth (deskOutput (phaseB a b c)) = 8+2*(a+b+c) ∧
    decimalWidth (deskOutput (phaseC a b c)) = 8+2*(a+b+c) := by
  obtain ⟨ha,hb,hc,oa,ob,oc⟩ := histograms a b c
  obtain ⟨ca,cb,cc⟩ := conditions_abc a b c
  have da := digitsAt _ ca
  have db := digitsAt _ cb
  have dc := digitsAt _ cc
  rw [ha] at da
  rw [hb] at db
  rw [hc] at dc
  have w (h : Fin 10 → Nat) (l : List Nat) (hd : Nat.digits 10 (deskOutput h) = l)
      (hl : l.length = 8+2*(a+b+c)) : decimalWidth (deskOutput h) = 8+2*(a+b+c) := by
    have hn : deskOutput h ≠ 0 := by
      intro hz
      rw [hz,Nat.digits_zero] at hd
      rw [← hd] at hl
      simp at hl
      omega
    simp [decimalWidth, hn, hd, hl]
  refine ⟨?_,?_,?_,w _ _ da ?_,w _ _ db ?_,w _ _ dc ?_⟩
  · simpa only [deskStep,da] using oa
  · simpa only [deskStep,db] using ob
  · simpa only [deskStep,dc] using oc
  all_goals simp [flat,A,B,C] <;> omega

def Live (n : Nat) (h : Fin 10 → Nat) := deskStep (deskStep (deskStep h)) = h ∧
  deskStep h ≠ h ∧ decimalWidth (deskOutput (deskStep (deskStep h))) = n ∧
  decimalWidth (deskOutput h) = n ∧ decimalWidth (deskOutput (deskStep h)) = n

theorem realization (a b c : Nat) (h : Fin 10 → Nat)
    (hh : h=phaseA a b c ∨ h=phaseB a b c ∨ h=phaseC a b c) : Live (8+2*(a+b+c)) h := by
  obtain ⟨ab,bc,ca,wa,wb,wc⟩ := step_width a b c
  have dAB : phaseB a b c ≠ phaseA a b c := by
    intro he; have eq := congrFun he 2; simp [phaseA,phaseB] at eq
  have dBC : phaseC a b c ≠ phaseB a b c := by
    intro he; have eq := congrFun he 0; simp [phaseB,phaseC] at eq
  have dCA : phaseA a b c ≠ phaseC a b c := by
    intro he; have eq := congrFun he 0; simp [phaseA,phaseC] at eq
  rcases hh with rfl|rfl|rfl <;> simp only [Live,ab,bc,ca,dAB,dBC,dCA,wa,wb,wc,ne_eq,not_false_eq_true,and_self]

#print axioms realization
end FamilyColumns
theorem forward : ∀ a b c : ℕ,
  let n := 8+2*(a+b+c)
  let output (h : Fin 10 → ℕ) :=
    let ds := (∑ i : Fin 10, Multiset.replicate (h i) i.val).sort (· ≤ ·)
    Nat.ofDigits 10 ds - Nat.ofDigits 10 ds.reverse
  let step (h : Fin 10 → ℕ) (i : Fin 10) := (Nat.digits 10 (output h)).count i.val
  let live (h : Fin 10 → ℕ) := step (step (step h))=h ∧ step h≠h ∧
    FamilyColumns.decimalWidth (output (step (step h)))=n ∧ FamilyColumns.decimalWidth (output h)=n ∧ FamilyColumns.decimalWidth (output (step h))=n
  ∀ h : Fin 10 → ℕ,
    (h=![1,a,0,b+1,c+2,c+1,b+2,0,a+1,0] ∨
      h=![1,c,a+2,b+1,0,0,b+1,a+1,c+2,0] ∨
      h=![0,0,c+2,b+1,a+1,a+1,b+2,c,1,0]) → live h := by
  exact FamilyColumns.realization

#print axioms forward
end A164735Forward
