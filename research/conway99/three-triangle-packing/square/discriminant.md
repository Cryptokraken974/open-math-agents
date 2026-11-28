# The two Conway eigenspace discriminants and a square test on 44 vertices

Let A be the full adjacency matrix of a putative (99,14,1,2) graph. For any principal 44-by-44 submatrix of 27I−9A+J its determinant is zero or a perfect integer square. For any principal 54-by-54 submatrix of 44I+11A−2J its determinant is zero or eleven times a perfect integer square. These statements use no choice of root or local regularity. The square-units argument below distinguishes 1 from 7; positivity of the minors alone does not give either conclusion.

Work in the rational Euclidean space Q^99. Its three orthogonal eigenspaces are the constant line and V_+,V_− for eigenvalues 3 and −4 of dimensions 54 and 44, respectively. Indeed A²=12I−A+2J, the eigenvalue 14 on constants is simple, and trace and dimension give the multiplicities. The projectors onto those last two spaces are

    P_−=(27I−9A+J)/63,     P_+=(44I+11A−2J)/77.

Let δ(V) denote the determinant of dot products in any rational basis, modulo multiplication by a nonzero rational square. It is positive for these spaces. If a rational orthogonal projector P has no p in its denominators, its image in the standard lattice over Z_(p) is a direct orthogonal summand. Indeed P and I−P give complementary lattice projections, and both images are free over this localized principal ideal domain. In the combined basis, the standard lattice has unit Gram determinant because this is an invertible lattice change of basis. Hence both Gram determinants are p-units. In particular v_p(δ(im P)) is even for this prime.

It follows directly from P_− that the only possible odd prime exponents of δ(V_−) are at 3 and 7. At 3 apply the same argument to P_+, whose denominator is prime to 3. The constant line has discriminant 99. The orthogonal decomposition of Q^99 therefore gives

    99 · δ(V_+) · δ(V_−) = 1 modulo rational squares.

Since 99 has 3-valuation two, the 3-valuation of δ(V_−) is also even. Its positive squarefree representative is thus 1 or 7.

At 2 the V_− lattice is unimodular. It is even: any lattice vector x in this summand is orthogonal to the constant line, and its squared norm modulo 2 is Σ x_i² ≡ Σ x_i = 0. Every even unimodular lattice over Z_(2) of rank 44 has determinant 1 modulo 4 up to multiplication by an odd unit square. For a proof, find a pair of basis vectors with unit mutual product, as the nonsingular reduction modulo 2 has zero diagonal. Their two-by-two Gram has even diagonals and odd off-diagonal and hence determinant −1 modulo 4. Split off this unimodular plane orthogonally over Z_(2); the complementary summand is again even and unimodular. Repeat 22 times. The full determinant is (−1)^22 = 1 modulo 4, since each odd unit square is 1 modulo 4. The class 7 has residue 3 modulo 4, which is impossible. This proves

    δ(V_−) = 1,      δ(V_+) = 11     modulo rational squares.

For any choice of 44 points, take the rational vectors P_−e_i. Their Gram equals the principal submatrix of P_−, since the projector is symmetric and idempotent. If independent, their discriminant equals δ(V_−). Scaling by 63 multiplies that determinant by 63^44, a square. The determinant of the integer submatrix is consequently a positive rational square and hence an integer square. The same reasoning with 54 points and 77 gives the second assertion. If an integer equals 11 times a rational square then the rational square is the square of an integer, since the square of the denominator in lowest terms must divide 11.

## The unlabeled 60-point target

