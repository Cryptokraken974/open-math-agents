# Conway's 99-graph: a spectral interval and three forbidden patterns

A solution would be a simple graph on 99 vertices of degree 14 in which adjacent vertices have exactly one common neighbor and nonadjacent vertices have exactly two. This packet gives equivalent construction targets. Existence remains open in this work.

**The spectral target.** Construct any 12-regular graph H on 84 vertices whose adjacency eigenvalues on the zero-sum subspace all lie between −4 and 3. Every such H reconstructs a 99-vertex solution. Equivalently, minimize the largest |λ+1/2| on that subspace, denoted by ρ. Its universal lower bound is 3.5, and equality forces reconstruction. A failed candidate actually has ρ>3.5001. The [main proof](band.md) recovers the hidden incidence labels from an integral root lattice. The [local gap proof](local-obstructions.md) gives an explicit separation and a failure certificate using at most ten rows of the defect matrix. [The final reconstruction](outer_packing_proof.md) is reproduced from the preceding round.

**The forbidden-pattern target.** For each pair in H, add its adjacency indicator to its common-neighbor count. Require every sum to be 1 or 2. Join the pairs with sum 1 in an auxiliary graph. It suffices and is necessary for that graph to avoid three specific induced patterns, on four, five and six vertices respectively. There is a [separate proof](forbidden-patterns.md) using line graph recognition and interlacing, and a [bitset checker](candidate/patterns.py).

Natal and Al-saadi had previously established the necessary exterior spectrum. The converse in the present packet starts with only the two endpoints of an interval and the degree. See [arXiv:2610.16266v2](https://arxiv.org/abs/2610.16266v2).

## The best candidate obtained in this round

The [504-edge list](candidate/cayley-84.txt) is connected and 12-regular. Exact elimination and a separate integer-polynomial/Sturm calculation give **4.307178 < ρ < 4.307179**. Its pair (0,12) violates the required lower count: those vertices are nonadjacent with no common neighbor. Its defect matrix also has a four-row principal submatrix with determinant −3, on indices 75,79,80,82. The graph is a numerical-search result with rationally verified bounds. This value supplies an upper bound for the unrestricted minimum; the search does not establish optimality.

To check from the candidate directory, use Python 3.10 or newer:

    python3 check.py cayley-84.txt 4.307178 4.307179
    python3 sturm.py cayley-84.txt 4307179/1000000
    python3 local_obstruction.py cayley-84.txt
    python3 patterns.py cayley-84.txt
    python3 controls.py

The [abelian census](abelian/README.md) accounts for all 10,308,792 abelian connection sets and shows that none even reaches 4.90. Nonabelian and unrestricted searches were heuristic.

## Other ways to narrow the construction

| Result | Proof and replay |
|---|---|
| The known 615-edge packing is optimal across all 99-vertex packings containing a Cayley subgraph of degree ≥12 on 90 through 99 vertices. | [Finite census and sharp witnesses](cayley-cores/README.md) |
| Any 92-vertex candidate has an exact positive-semidefinite rank-six test for unique seven-vertex completion. Some 79-vertex induced seed would reconstruct every hypothetical solution by forcing. | [Completion](seven-vertex-completion/README.md) and [forcing](seven-vertex-completion/forcing.md) |
| A labeled packing with at least 670 edges has at most one Conway completion. Any 137 of its 140 labeled exterior triangles determine a solution if one exists. | [Rigidity and erasure checks](triangle-reconstruction/README.md) |
| The 60 vertices far from any triangle cannot induce a vertex-transitive graph. | [Transitive actions, exact ranks and independent checks](triangle-symmetry/proof.md) |
| The spectral interval is impossible at orders 85 through 143 and above 144. Order 144 remains undecided by this argument. | [Order bounds](other-orders/spectral_gap.md) |
| A vertex-transitive binary parity relaxation on the 84 exterior labels has minimum degree 18. | [Binary certificates](binary/README.md) |

## Scope of verification

The interval equivalence, the three-pattern proof, the order bounds, and the reconstruction arguments are mathematical proofs. The candidate checks and the stated finite censuses use exact arithmetic unless an explicit approximation bound is given. The known 243-vertex graph was used for positive controls. [FrameBounds.lean](formal/FrameBounds.lean) checks the coordinate cap and edge-multiplicity inequalities from the interval proof. [CycleMoment.lean](formal/CycleMoment.lean) checks the auxiliary ordered-pair moment identity for any 84-by-84 symmetric binary matrix with zero diagonal and entry sum 1008. Both compiled with mathlib. The reconstruction theorem and open problem have not been formalized in these files.

Prepared under Cryptokraken974 for Left to Solve, 28 November 2026. The preceding research note is #166864 on Conway99Graph.conway99Graph.
