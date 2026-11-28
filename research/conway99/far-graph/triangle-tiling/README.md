# Determining all 84 missing star edges from the exterior triangles

**Theorem.** Let F be the complete graph on 14 labels with the seven mate pairs deleted. Its 84 labeled edges are possible exterior vertices. A Conway graph exists exactly when one can select 140 unordered triples of exterior vertices meeting the following tests.

1. In each triple the three edges of F have pairwise disjoint label sets. Every exterior vertex appears in five triples, and two different triples share at most one exterior vertex. Joining vertices in the same triple gives a 10-regular graph K with 420 edges.
2. For each three-element set of labels, carry out the local degree test below. The three formulas must all give zeros or ones. This recovers all 84 other exterior edges deterministically.
3. In the recovered exterior H, each pair of disjoint labels-sets that is not an edge of K has at least two common neighbors. This tests exactly 2,142 unordered pairs. No other pair checks are required.

These conditions constitute a finite construction problem. Neither a family of triples satisfying them nor a disproof is claimed. In particular, the single 140-triple choice remains a large coupled problem. There are 35,560 admissible triples before the simultaneous conditions.

## Necessity and the degree table

Fix a root in a Conway graph. Its fourteen neighbors form seven mate edges, since every edge has exactly one common neighbor. Each outer point has two nonmate labels, and each nonmate pair occurs exactly once: it shares the root, cannot have a second common neighbor in the matching, and has exactly one further common neighbor. Write x=ij for the exterior point with labels i and j.

Each outer x has exactly one outer neighbor in the i-star, one in the j-star, one in each of their mate stars, and two in every other star. In fact for every label p its outer-neighbor incidence demand is

    b_x(p) = 2 − [p belongs to x] − [the mate of p belongs to x].

Count common neighbors of x and p: a matching partner of p lying in x is the unique possible common neighbor in the root-neighbor layer. In particular x has exactly two outer neighbors that share one of its labels. Deleting such edges leaves K of degree ten. A remaining edge xy has its unique common neighbor z in the exterior. All three pairs among x,y,z have disjoint labels: if x,z shared a label then that label and y would both be common neighbors of x,z. Consequently all K-edges split into unique triangles, with five triangles through each point. These are the 140 triples in the theorem.

## Three labels determine all their missing edges

For any three distinct labels a,b,c write x=ab, y=ac and z=bc, omitting vertices which are not edges of F. Put

    h_x(c) = 2 − [the mate of c is in x] − #{u adjacent to x in K : c is in u},

with h=0 for a nonexistent side x. Define h_y(b) and h_z(a) by the same formula. This is the residual number of neighbors of x in the c-star. All K-neighbors have already been counted. The remaining neighbors that could supply c must share a label with x and are exactly y,z when present. Thus h_x(c),h_y(b),h_z(a) are the degrees of the three sides in the as-yet-unknown simple graph on these sides. Each candidate adjacency is uniquely forced:

    H_xy = (h_x(c) + h_y(b) − h_z(a))/2,

and cyclically. Accept exactly if all three candidate adjacencies are zero or one. The sum of the two reconstructed entries for an absent side is its degree zero, so both must vanish. Every potential shared-label edge belongs to exactly one of these three-label sets. This procedure checks 280 label triangles with three sides and 84 with a mate pair and two sides.

It also forces the required perfect matching on every label star. For a present side x=ij, sum the displayed formula over all third labels a ≠ i,j, allowing a missing side to stand for zero:

    2·#neighbors of x sharing label i
      = Σ_a h_ij(a) + Σ_a h_ia(j) − Σ_a h_ja(i).

The first sum is two: the twelve unused labels have total demand 22 and the ten disjoint-label neighbors contribute twenty. In the second and third sums the baseline demand is 21 in each case. For example eleven choices of a give a present ia with a≠i,j, and exactly one choice a=mate(j) lowers its demand from two to one. The K-incidence totals in those two sums agree by symmetry: both count edges between the i-star and the j-star. An edge counted between those stars can never use their common vertex ij because K-neighbors share no label. Thus x has one neighbor sharing each of i,j. Together with the three-label degree equations this ensures all the demands b_x(p), and H is 12-regular. This argument also applies when there are k root labels: the baseline 21 becomes 2(k−3)−1, the first sum remains two, and K has degree k−4.

