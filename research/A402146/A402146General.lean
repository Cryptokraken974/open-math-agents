import RestrictedGrowth
namespace RestrictedGrowth

theorem strip_length_le (t : List ℕ) : (strip t).length ≤ t.length := by
  induction t with
  | nil => rfl
  | cons x xs ih => cases x <;> simp [strip] <;> omega

theorem exists_fit_of_growth (w : List ℕ) (hg : Growth 0 w) :
    ∃ as : List ℕ, Fits as w := by
  cases w with
  | nil => exact ⟨[],rfl⟩
  | cons x t =>
    cases x with
    | zero =>
      have hh : Growth 0 (strip t) := (growth_strip 0 t).mp hg.2
      obtain ⟨as,hs⟩ := exists_fit_of_growth (strip t) hh
      exact ⟨t.count 0 :: as,rfl,hs⟩
    | succ x => have := hg.1; omega
termination_by w.length
decreasing_by all_goals subst_vars; simp_all [List.length_cons]; exact Nat.lt_succ_of_le (strip_length_le _)

theorem shape_of_growth {w : List ℕ} (hg : Growth 0 w) :
    ∃ as : List ℕ, ∀ j, w.count j = multiplicity as j := by
  obtain ⟨as,h⟩ := exists_fit_of_growth w hg
  exact ⟨as,((fits_iff_growth_content as w).mp h).2⟩

theorem multiplicity_injective {as bs : List ℕ}
    (h : ∀ j, multiplicity as j = multiplicity bs j) : as = bs := by
  induction as generalizing bs with
  | nil =>
    cases bs with
    | nil => rfl
    | cons b bs => have := h 0; simp [multiplicity] at this
  | cons a as ih =>
    cases bs with
    | nil => have := h 0; simp [multiplicity] at this
    | cons b bs =>
      have hab : a=b := by simpa [multiplicity] using h 0
      have htail : as=bs := ih (fun j => by simpa [multiplicity] using h (j+1))
      rw [hab,htail]

end RestrictedGrowth
