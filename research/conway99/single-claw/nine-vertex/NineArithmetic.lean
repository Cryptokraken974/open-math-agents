import Mathlib.Tactic

namespace ConwayNine

/-- If the witness-to-empty edge totals agree and the pair capacity holds, the
six witnesses span exactly one edge, and the thirteen empties span none. -/
theorem witnessEdgeCount (e f : ℕ)
    (crossCount : 24 + 2 * e = 26 + 2 * f)
    (pairCount : 12 + 13 + 4 * f ≤ 30 - e)
    (edgeBound : e ≤ 15) :
    e = 1 ∧ f = 0 := by omega

/-- The possible split of a nine-set meeting a minimum-support eigenfunction. -/
theorem restrictedSigns (b p h t : ℕ)
    (balance : p = b + 2) (order : p + b + h = 9)
    (positiveDegrees : 3*p ≤ t+h) (bipartiteBound : t ≤ p*b) :
    b = 0 ∨ (b = 3 ∧ p = 5 ∧ h = 1 ∧ 14 ≤ t) := by
  have hb : b ≤ 3 := by omega
  interval_cases b <;> simp_all <;> omega

/-- Two disjoint-complement conditions on the three vertices in the second
triple force the two final rows to share at least two entries. -/
theorem threeRows (X Y Z : Finset (Fin 3))
    (hx : X.card = 1) (hy : Y.card = 2) (hz : Z.card = 2)
    (hxy : Disjoint X Y) (hxz : Disjoint X Z) :
    2 ≤ (Y ∩ Z).card := by
  have aux : ∀ A B C : Finset (Fin 3),
      A.card = 1 → B.card = 2 → C.card = 2 →
      Disjoint A B → Disjoint A C → 2 ≤ (B ∩ C).card := by decide
  exact aux X Y Z hx hy hz hxy hxz

#print axioms witnessEdgeCount
#print axioms restrictedSigns
#print axioms threeRows
end ConwayNine