For the 60 points at distance greater than one from all members of a triangle, their rational span in V_− has dimension 42. In the normalization with Gram 27I−9A+J the rational two-dimensional orthogonal complement has a basis with Gram diagonal 24 and off-diagonal −12. These facts are proved in the [far Gram decomposition](https://github.com/Cryptokraken974/open-math-agents/tree/ea29b1f9d0f1004309f2ea0f0a9b62ceafcf92ac/research/conway99/unlabeled-search/unlabeled). The two-dimensional determinant is 432=3·12². The ambient discriminant is still 1 on scaling the Euclidean form by 63 in dimension 44. Orthogonal multiplication therefore gives discriminant 3 for the rational 42-dimensional far span. In particular if an unlabeled 8-regular graph D on 60 is a true far graph, every nonsingular 42-by-42 principal submatrix of 27I−9D+J has determinant three times an integer square. After obtaining rank 42, one need only check one basis: the determinants of any two bases have square ratio.

## A second obstruction at the prime three

For a nonsingular rational form with diagonal coefficients d_1,…,d_n the Hasse invariant at a prime p is the product of the Hilbert symbols (d_i,d_j)_p over all i<j. It is invariant under rational basis changes. On orthogonally summing two forms their invariants multiply, with the additional factor given by the Hilbert symbol of their determinants. At an odd prime, a unimodular integral lattice diagonalizes with p-adic unit coefficients, and every pair of units has Hilbert symbol +1. For the two rational projectors above, this gives Hasse invariant +1 for V_− at every odd prime other than 3 and 7 directly. At 3 the plus-space is unimodular. The constant space is one-dimensional, and the three discriminants are all units modulo squares at 3. The orthogonal-sum formula in the standard 99-space now yields Hasse invariant +1 for V_− at 3 too. Scaling by 63 does not change this 3-adic form since 63=3²·7 and 7, congruent to 1 modulo 3, is a square in Q_3.

The two square-determinant candidate matrices (204,86) and (584,222) from the local cyclic search are both positive definite. Their 3-adic Hasse invariants are both **−1**. This alone rejects both, independently of the 51-vertex compatibility search. Run python3 hasse.py cyclic.txt candidate_204_86.txt candidate_584_222.txt. The initial seed cyclic.txt passes this 3-adic test but was excluded by its individual support norm. The arithmetic is exact: for odd p, writing a=p^αu,b=p^βv with u,v units gives the symbol (−1)^{αβ(p−1)/2}(u|p)^β(v|p)^α. Rational diagonal coefficients come from the ratios of successive leading principal minors.

## The rational form is determined

In fact the minus-four Gram space is rationally isometric to a diagonal form with forty-two coefficients 1 and two coefficients 7. This statement concerns the rational span; embedding integer vectors into an integral diagonal lattice is not asserted. The classification uses the Hasse–Minkowski theorem and the Hilbert reciprocity law. The 3-adic exclusion above requires neither this rational classification nor a real existence assertion.

At 2, an even unimodular lattice splits into binary planes as above. A plane with normalized quadratic polynomial ax²+uxy+by² (u odd) has a nonzero isotropic vector modulo 2 precisely when a,b are not both odd, in which case its determinant is 7 modulo 8. Such a vector lifts to a primitive isotropic one over Z_2 because the polar pairing with some vector is odd. Splitting off an isotropic pair exhibits the hyperbolic plane. If a,b are both odd the determinant is 3 modulo 8. The number of these latter planes among the 22 must be even since the full determinant is 1 modulo 8. A pair of them also forms two hyperbolic planes over Z_2: sum a primitive vector from each plane to get a nonzero isotropic vector modulo 2, lift and split off a hyperbolic plane. The remaining even binary plane has determinant 7 modulo 8 and hence is hyperbolic. Thus V_− is hyperbolic of rank 44 over Q_2. It is diagonal (1,−1) repeated 22 times, so its Hasse invariant at 2 is (−1,−1)_2^{231}=−1.

At the real place the form is positive definite with Hasse invariant +1. Every odd prime other than 7 gives +1 as above. Hilbert reciprocity forces the remaining Hasse invariant at 7 to be −1. The diagonal form (1 repeated 42 times,7,7) has the same dimension and determinant square class, is positive definite, and has local Hasse invariants (7,7)_p=(7,−1)_p, which are −1 at 2 and 7 and +1 elsewhere. The classification of rational quadratic forms gives the claimed isometry. Scaling by 63 preserves the local invariants in dimension 44 with square determinant: (63,63)_p appears 946 times and the remaining factor is (63,δ(V_−))_p^{43}=1. Hence the stated isometry applies to the integral normalization K as well.

For the far Gram space the two-dimensional orthogonal complement diagonalizes over Q to (24,18), with square classes (6,2). Removing it changes the Hasse invariant by the product (6,2)_p(3,3)_p=1 at every place. Indeed (2,2)_p=1 and (3,2)_p(3,−1)_p=(3,−2)_p=1 because 1²−3·1²=−2 is a norm. Therefore the 42-dimensional rational far Gram is isometric to the diagonal form (1 repeated 39 times,3,7,7). This provides basis-independent arithmetic tests for an unlabeled 60-vertex input.

## A seed that shows the 44-point test adds information

Starting from cyclic.txt in this packet, switch edges (8,25),(13,21) to (8,21),(13,25). The four complete neighborhoods and all 48-point pair caps remain valid. Both normalized eigenspace forms are positive definite on the 44 noncentral vertices. Yet the determinant of their minus-four Gram is

    45912849290312900466124105871801657785648401485021184,

strictly between the squares of 214272838433416241675658552 and its successor. Thus the seed is impossible by one integer square-root test without selecting a further vertex. Replay with python3 discriminant.py.

The companion census switches every possible two disjoint edges in a single link between distinct exclusive-neighbor groups of the same seed. Of 480 valid simple degree-preserving switches, 155 preserve all common-neighbor caps. In 25 cases both restricted Gram forms are positive definite. All 25 have a nonsquare minus-four determinant and are ruled out by the arithmetic test. This counts the switches of this fixed seed only. Run python3 switches.py from this directory.

## Testing one point earlier

For any set of 43 points whose restricted minus-four Gram is nonsingular with determinant d, its rational orthogonal complement in the full 44-space must be a line of square class d. Therefore its form Q must satisfy Q plus the line ⟨d⟩ is isometric to the displayed 44-dimensional diagonal form. For any 41 independent far points, replace the line by ⟨3d⟩ and the target by the displayed 42-dimensional diagonal form. These are necessary tests before a full basis is present.