## Why only the disjoint-label nonedges require testing

Let U be the 84-by-14 incidence matrix of F, M the mate permutation matrix, I the identity and J an all-ones matrix of the required size. The just-proved mixed counts give HU=UC, C=J−I−M. Put

    R=H²+H−12I−2J+UUᵀ.

This symmetric integer matrix has zero diagonal and zero row sums from regularity. It also satisfies RU=0. Explicitly, UᵀU=11I+J−M, J_84 U=6U J_14, and C²+C=I+11J+M. For x=ij sum row x of R against the i-column and the j-column of U. The entries for points sharing a label with x sum to zero (the repeated diagonal is zero); hence the entries for disjoint-label points also sum to zero.

A disjoint-label K-edge has R_xy at least zero since its generating triangle provides a common neighbor. For a disjoint-label nonedge R_xy is its common-neighbor count minus two. The final lower-bound tests therefore force every entry on disjoint-label pairs to vanish. In RU=0, the row x and column c for any c not in x now leave just the two possible shared-label pair entries from the triple on the sides x=ab,y=ac,z=bc, giving a zero degree sum. This holds cyclically. The three-label inversion formula with all degrees zero forces all those entries zero too. Thus R=0.

To obtain the full graph, join the root to the fourteen labels, join mates to each other, and connect every exterior point to its two labels. The mixed demands give the right counts for label–exterior pairs; the root and label pairs follow directly from the missing matching. R=0 gives exactly the required outer pair counts. Hence the construction is sufficient.

There are 3,486 unordered outer pairs and 14·binom(12,2)=924 of them share a label. Of the 2,562 disjoint-label pairs, 420 are edges of K, leaving 2,142 tests. The reconstruction and coverage proof work more generally for any strongly regular graph with adjacent-pair count one and nonadjacent-pair count two: for root degree k≥4, replace 12I by (k−2)I in the definition of R and use k(k−2)/2 exterior points. For RU=0 one can use UᵀU=(k−3)I+J−M, J_ext U=((k−2)/2)UJ, and C²+C=I+(k−3)J+M.

## Early parity obstruction

The sum of three local degrees is even on every label triple. Their summed target is six for three present sides, two for a mate triple, so the three K-incidence counts must sum to zero modulo two. Each K-edge on four distinct labels contributes one to each of the four three-subsets of those labels. Thus the parity vector of the used four-label sets must have zero simplicial boundary over the field of two elements. The 364 equations have rank 286 on the 2,562 potential K-edges. One can see this directly: the boundaries of the four-sets containing any fixed label are independent (each contains its private opposite three-face); tetrahedra avoiding the fixed label have boundary equal to the sum of the four coned face boundaries. Every four-set supports at least one allowed disjoint-label pairing. The rank is therefore binom(13,3)=286.

If the unknowns are the 35,560 admissible triangles, the exact binary ranks of the local parity conditions, the 84 point-use parity equations, and their joint system are 273, 84 and 357. In particular all 273 parity tests are independent of point-use parity. The inhomogeneous all-odd point-use condition remains consistent. These figures concern a linear relaxation.

## Reproducible checks and scope

Run `python3 controls.py` and `python3 parity.py` with standard Python. The first independently constructs the nine-vertex rook graph with parameters (9,4,1,2) and a ternary Cayley graph with parameters (243,22,1,2); it checks every pair directly before extracting each triangle list, reconstructs the full graph solely from that list, checks edge-for-edge equality with the original, and checks every pair again. The known controls yield respectively zero and 660 disjoint-label triangles, four and 220 uniquely restored edges, and two and 17,930 disjoint nonedge coverage tests. `reconstruct.py` also accepts a candidate in the documented JSON format. The equivalence above is a written combinatorial proof. These independent finite computations are numerical controls; the full theorem has not been formalized in Lean.
