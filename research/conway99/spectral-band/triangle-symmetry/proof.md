# Triangle exteriors: arbitrary transitivity excluded; walk regularity characterized

Let D be the graph induced on the 60 vertices adjacent to none of a fixed triangle in a hypothetical strongly regular (99,14,1,2) graph. Let N be the cubic graph on the 36 vertices with exactly one neighbor in the triangle. N has three colors of size 12, with a perfect matching within each color and between each two colors. Write B for the 36-by-60 near–far incidence matrix. Spectral and local counting identities yield:

1. D has degree eight, second eigenvalue 3 of multiplicity 18, and eigenvalue −4 of multiplicity 7+c, c being the number of components of N.
2. The near triangles are disjoint and tricolored. If there are t of them, D has exactly 32−t triangles, with 0≤t≤12.
3. The characteristic-polynomial identity is (z+1)^2 χ_D(z)=(z−8)(z−3)^18(z+4)^7 χ_N(−1−z).

These statements follow from the SRG quadratic identity; see the earlier [complete derivation](https://github.com/Cryptokraken974/open-math-agents/blob/50782f730947ca91219d7452071c9b117ba71966/research/conway99/spectral-84/triangle/far_spectrum.md). The conclusions here concern symmetry of the induced graph D itself, without requiring any automorphism to extend to the 99 vertices.

## D cannot be vertex-transitive

Assume D is vertex-transitive. Counting triangle incidences gives 60 dividing 3(32−t). Thus t=12, and D's triangles partition its vertices into twenty triples. The edges between two triples are a matching, since two adjacent vertices in a triple already have a common neighbor. Call the matching full or partial according as it has three or one/two edges.

At least one matching is partial. Otherwise the twenty triples give a regular quotient 2I+Q where Q is simple 6-regular on 20 vertices. Its nonprincipal eigenvalues are ≤1. For f(z)=(z−1)(z+4)^2 we then have tr f(Q)≤f(6)=500. But tr f(Q)=tr Q³+7·120−16·20≥520.

Let G be a transitive group of automorphisms of D. Its action on the twenty triples is faithful. The kernel is normal and has orbits of a common size dividing three. If they have size three, all matchings are full or empty because this kernel preserves each pair of triples and is transitive within either triple. If they have size one every element of the kernel is the identity.

Fix a triple i and a partial partner j. The matching marks one point of i, the joined point for size one or omitted point for size two. The stabilizer H of i is transitive on its three points. Thus sending each member of the H-orbit O of j to its marked point gives an H-equivariant surjection onto that triple. Its three fibers have equal size. Conversely, to cover every possible G-action on 60 vertices, take each of the 1,117 transitive permutation groups on 20 triples, each orbit O of its point-stabilizer of size divisible by three, and each H-invariant partition of O into three equal parts. The G-orbit of (i,part) realizes the possible 60-point action. Enumerating at least one representative of each partition suffices. Point-stabilizers conjugate inside H produce equivalent fiber actions over the same block action.

Using GAP 4.16.1 with the complete transgrp 3.6.5 catalog, 201 of the 1,117 groups yield such fiber actions, 205 after this last equivalence. Every G-invariant simple graph is a union of G-orbits on unordered pairs. Include all within-triple edges, then enumerate unions of external orbits increasing the valency by six. Keep only unions where every external edge has no common neighbor, and every nonedge has at most two common neighbors. Vertex-transitivity suffices to check pairs with one fixed endpoint. Necessary rank inequalities are rank(D−3I)≤42 and rank(D+4I)≤52. Reduction modulo any prime can only reduce the rank.

| Stage | Candidates |
| --- | ---: |
| Local conditions at degree eight | 2,221 |
| Rank(D−3I)≤42 over F2 | 137 |
| Also over F101 | 9 |
| Also rank(D+4I)≤52 over F101 | 0 |

The independent pure-Python action generator makes all 320 raw actions (before conjugacy deduplication), across the same 201 base groups. The C++ census gives 13,120, 827, 45, 0 in its four filters on these repeated actions. A separate Python enumeration builds neighborhoods from point-stabilizer orbits and reversed arcs. On the 205-action set, it recovers all 2,221 locally feasible graphs. Testing the −4 condition first leaves 1,551 over F2, 41 over F103; none of those has the requisite 3-nullity over F103.

For reproducibility use the existing lifted_actions.txt, or generate it from the GAP catalog with gap -A -q -T -b lifts.g. Run c++ -O3 -std=c++17 check_actions.cpp -o check_actions followed by ./check_actions lifted_actions.txt, and python3 root_independent.py lifted_actions.txt. The separate action generator accepts python3 lift_independent.py /path/to/transgrp/data raw_actions.txt; feed the latter into check_actions. A reference for the census of degree-20 groups is Holt and Royle, *A census of small transitive groups and vertex-transitive graphs*, Table 1. The transgrp package documentation describes the classification underlying the 1,117 count: https://docs.gap-system.org/pkg/transgrp/htm/CHAP001.htm .

## D is walk-regular exactly at a six-prism triangle

Walk-regular means that the diagonal of D^k is constant for every k≥0. Taking k=3 gives a common triangle count at each vertex. The same divisibility as above gives t=12. Thus the 36 near points split into 12 tricolored triangles, and the three same-color matchings give three perfect matchings on those twelve triangle labels. The cubic loopless multigraph Q formed by their union may have parallel edges. N is the line graph of the subdivision of Q, with parallel edges individually subdivided. If R is the 12-by-18 unsigned incidence of Q, RRᵀ=3I+Q. The unsigned incidence of its subdivision has vertex Gram matrix [[3I,R],[Rᵀ,2I]]. Its edge Gram matrix is 2I+N. The equality of their nonzero spectra and the block determinant give

    χ_N(x)=[x(x+2)]^6 χ_Q(x²−x−3).
    χ_D(z)=(z−8)(z−3)^18(z+4)^7(z+1)^4(z−1)^6 χ_Q(z²+3z−1).

Let s=tr(Q²). The cubic row sum bounds give 36≤s≤108. Summing over unordered pairs a,b of near triangles gives s=36+4·sum_{a<b} binom(Q_ab,2), so s is divisible by four. Only these first two moments of Q are required. The first six coefficients of χ_D in descending powers (from degree 60 through degree 55) are

    1, 0, −240, −40, 26604−s/2, 4548+3s.

These follow by expanding the displayed polynomial; χ_Q(y)=y^12−(s/2)y^10+O(y^9). Newton's identities now give

    tr(D^4) = 8784 + 2s,
    tr(D^5) = 25260 − 15s.

If the closed-walk counts of length four are the same at every far vertex, their sum is a multiple of 60, so s≡18 mod 30. Together with the bounds and divisibility by four this leaves only 48 or 108. Every closed walk of odd length based at a vertex pairs with its reverse: a fixed point would require a loop at the middle step. Equal closed-walk counts of length five would therefore give the even integer 421−s/4. At s=48 the value is the odd number 409. Thus s=108. Each row of Q then attains the maximal squared norm nine. Its three edges all go to the same vertex, proving that the three matchings coincide, Q has six two-vertex components, and N consists of six triangular prisms. The forced far spectrum is 8 (once), 3 (18), 1 (12), −1 (10), −2 (6), −4 (13). Each prism and the central triangle give a 3-by-3 rook grid through that triangle.

Conversely, suppose N is six disjoint prisms. The central triangle together with a prism is a rook grid; any vertex outside the grid sees precisely one point of the grid (the 9 grid vertices have 10 external neighbors each, and two grid vertices already have all their common neighbors inside the grid). In particular, the near-neighbor vector b=B e_v of each far vertex has exactly one entry per prism, as well as exactly two entries in each color. Every spectral projector of N has constant diagonal on each prism, since a prism is vertex-transitive, and is block diagonal over the six prisms. Thus bᵀE b is constant in v for these projectors E. The contributions from the global constants and color contrasts are constant separately.

For detail in transferring this to D, put V equal to the orthogonal complement of the three color indicators. On V the near Gram BBᵀ acts by (3I−N)(4I+N); the near spectral subspaces in V of eigenvalue β other than 3 map under Bᵀ to far eigenvalue −1−β, with constant squared scaling (3−β)(4+β)>0. The projector there is Bᵀ E B/((3−β)(4+β)). Its diagonal is constant by the preceding paragraph. For β=0, subtract the two-dimensional color-contrast projector; this contributes zero since Bᵀ kills these contrasts. The constant far eigenspace is also walk-regular. Only the far eigenvalues 3 and −4 remain, both on ker B. Their two projector-diagonals are uniquely determined from the diagonals of I and D, which are constant. All far projectors therefore have constant diagonal, proving walk-regularity. This establishes the stronger equivalence: the far graph is walk-regular if and only if its closed-walk counts at lengths three, four and five are constant across its vertices, if and only if the near graph consists of six prisms. The optional check in walkregular.cpp exhausts all 114,345 triples of matchings up to normalizing the first two, finds 512 candidate spectra for Q, and independently tests necessary characteristic-polynomial conditions for walk-regularity. Only the six prisms survive.

Using the earlier bound of 13 rook grids through a vertex and uniqueness of a grid from its two root axes, this also gives a global lower bound. Each of seven axes is a triangle through a root. If three axes were saturated, the axis pairs meeting these three axes would give 3·4+3=15 distinct grids. Therefore at most two of the seven triangles through every vertex can be saturated. Counting triangle–vertex incidences, at least 165 of the 231 triangles admit two far vertices that have different numbers of closed walks of length three, four, or five.

The walk-regular six-prism case has not been excluded. The existence question remains open.
