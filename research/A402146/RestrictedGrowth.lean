import Mathlib.Data.List.Basic
import Mathlib.Tactic.Linarith

namespace RestrictedGrowth

/-- Remove all copies of the least letter (0) and shift remaining labels down by one. -/
def strip : List ℕ → List ℕ
  | [] => []
  | 0::t => strip t
  | (n+1)::t => n :: strip t

/-- The entries of the shape are the excess multiplicities above one for
successive labels starting at zero. A restricted-growth word must start with
zero; after deleting its zeros the same rule applies to the higher labels. -/
def Fits : List ℕ → List ℕ → Prop
  | [], w => w = []
  | _::_, [] => False
  | a::as, 0::t => t.count 0 = a ∧ Fits as (strip t)
  | _::_, (_+1)::_ => False

def finalExtrasOnly : List ℕ → Prop
  | [] => True
  | a::as => (a = 0 ∨ as = []) ∧ finalExtrasOnly as

def canonical : List ℕ → List ℕ
  | [] => []
  | a::as => 0 :: (List.replicate a 0 ++ (canonical as).map Nat.succ)

@[simp] theorem strip_append (a b : List ℕ) : strip (a++b) = strip a ++ strip b := by
  induction a with
  | nil => rfl
  | cons x xs ih => cases x <;> simp [strip,ih]

@[simp] theorem strip_replicate (a : ℕ) : strip (List.replicate a 0) = [] := by
  induction a with
  | zero => rfl
  | succ a ih => simp [List.replicate_succ,strip,ih]

@[simp] theorem strip_succ (t : List ℕ) : strip (t.map Nat.succ) = t := by
  induction t with
  | nil => rfl
  | cons a as ih => simp [strip,ih]

@[simp] theorem count_zero_succ (t : List ℕ) : (t.map Nat.succ).count 0 = 0 := by
  induction t with
  | nil => rfl
  | cons a as ih => simp [ih]

theorem canon_fits (as : List ℕ) : Fits as (canonical as) := by
  induction as with
  | nil => rfl
  | cons a as ih => simpa [canonical,Fits] using ih

theorem strip_invert_of_count_zero {t : List ℕ} (h : t.count 0=0) :
    t=(strip t).map Nat.succ := by
  induction t with
  | nil => rfl
  | cons x xs ih =>
    cases x with
    | zero => simp at h
    | succ x => simp [strip, ← ih (by simpa using h)]

theorem strip_invert_of_empty {t : List ℕ} (h : strip t=[]) :
    t=List.replicate (t.count 0) 0 := by
  induction t with
  | nil => rfl
  | cons x xs ih =>
    cases x with
    | zero => simpa [List.replicate_succ] using congrArg (List.cons 0) (ih h)
    | succ x => simp [strip] at h

theorem determined {as : List ℕ} (h : finalExtrasOnly as) {w : List ℕ}
    (hw : Fits as w) : w=canonical as := by
  induction as generalizing w with
  | nil => exact hw
  | cons a as ih =>
    cases w with
    | nil => exact False.elim hw
    | cons x t =>
      cases x with
      | succ x => exact False.elim hw
      | zero =>
        obtain ⟨hc,ht⟩ := hw
        obtain ⟨hcond,htail⟩ := h
        have hh := ih htail ht
        rcases hcond with rfl | rfl
        · simpa [canonical,hh] using congrArg (List.cons 0) (strip_invert_of_count_zero hc)
        · have hs := strip_invert_of_empty hh
          simpa [canonical,hc] using congrArg (List.cons 0) hs

