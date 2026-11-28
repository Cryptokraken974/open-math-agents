import Mathlib.Tactic

/-! Two scalar obstructions for the 84-vertex spectral reconstruction. -/

namespace ConwayPacking.FrameBounds

/-- An integer coordinate satisfying the squared-norm bound and the
cleared frame diagonal estimate is at most thirteen. -/
theorem coordinateCapCleared (u : ℤ) (hu : 0 ≤ u)
    (hnorm : u ^ 2 ≤ 2016)
    (hframe : 8064 * u ≤ 98784 + 47 * u ^ 2) : u ≤ 13 := by
  have hupper : u ≤ 44 := by
    by_contra h
    have ha : 0 ≤ u - 45 := by omega
    have hb : 0 ≤ u + 45 := by omega
    nlinarith [mul_nonneg ha hb]
  by_contra h
  have ha : 0 ≤ u - 14 := by omega
  have hb : 0 ≤ 44 - u := by omega
  nlinarith [mul_nonneg ha hb]

/-- The preceding coordinate bound in the same Rayleigh-quotient units as
the written proof. The auxiliary diagonal value may be any real number. -/
theorem coordinateCap (u : ℤ) (d : ℝ) (hu : 0 ≤ u)
    (hnorm : (u : ℝ) ^ 2 ≤ 2016)
    (hcount : (u : ℝ) ≤ d)
    (hrayleigh : d ≤ 49 / 4 + (24 - 49 / 4) * (u : ℝ) ^ 2 / 2016) :
    u ≤ 13 := by
  apply coordinateCapCleared u hu
  · exact_mod_cast hnorm
  · have hreal : (8064 : ℝ) * (u : ℝ) ≤ 98784 + 47 * (u : ℝ) ^ 2 := by
      linarith
    exact_mod_cast hreal

/-- An integral edge multiplicity cannot be two when the two-coordinate
Rayleigh quotient is at most one quarter. -/
theorem edgeMultiplicityCap (m : ℕ)
    (hrayleigh : (14 * (m : ℝ) - 24) / 12 ≤ 1 / 4) : m ≤ 1 := by
  have hreal : (14 : ℝ) * (m : ℝ) ≤ 27 := by linarith
  have hint : 14 * m ≤ 27 := by exact_mod_cast hreal
  omega

#print axioms coordinateCap
#print axioms edgeMultiplicityCap

end ConwayPacking.FrameBounds
