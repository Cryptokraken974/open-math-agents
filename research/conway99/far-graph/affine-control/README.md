# A positive control at the requested size and a twelve-row obstruction

The 140 triples of g42b.best.json implement the initial triangle and local degree tests at the actual Conway valency 14. The label action used to find them was the affine group acting on seven mate pairs, leaving each sign bit fixed. No symmetry assumption appears in the general mathematical reduction. The file includes the 84 star edges as independently checkable ground truth. The completion formula recovers precisely these 84 edges, and all 1,176 outer-to-label quotas hold. Of the 2,142 required disjoint nonedges, 483 have no common neighbor and 399 have one. The partial graph fails the Conway conditions. The file g84.best.json is a separate partial control found with the additional global sign swap. Its number of deficient pairs is 1,260. These examples came from restricted construction searches; no optimality is asserted.

The first example also provides a hand-sized rank obstruction. Select the sixty exterior vertices whose two labels both lie outside the fixed pair 0,1. They induce a simple eight-regular graph D. Form the signed Gram matrix G as in the main proof. Rational rank at most eleven requires all order-twelve minors to vanish. For the **first twelve lexicographic vertices**, the determinant of the principal minor is **63 modulo 101**. This excludes every Conway completion of these twelve proposed far neighborhoods on this labeling. Each entry of that minor is determined entirely by the twelve neighborhood lists, including proposed adjacencies to vertices outside those twelve. Elimination on the full matrix gives rank 59 modulo 101. Its rows sum to zero, proving rational rank exactly 59.

A degree-preserving two-edge switch changes the rational rank of G by at most four. Write D'=D+T and use U for endpoint incidence. The combined incidence C defined in the proof changes to C'=C−TU. Expanding the two Gram matrices gives

    G'−G = T(−2D−2I+UCᵀ) + (−2D'+C'Uᵀ)T.

Its rank is at most twice the rank of T. For a single switch, T is the sum of two transposed rank-one products, so its rank is at most two. Hence on these fixed far labels at least twelve switches separate the rank-59 example from any candidate of rank eleven. This is a necessary distance, with no attainment assertion.

From this directory run

    python3 check_candidate.py g42b.best.json
    python3 far_obstruction.py g42b.best.json

The independent checks use only Python integer arithmetic. The optional generator orbits.py also needs the z3 command line. Its arguments are a multiplicative subgroup of the residues mod 7 as comma-separated integers, the number of sign flips (1 or 2), and an output basename. For example: python3 orbits.py 1,2,3,4,5,6 1 /tmp/conway-42.