theorem unique_forces_final {as : List ℕ}
    (h : ∀ w, Fits as w → w=canonical as) : finalExtrasOnly as := by
  induction as with
  | nil => trivial
  | cons a as ih =>
    have liftWord (t : List ℕ) (ht : Fits as t) :
        Fits (a::as) (0 :: (List.replicate a 0 ++ t.map Nat.succ)) := by
      simpa [Fits] using ht
    have htail : finalExtrasOnly as := by
      apply ih
      intro t ht
      have eqn := h _ (liftWord t ht)
      have := congrArg (fun w => strip w.tail) eqn
      simpa [canonical] using this
    refine ⟨?_,htail⟩
    cases a with
    | zero => exact Or.inl rfl
    | succ a =>
      cases as with
      | nil => exact Or.inr rfl
      | cons b bs =>
        exfalso
        let t := canonical (b::bs)
        let variant := 0 :: (t.map Nat.succ ++ List.replicate (a+1) 0)
        have hv : Fits ((a+1)::b::bs) variant := by
          simpa [variant,Fits,t] using canon_fits (b::bs)
        have eqn := congrArg (fun w => w[1]?) (h _ hv)
        simp [variant,t,canonical,List.replicate_succ] at eqn

theorem unique_iff (as : List ℕ) :
    (∃! w : List ℕ, Fits as w) ↔ finalExtrasOnly as := by
  constructor
  · rintro ⟨w,hw,hu⟩
    exact unique_forces_final (fun t ht => (hu t ht).trans (hu _ (canon_fits as)).symm)
  · intro hf
    exact ⟨canonical as,canon_fits as,fun _ hw => determined hf hw⟩


/-- The first unseen label is k. At each step x may be at most k, and
thereafter labels up to and including max k (x+1) may be used. -/
def Growth : ℕ → List ℕ → Prop
  | _,[] => True
  | k,x::t => x ≤ k ∧ Growth (max k (x+1)) t

theorem growth_strip (k : ℕ) (t : List ℕ) :
    Growth (k+1) t ↔ Growth k (strip t) := by
  induction t generalizing k with
  | nil => rfl
  | cons x t ih =>
    cases x with
    | zero => simpa [Growth,strip] using ih k
    | succ x =>
      simp only [Growth,strip,Nat.succ_le_succ_iff]
      rw [show max (k+1) (x+1+1) = max k (x+1)+1 by omega,ih]

@[simp] theorem count_strip (j : ℕ) (t : List ℕ) :
    (strip t).count j = t.count (j+1) := by
  induction t with
  | nil => rfl
  | cons x t ih => cases x <;> simp [strip, List.count_cons,ih]

/-- Literal multiplicity of the j-th label in a shape. -/
def multiplicity (as : List ℕ) (j : ℕ) : ℕ :=
  (as[j]?).elim 0 Nat.succ

theorem fits_iff_growth_content (as w : List ℕ) :
    Fits as w ↔ Growth 0 w ∧ ∀ j, w.count j = multiplicity as j := by
  induction as generalizing w with
  | nil =>
    cases w with
    | nil => simp [Fits,Growth,multiplicity]
    | cons x t =>
      constructor
      · intro h; contradiction
      · rintro ⟨_,hc⟩
        simpa [multiplicity] using hc x
  | cons a as ih =>
    cases w with
    | nil =>
      constructor
      · intro h; contradiction
      · rintro ⟨_,hc⟩; simpa [multiplicity] using hc 0
    | cons x t =>
      cases x with
      | succ x => simp [Fits,Growth]
      | zero =>
        simp only [Fits,ih]
        have hg : Growth 0 (0::t) ↔ Growth 0 (strip t) := by
          simpa [Growth] using growth_strip 0 t
        rw [hg]
        constructor
        · rintro ⟨hc,hg,hm⟩
          refine ⟨hg,?_⟩
          intro j
          cases j with
          | zero => simp [multiplicity,hc]
          | succ j => simpa [multiplicity] using hm j
        · rintro ⟨hg,hm⟩
          refine ⟨?_,hg,?_⟩
          · simpa [multiplicity] using hm 0
          · intro j; simpa [multiplicity] using hm (j+1)

theorem literal_unique_iff (as : List ℕ) :
    (∃! w : List ℕ, Growth 0 w ∧ ∀ j, w.count j = multiplicity as j) ↔
      finalExtrasOnly as := by
  simpa only [← fits_iff_growth_content] using unique_iff as

end RestrictedGrowth
