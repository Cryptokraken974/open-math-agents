# Finitely many small deviations from the reversing repair

In the branch of fourteen separated stars with root twice the seven-by-seven crown graph (see ../fourteen_cliques.md), no admissible extra perfect matching has between zero and six nonreversing pairs. The written argument already bounds their number by fourteen. Thus any surviving repair must have between seven and fourteen. These conclusions concern this root only.

A reversing pair joins arc labels (i,j) and (j,i). Use the representative reversing matching M0 joining copies with the same copy bit. Given any M that retains some reversing pairs, independent copy relabelings on each directed arc put all those reversing matches into M0. Remove the remaining j canonical pairs; the undirected pairs of indices on which they lie are a multiset of j edges on seven indices, each of multiplicity at most two. Relabel the seven indices; within each of these unordered index pairs its removed copies can be chosen in the interval starting at zero. Now match the remaining 2j points in every allowed way, requiring disjoint root labels and prohibiting any new reversing match. This exhausts M, possibly with repetitions up to isomorphism.

census.py generates multiset supports by adjoining one edge, allowing new labels up to seven, then canonicalizes by permutations within the classes of degree and neighbor-degree multiset. For each support it enumerates all admissible perfect matchings on the removed endpoints. Denote the auxiliary graph's adjacency by D. The integer matrix K=41I+8J−4D would equal (2H+I)², so its determinant must be a square. For M0 the square class of det K0 is 2337 = 41·57 by the baseline spectrum in ../fourteen_cliques.md. In coordinates of the affected points M only changes D by a matching difference E. The determinant lemma gives det K / det K0 = det(I−4(K0⁻¹)_S E). pre.py computes K0⁻¹ over the rationals and checks the inverse by exact matrix multiplication. inv.json holds its numerator and common denominator. The exponent of that denominator in the local determinant calculation is 2j, hence even. census.py first rules out nonsquares modulo primes, then computes the exact integer determinant and tests for a square for every residual case.

| Nonreversing pairs | Support classes | Representative repairs | Surviving determinant test |
|---|---:|---:|---:|
| 1 | 1 | 0 | 0 |
| 2 | 3 | 3 | 0 |
| 3 | 7 | 16 | 0 |
| 4 | 19 | 310 | 2 |
| 5 | 48 | 4758 | 0 |
| 6 | 130 | 106589 | 83 |

For the 85 surviving cases, check_survivors.py factors the exact characteristic polynomial of D. For each irreducible factor f of exponent e away from the constant eigenvalue 22, H acts over its primary subspace with eigenvalues t satisfying f(10−t²−t)=0. If this polynomial remains irreducible, e must be even and the factor occurs in H with exponent e/2. Otherwise there are two conjugate-under-t↦−1−t factors whose exponents in H sum to e. The checker enumerates all such assignments and computes the first and third traces by Newton's identities. All 85 residual examples fail to attain simultaneously trace H=0 and trace H³=840. The latter is forced by the five triangles per point in this root branch.

To replay with Python 3.10 or newer and SymPy:

    python3 pre.py
    python3 census.py 6
    python3 check_survivors.py surv4.json surv6.json

The tests use exact arithmetic and are not a formal certificate in Lean.
