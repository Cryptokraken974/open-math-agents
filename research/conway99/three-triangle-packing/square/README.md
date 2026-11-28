# Reducing four complete Conway neighborhoods to permutations on ten symbols

Let a0,a1,a2,a3 be the cyclically ordered corners of an induced square in a hypothetical strongly regular graph with parameters (99,14,1,2). Indices below are taken modulo four. Write t_i for the unique common neighbor of a_i,a_{i+1}. Each t_i sees just those two corners, consecutive tips are nonadjacent, and the only optional edges among the tips are the two pairs of opposite tips. This follows directly from the saturated common-neighbor counts at corners and the fact that each full neighborhood induces a matching.

Let X_i be the ten remaining neighbors of a_i after removing the two corners and two tips. These four sets are disjoint and entirely outside the eight marked vertices. Each point of X_i sees exactly one corner. The square and its four complete neighborhoods therefore have exactly 48 vertices, of which 44 are noncentral. Exactly 51 points have no corner neighbor.

## A seed description using ten symbols

Each X_i induces a perfect matching because the other four points in the neighborhood of a_i are already matched into pairs. Between X_i and X_{i+1} there is a matching. Indeed, each x in X_i needs two common neighbors with a_{i+1}. One is a_i. The point t_i cannot see x, since both lie in the neighborhood of a_i where t_i already has its mate. Thus the remaining common neighbor of x and a_{i+1} is either t_{i+1} or a unique point of X_{i+1}. The same count in the other direction gives the matching property.

Define ε_i=1 when t_{i−1} and t_{i+1} are nonadjacent and ε_i=0 when they are adjacent. Then ε_i=ε_{i+2}. The matching between X_i,X_{i+1} misses exactly ε_i points at each end. Indeed a_i and t_{i+1} need two common neighbors. They already have a_{i+1}, and also have t_{i−1} exactly when the two opposite tips are joined. Any remaining common neighbor belongs to X_i. For a missing matched pair (x,y), the forced tip edges are x–t_{i+1} and y–t_{i−1}. These account for every tip-to-X adjacency.

For x in X_i its degree into X_{i+2} is exactly the number of surviving consecutive matching edges at x (zero, one or two). Its two required common neighbors with a_{i+2} can only be nonincident tips that see x or vertices of X_{i+2}. Each of its two missing consecutive matching edges has already forced it to see one such tip. Thus each opposite link is bipartite of maximum degree two, with ε_{i−1}+ε_i total missing degree on each side compared with a two-factor.

Consequently one may encode every possible 48-point seed by the following data, allowing multiple encodings:

1. Complete each consecutive matching to a bijection on ten points, uniquely when one edge is missing. Identify the labels along three sides of the square using those bijections. Only the closing permutation remains. Record up to four deleted edges from the consecutive bijections. Their locations determine all tip-to-X edges, and the two opposite-tip bits determine which sides have deletions.
2. Record the four perfect matchings within X_i as fixed-point-free involutions on the same ten labels. A simultaneous relabeling makes the first one the standard matching (01)(23)(45)(67)(89). Three involutions remain free.
3. Complete each opposite link to a 2-regular bipartite multigraph, pairing the outstanding degree deficits on the two sides, with repetitions permitted in these auxiliary completed graphs. Such a graph decomposes into two perfect matchings by alternating along its even cycles, including doubled edges. Record its two permutations and at most two deletions per opposite link. Retain only simple restored links with the prescribed degrees.

This uses three free fixed-point-free involutions, five permutations and up to eight deleted edges on ten symbols. Check all known adjacencies and common-neighbor caps after restoring the four groups, corners and tips. Every Conway graph admits such a description since every nonedge supplies an induced square. A seed passing the local checks need not extend.

An independent arithmetic obstruction applies to these seeds before trying a hidden vertex. [The two rational eigenspace discriminants](discriminant.md) force every full-rank 44-point minus-four Gram determinant to be a perfect integer square. The 42-point determinant for the unlabeled far target is three times a square, and a full-rank 54-point plus-three determinant is eleven times a square. A specific single edge switch passes both real semidefinite tests and fails the square test.

