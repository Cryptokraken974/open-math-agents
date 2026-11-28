# Exact pair counts for constructions on 84 vertices

For a simple 12-regular graph H put s(x,y)=adjacency(x,y)+number of common neighbors for distinct vertices. Call a pair bad when s is outside {1,2}. Every Conway exterior has zero bad pairs.

## Bounds and explicit examples

* Across all degree-12 Cayley graphs on 84 vertices the sharp minimum is **252 bad unordered pairs**. The edge list cayley-84.txt attains this, with s=0,1,2,3 on 84,924,2310,168 pairs respectively.
* The graph in partial-84.txt is 12-regular of diameter two with **210 bad pairs**. Its pair-score histogram is 1:1155, 2:2121, 3:189, 4:21. All 3,486 scores were computed by direct neighborhood intersections. The unrestricted minimum is unknown here. This graph was found by a heuristic search with four free vertex orbits of the nonabelian group of order 21.
* Suppose a group of order 42 acts freely with two vertex orbits. If all pairs in the same orbit satisfy the target, at least **252 cross-orbit pairs** fail it. Equality is attained by two-orbit-witness.txt. This covers every group of order 42 and permits unrelated intra-orbit graphs.
* Even the weaker upper bound s≤2 on every pair is impossible if H admits a transitive group of order at most 672. No primitive action on 84 vertices supports a 12-regular graph. These are obstructions to the looser pair problem. The 99-graph already has deep necessary restrictions on its automorphism group.

## Cayley search

Use all fifteen GAP SmallGroups of order 84. An inverse-closed set S of size 12 determines H, with vertices g adjacent to gs. At the identity the score for x≠e is [x∈S]+the number of ordered pairs (a,b)∈S² with ab=x. The failing displacements of the identity are precisely the failing pairs incident to each vertex, by translation. Thus six bad displacements mean 84·6/2=252 bad unordered pairs.

Enumerate S by successively adjoining inverse pairs or involutions. All counts grow monotonically. Prune any partial S with more than six displacement scores already exceeding 2. At size twelve count all zeros and all entries above 2. Every potential set with at most six total bad displacements survives this pruning. The program cayley.cpp and per-group logs tables/q6-*.log enumerate the possibilities exactly; all minima are at least six and the first group realizes six. The table.g file in tables/ regenerates the multiplication tables using GAP. A previous exhaustive cap-2 check for these same groups found no degree-12 set satisfying the upper cap alone; the coset-action conclusion below also needs this easy special case (repeat cayley.cpp with allowance 0, and inspect the complete count).

## Two free orbits of size 42

The six group tables are constructed by tables.py as semidirect products. The list is exhaustive: the Sylow subgroup of order seven is normal. A complement of order six exists by Schur–Zassenhaus; it is cyclic or S3. A cyclic complement acts with image of order 1,2,3,6 in Aut(C7) and each choice is unique up to isomorphism. For S3 the image has order 1 or 2, giving the other two groups.

Write A,B for the inverse-closed nonidentity steps on the two orbits. Write C for the arbitrary cross steps, so an edge joins (0,g) to (1,gc). Both A,B have size a=12−c where c=|C|. Summing the required scores over the 41 nonidentity vertices of one orbit gives 41≤a²+c(c−1)≤82. This forces 4≤c≤9 for any construction satisfying the within-orbit counts alone.

Let X* denote the formal group-ring sum of inverses of X. The three score functions are the coefficients of

    A²+A+CC*,   B²+B+C*C,   AC+CB+C.

The first two omit the identity coefficient. Normalize C by left translation so it contains the identity; such a translation corresponds to choosing a new first-orbit basepoint and conjugating A, and hence loses no graph. Retain the numerically least normalized translate. Enumerate C, pruning as soon as either CC* or C*C has nonidentity multiplicity over two. This leaves 1,369,118 normalized possibilities across the six groups and six degrees. Enumerate A and B by inverse orbits, imposing their respective same-orbit score conditions. Exactly 29,340 ordered (A,B,C) triples remain under this C normalization. Directly evaluating each triple shows at least six of the 42 cross displacements bad, with equality for (C7:C3)×C2. Left translation gives 42 distinct unordered cross edges/pairs per displacement.

