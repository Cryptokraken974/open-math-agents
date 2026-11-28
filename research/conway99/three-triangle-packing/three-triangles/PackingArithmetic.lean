import Std.Tactic

namespace ConwayTriplePacking

/-- An integral symmetric zero-row-sum projector multiple has even trace.
    In rank two its off-diagonal entry would be -5/3. These two
    established prerequisites force rank zero. -/
theorem no_between_defect (b : Nat) (limit : b ≤ 2)
    (evenTrace : ∃ z : Nat, 5*b = 2*z)
    (fullRankEntry : b = 2 → ∃ q : Int, 3*q = -5) : b = 0 := by
  obtain ⟨z, hz⟩ := evenTrace
  by_cases hb : b = 2
  · obtain ⟨q, hq⟩ := fullRankEntry hb
    omega
  · omega

/-- Trace on the residual eigenspaces forces all six within-triangle
    contrasts to have zero adjacency eigenvalue. -/
theorem no_within_defect (h f : Int) (h0 : 0 ≤ h) (h6 : h ≤ 6)
    (traceEq : 11 - 6 - h + 3*f - 4*(80-f) = 0) : h = 0 := by
  omega

/-- At the maximum both terms of the packing deficit vanish. -/
theorem attained (w d s : Int) (hd : 0 ≤ d) (hs : 0 ≤ s)
    (identity : 2*(14832-w) = d+s) :
    w ≤ 14832 ∧ (w = 14832 ↔ d = 0 ∧ s = 0) := by
  omega

#print axioms no_between_defect
#print axioms no_within_defect
#print axioms attained

end ConwayTriplePacking
