import Std.Tactic

namespace ConwaySquare

/-- The three independently derived moment residues for the seventeen-point low set
are incompatible with its spectral density bound. -/
theorem no_seventeen (f : Nat) (upper : f ≤ 41)
    (pairMoment : f % 4 = 2) (monoTriangles : f % 3 = 2)
    (squareTrace : f % 7 = 6) : False := by
  omega

/-- The allowed maximum-four profiles after the degree, edge, and moment identities.
The density inequality is 2f/w ≤ 3+w/9. -/
theorem max_four_profiles (w f : Nat) (size : 1 ≤ w ∧ w ≤ 36)
    (divisibility : w % 14 = 4)
    (moment : f % 4 = (w / 2) % 4)
    (monoTriangles : f % 3 = 0) (squareTrace : f % 7 = 5)
    (density : 18*f ≤ w*(27+w)) (oddDegrees : w ≤ 2*f) :
    (w = 18 ∧ f = 33) ∨ (w = 32 ∧ f = 96) := by
  have hw : w = 4 ∨ w = 18 ∨ w = 32 := by omega
  rcases hw with h|h|h <;> subst w <;> simp at density moment <;> omega

/-- The third moment and the skew congruence eliminate the (5,5,5) type. -/
theorem no_five_five_five (T r₁ r₂ r₃ : Nat)
    (rainbowIdentity : 3*T = 27 + 6*(r₁+r₂+r₃))
    (r₁mod : r₁ % 7 = 5) (r₂mod : r₂ % 7 = 5) (r₃mod : r₃ % 7 = 5)
    (skew : T % 7 = 0) : False := by omega

#print axioms no_seventeen
#print axioms max_four_profiles
#print axioms no_five_five_five
end ConwaySquare