The program replay_cross.py checks each of the 29,340 retained triples independently using 84 explicit binary neighborhood rows constructed from the group table. It checks all root pairs of both same-orbit types, all cross displacements, and every pair of each successively best witness. It reproduces all 36 minima and the aggregate count.

## Transitive actions

A faithful transitive action of order 84k is a right-coset action on a core-free subgroup of order k. For k=2,3,5,7 enumerate conjugacy classes of elements of prime order and deduplicate their cyclic subgroups under group conjugacy. For k=4,8 every subgroup is conjugate into a fixed Sylow 2-subgroup. Enumerate all subgroup classes of that Sylow and deduplicate under the entire group. For k=6 every group of order six has a normal subgroup of order three and a complementary involution. Enumerate the possibilities for a cyclic subgroup of order three, take each involution class of its normalizer, form the generated group and deduplicate. Reject a nontrivial core. Enumerate these subgroups in every SmallGroup of order 168,252,336,420,504,588,672; actions.g and actions504.g record the procedure. Counts are 79,44,160,1,194,84,440 respectively. Adding all six primitive degree-84 groups gives 1,008 action records, counting records without merging between the two lists.

For each action enumerate orbits on unordered vertex pairs. Each is a regular graph. Compute each single orbital's contribution to s at vertex 0 and the cross two-step-path contributions for each two orbitals. Every invariant graph is a union of orbitals. Enumerate unions of degree at most twelve, pruning any s>2, since additions cannot reduce s. No degree-12 union survived in any action. For the six primitive groups even a single orbital has degree greater than twelve. Together with the fifteen regular groups this proves the claimed bound. There is no complete claim for larger transitive imprimitive groups. The group and primitive-action classification catalogs used are GAP SmallGrp and PrimGrp.

## Bilinear graphs at the exact order 84

The projective incidence construction with an exact match to this order uses the 84 nonzero vectors of F13² modulo ±1. Join distinct classes when a nondegenerate bilinear form B(x,y) has value ±1. We check the alternating determinant and both equivalence classes of nondegenerate symmetric forms. The latter are the standard split and nonsplit binary quadratic spaces in odd characteristic. Simultaneous relabeling under a change of basis gives equivalent graphs.

Every pair has at most two common neighbors. Independent vector representatives determine at most four signed solutions, paired by negation. For dependent distinct classes the multiple is not ±1 and there are no common neighbors. Let m be the initial edge count, T the triangle count, and U the number of edges belonging to two triangles. A deletion can destroy at most two of the initial triangles. It can also remedy at most five of the U initial offending edges: itself and four distinct sides of triangles through it. Inserting edges cannot destroy old triangles. Any graph satisfying the upper count condition can have at most 504/3=168 triangles. A Conway exterior has exactly 140 (see the cited preceding round). The full graph has 231 triangles, seven at the root and 14·6=84 other triangles meeting root neighbors. Therefore a Conway exterior requires at least max(ceil(U/5),ceil((T−140)/2)) deletions, with the number of additions determined by the final 504 edges.

| Form | m | T | U | Min. deletions to satisfy upper count | Min. deletions to Conway exterior | Min. additions to Conway exterior |
|---|---:|---:|---:|---:|---:|---:|
| Alternating | 546 | 364 | 546 | 110 | 112 | 70 |
| Split symmetric | 540 | 292 | 366 | 74 | 76 | 40 |
| Nonsplit symmetric | 539 | 280 | 350 | 70 | 70 | 35 |

The last two columns remain valid under any relabeling. The source matrices, edge counts and triangle counts are computed by geometry.py using integers modulo 13. These are lower bounds, without an optimality assertion for the edit distances.

## Reproduce

From this directory, run python3 replay.py with Python 3.10+ and a C++17 compiler named c++. The supplied action-generator archive lets the graph search run without GAP. The GAP files are provided to independently regenerate the classifications. To regenerate the six group multiplication tables for the two-orbit search, use python3 tables.py. The independent geometry check uses only python3 geometry.py. The three listed graph candidates can be tested directly with python3 metrics.py followed by their text filenames. All these are finite computations or written mathematical arguments. This work contains no Lean verification.
