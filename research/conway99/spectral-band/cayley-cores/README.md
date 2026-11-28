# Exact maxima with a 96- or 98-vertex Cayley subgraph

For a 99-vertex simple graph forbid two adjacent vertices having more than one common neighbor, and forbid any two distinct vertices having more than two common neighbors. Among all such graphs containing, on some 96 vertices, *any* undirected Cayley subgraph of valency at least twelve, the exact maximum number of edges is **615**. With 98 in place of 96 the exact maximum is **595**. The subgraph can have arbitrary vertex labels, and none of its automorphisms need extend to the final graph. Thus the 690-edge threshold is unattainable throughout these families.

## Upper bound

A Cayley graph uses an inverse-closed set of steps. Inverse orbits have sizes one or two, hence any inverse-closed set of size at least twelve contains an inverse-closed subset of size twelve. It suffices to consider the latter.

Fix a 12-regular Cayley core K on n=96 or 98 vertices, with adjacency indicator A and common-neighbor count c. Form its slack graph on old vertices, joining x,y if c(x,y)+A(x,y)<2. The K-neighbors of any new vertex (meaning its neighbors among the original vertices) in an admissible extension must form a clique in that slack graph. Denote the clique number by b. Next enumerate each old nonedge whose insertion alone leaves all pair bounds true. Join two of these candidate edges if adding both together keeps the bounds true, and denote this compatibility graph's clique number by a. Every added set of old edges is a clique in this graph, since edge deletion always preserves admissibility. Consequently any 99-vertex extension has at most

    6n + a + (99−n)b + binom(99−n,2)

edges. This is an upper bound even if a maximum clique's members are jointly incompatible or its vertex neighborhoods cannot coexist. The proof never assumes it can realize all individual maxima in a particular core.

## Finite enumeration

For each group the identity is labeled 0. For an inverse-closed step set S the codegree at displacement z≠0 is exactly the number of ordered products xy=z with x,y in S. The bounds read #(xy=z) + [z in S] ≤2. Enumerate subsets formed by appending one inverse orbit at a time in increasing order. Reject on the first exceeded bound. Conjugation gives isomorphic cores, so the clique calculation need be run on one member per inner-conjugacy orbit only. The slack graph is vertex transitive, hence its largest clique has a translate containing the identity. For the inside compatibility graph this vertex-transitive shortcut is used only when there is exactly one individually admissible displacement, an involution whose  n/2 candidate edges form one orbit. All other cases are searched directly. The maximum clique routine branches on a proper greedy coloring; a union of h independent color classes contains at most h members of a clique.

| n | groups | admissible connection sets | groups admitting a core | inner-conjugacy classes | maximum bound |
|---:|---:|---:|---:|---:|---:|
| 96 | 231 | 5,072 | 24 | 332 | 615 |
| 98 | 5 | 252 | 1 | 18 | 595 |

The GAP Small Groups Library supplies a representative for every group at these orders. The counts are for the specified multiplication tables before quotienting by conjugacy or arbitrary graph isomorphism. Each binary file contains its multiplication table in row-major order, one byte per entry, zero based. The included tables can be generated from GAP with the supplied script. If GAP changes its internal enumeration of elements, table contents may change but the reported groupwise invariant counts do not.

## Equality and replay

The earlier 615-edge example contains the 96-point core of its arithmetic recipe. Run:

    python3 sharp_core.py packing-615.json

The 595-edge example uses GAP SmallGroup(98,3) with the twelve steps displayed in verify_595.py, and attaches one new vertex to seven old vertices. Run:

    python3 verify_595.py

A full replay checks every column of catalogue.tsv against a fresh C++ enumeration:

    python3 replay.py --jobs 3

Only the degree-12 run is needed for the stated theorem. The optional degree-13 and degree-14 modes are auxiliary; at degree 14 the program tests only connection sets consisting of inverse pairs without an involution. GAP is optional with the included tables. These are exact finite computational checks, without a Lean certificate.

## Removing one point from a 100-vertex Cayley graph

There is a third sharp bound. Suppose the packing on 99 vertices contains every surviving edge of a 100-vertex Cayley graph of degree at least twelve after one point is removed. Its total number of edges is then at most **599**, and this is attained. A violation of the caps in the original graph is witnessed on at most five vertices (a diamond or K₂,₃). Some left translation avoids the single removed vertex, so the original graph must itself have been admissible. As before one may retain twelve connection steps. Transitivity lets the calculation remove the identity regardless of which point was specified.

Across all sixteen groups of order 100 there are 3,040 admissible connection sets of size 12 on five of the groups. They form 48 inner-conjugacy classes. Every identity deletion starts with 588 edges. The enumeration computes the admissible old-edge compatibility graph exactly as above, now on the remaining 99 points. Four group types cannot add even a single edge; the fifth, SmallGroup(100,14), allows at most eleven. Its 599-edge witness and the reconstruction below check equality.

    python3 verify_599.py

The count for order 100 in the 'max_addable_directions' column of catalogue.tsv is the number of individual eligible edges **after** removing one point, since the remaining graph is usually not transitive. The terminology about displacements applies only to n=96,98.


## Other nearby orders

For orders 90, 91, 92, 93, 94, 95, 97 and 99 there are respectively 10, 1, 4, 2, 2, 1, 1 and 2 small groups. Across all 23 these additional enumerations produced no admissible twelve-step connection set. Thus the upper bound of 615 covers the entire contiguous interval of Cayley core sizes from 90 through 99, followed by 599 for a potential core restricted from 100. The complete replay now covers 275 groups from 90 through 100.