## All 17,792 starting rows survive the four-corner counting test

Earlier census: [17,792 first-row types](https://github.com/Cryptokraken974/open-math-agents/tree/01ffb5f62f9ed20505b4faa184979a591f34e5d9/research/conway99/far-graph/first-row). [Prior rerooting reduction](https://github.com/Cryptokraken974/open-math-agents/tree/ea29b1f9d0f1004309f2ea0f0a9b62ceafcf92ac/research/conway99/unlabeled-search/reroot) shows 1,715 suffice after changing roots and central triangle. Its positive controls on the individual rows saturated two neighborhoods on 28 points.

Here core.cpp constructs one 48-point graph for every row in the entire original census. Start with the two original full neighborhoods, of opposite corners r,x, with common neighbors a,b. Ten vertices are still missing from the neighborhood of a. They all see a, an additional neighbor of r, and an additional neighbor of x. The ten eligible additional neighbors at either center are determined by the unfilled nonmate-pair labels containing a. Pair these lists by a bijection, then add a matching on the ten vertices. Repeat for b, and join the two new sets of ten by a bipartite graph of degrees at most two. The generator uses backtracking and pseudorandom ordering to find certificates. The independent checker reads the supplied certificates without trusting the generator, reconstructs each original eight-neighbor row, verifies all 1,128 pair upper bounds and all common-neighbor equalities at the four degree-14 square corners. All 17,792 rows pass. The four-neighborhood counting test alone therefore cannot discard even one of the original row types.

All 17,792 completed seeds supplied by this initial generator nevertheless fail the full spectral restriction: each comes with an explicit integer vector v on the 44 noncentral vertices B with vᵀ(27I−9A_B+J)v<0. In an actual solution this matrix is a principal submatrix of a positive semidefinite matrix, namely 63 times the projection onto the adjacency eigenspace at −4. Each witness excludes the particular completed seed. A single row has many possible completions.

## Positive definite seeds and a test for the 49th vertex

On a genuinely completable seed let K=27I−9A_B+J. If K has full rank 44, the noncentral vectors span this whole eigenspace, whose dimension is 44 by the adjacency spectrum 14,3,−4 with multiplicities 1,54,44. A candidate unseen vertex y is nonadjacent to each square corner. Hence its boundary support S meets each of the four complete corner neighborhoods in an unordered pair of nonmate labels not already realized by another boundary common neighbor. For each corner there are exactly 51 such pairs. The adjacencies of y to all of B are their union. Write s for its indicator on B. The required squared norm is

    (1−9s)ᵀ K⁻¹ (1−9s) = 28.

For any two complete supports the rational bilinear form must likewise equal 1 or −8, determining their nonadjacency or adjacency. Thus a full-rank seed gives an exact recognition algorithm: enumerate candidate support vectors satisfying the four label constraints, the known common-neighbor caps and this norm test; seek one per unfilled label at each corner (in total 51), use the bilinear forms to prescribe pair adjacencies, then verify every degree and pair count of the 99-vertex graph. Testing the last graph makes this sufficient as well as necessary. All modular norm checks in this packet use primes not dividing the integer determinant. Candidates with singular K need a separate residual-space treatment; the criterion here states its full-rank assumption.

cyclic.txt is an explicit seed obeying the local requirements and positive definite in both full-graph eigenspace forms when restricted to B. There are no holes, all tips opposite one another are joined, and the 40 exclusive-neighbor vertices carry an order-five local rotation. The other 51 points may break every symmetry. K has determinant 827568144807446412418087762243895326828848259716366336. Fix the unfilled label corresponding to the second admissible nonmate pair in the published ordering at corner 0. Its required hidden vertex has 1,240 distinct candidate supports passing all the adjacency and common-neighbor caps against the 48 old vertices. Every one fails the norm test modulo 1009. Thus even this spectrally positive seed cannot extend by that required point. The flexible permutation templates and the many completions of an opening row remain open.

## Complete exclusion of 680,625 local cyclic square completions

Fix the following adjacent-side wiring but allow both opposite 10-set links to vary. Within each X_i number points by (e,j) for e=0,1 and j in integers modulo five, with the internal matching (0,j)–(1,j). Opposite tips are joined in both pairs, so there are no deleted edges. The shifts on the two columns of each consecutive link are as follows. Each entry (f,s) sends (e,j) from row i to (f,j+s) in row i+1.

| Side i | e=0 | e=1 |
| --- | --- | --- |
| 0 | (1,2) | (0,3) |
| 1 | (0,4) | (1,0) |
| 2 | (0,0) | (1,1) |
| 3 | (0,0) | (1,3) |

**Theorem.** No Conway graph contains this square wiring when its two opposite links are invariant under j↦j+1. All adjacencies involving the remaining 51 vertices are allowed to break that rotation.

In each opposite link the four shift multiplicities have row and column sums two. Either each block uses one shift (5⁴ choices), or only the diagonal or antidiagonal blocks are used, two distinct shifts in each (2·10² choices). This gives exactly 825 simple 2-regular bipartite links and 680,625 ordered pairs of them. Check all local common-neighbor caps. The rotation lets family.cpp use one representative per five-orbit as the first point in checking each pair of exclusive-neighbor vertices. Pairs involving a corner or tip satisfy their required local caps from the fixed construction and the prescribed 2-regular links.

Exactly 32,746 square seeds pass the local caps. Every one of their 44×44 K matrices is invertible modulo 1,000,003. At each unfilled pair label in the neighborhood of corner zero, the required vertex needs a support realizing one unfilled pair at each other corner, with compatible restrictions on all shared tips. Distinct boundary points in that support need spare common-neighbor capacity. At any other boundary point u, adding the vertex requires |N(u)∩S|+[u∈S]≤2. The exact norm test is applied modulo this prime. For 32,737 seeds at least one unfilled pair has zero possible supports.

The nine remaining seeds are listed in family-left.txt. Fraction-free integer elimination rejects seven: their K matrices are nonsingular by the preceding modular check, and fail strict positive definiteness. The two remaining seeds have indices (204,86) and (584,222). Both K matrices have positive determinant 38761768093839781843145161749840757851503787090835931136 and are positive definite. For the first, enumerate every boundary support by the four nonmate pair constraints and pair caps. Of 64,931 possible supports, only 141 satisfy the norm modulo 1,000,000,007. For the second the corresponding counts are 66,146 and 191. Two candidate supports from distinct true vertices must have a bilinear product 1 or −8 modulo this prime and cannot coincide as pair labels in any of the four corner neighborhoods. In either compatibility graph precisely one vertex has at least fifty neighbors. A 51-clique is therefore impossible. An exact maximum clique search in max_cliques.py gives the stronger upper bound of three individually compatible supports at a time in each case, with a three-clique attained in the modular graph. This exhausts the specified local wiring, including all choices of both opposite links.

For the family replay from this directory:

    c++ -O3 -std=c++17 family.cpp -o /tmp/conway-families
    /tmp/conway-families cyclic.txt /tmp/conway-families-left.txt
    cmp /tmp/conway-families-left.txt family-left.txt
    python3 remaining.py
    python3 last.py candidate_204_86.txt candidate_584_222.txt

remaining.py recreates the two inputs for the final command. last.py checks the last two cases with independent Python code using a different prime and a complete compatibility test. For all 32,746 penultimate cases, family.cpp uses exact modular arithmetic. cyclic.cpp uses floating-point suggestions only to discover the example that supplied the wiring. Its numerical selection is outside the proof of the exclusion.

## Replay

From this folder, with Python 3.10+, run python3 check.py to independently verify every 48-point certificate and its negative integer witness, and python3 norm.py cyclic.txt for the positive core. The generator uses the C++17 standard library. To regenerate certificates using the same ordering, pass core.cpp's compiled binary the paths to first-rows.txt, a text file of the consecutive integers 0 through 17791, an output filename, and 128 for the attempts cap. A different standard-library shuffle may generate different valid positive witnesses. The compressed files give the exact independently verified witnesses. The numerical ordering used to discover negative directions plays no role in their integer verification. These are mathematical and exact computational findings, without a Lean verification or a solution of the 99-vertex problem.
