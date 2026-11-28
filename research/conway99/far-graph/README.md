# Conway’s 99-graph from one labeled 60-vertex graph

A Conway graph would have 99 vertices, degree fourteen and exactly one or two common neighbors for an adjacent or nonadjacent pair, respectively. This work reduces existence to a search for one simple eight-regular graph D on sixty prescribed labels. The problem remains open.

## The remaining construction

Fix six mate pairs among twelve labels. The vertices of D are the sixty unordered pairs of labels other than the six mate pairs. Every true Conway graph supplies such a D by taking the vertices with no neighbor in a chosen triangle and labeling them by their two neighbors in the first near fiber.

An earlier triangle reduction took D and an additional 36-by-60 incidence table as inputs. Here **D alone is the input**. For fixed D, two of the three unknown near-incidence arrays have known sum. Their signed difference W has a computable integral Gram matrix G. Its rank is exactly eleven in a solution, and all its nonzero squared singular values lie in [12,49/2]. For each label, enough pairs of far vertices achieve the largest possible absolute inner product on their shared support to form a connected graph. Each such pair fixes a relative sign. Propagating those signs recovers a whole column. The row-sum equation determines how to orient the twelve columns, up to one global interchange. This gives a deterministic polynomial-time completion test for each labeled D with no discrete choices. The final thirty-six near vertices and three triangle vertices are then attached and every pair is checked directly. An unsuccessful test can reject a particular D with its assigned labels. General nonexistence would require excluding all admissible labeled graphs.

* [The exact far-only theorem and its proof](triangle-tiling/far/README.md)
* [Complete candidate checker](triangle-tiling/far/solve.py) and [exact controls](triangle-tiling/far/checks.txt)
* [Independent implementation and proof of deterministic sign recovery](signs/README.md)

The far-only checker rebuilt the known 243-vertex ternary example using only its labeled 180-vertex far graph, then verified all 29,403 unordered pairs. Its twenty signed columns were forced up to a global interchange. A second implementation independently recovered the signs by propagation and verified the entire graph. The near edges also have direct integer formulas.

## The first finite construction step

For the fixed far vertex {0,2}, a neighborhood is a set of eight edges on the twelve labels. The four labels 0,1,2,3 have degree at most one there, and each other label has degree at most two. The vertex itself and the six mate pairs are excluded. There are 12,636,431 such raw neighborhoods. Exactly **17,792** remain after relabeling the mate pairs while fixing {0,2}. This reduces every possible solution to one of these first rows without assuming that the solution has an automorphism. Burnside counting and independent enumeration give the same totals. [Census and representatives](first-row/README.md).

To extend a row, assign further neighborhoods with mutual adjacency consistent in both directions. For any assigned subset of rows, its signed Gram submatrix is already determined. Reject an impossible signed norm or inner product as soon as it occurs. Reject any block with rational rank above eleven. A nonzero determinant of order twelve modulo a prime proves such an obstruction using only the chosen rows. Positivity and compatibility with the discrete signed row domains provide additional pruning. The finite first-row census by itself makes no assertion about which rows extend globally.

## A twelve-vertex rotation is locally impossible

Label the twelve points cyclically, with opposite points as mates. Consider the twelve far vertices {i,i+1}. Suppose that shifting all endpoint labels by one carries each of their far-neighborhood lists to the next. An exact enumeration finds 6,290 unsigned starts and 23,668 choices of the twelve signed incidences after the indicated necessary tests. For 23,348 of these, some required additional vertex has no admissible neighborhood. In each of the remaining 320, two required vertices have incompatible possible neighborhoods. All of this last stage allows the remaining 48 vertices and all incidence signs to break the rotation arbitrarily. Thus even the twelve specified neighborhood lists cannot have this local rotation pattern. [Proof, sources and replay](cyclic-exclusion/README.md).

## A concrete failed construction

There is a separate exact formulation by selecting 140 triples of three pairwise disjoint label pairs. Five triples pass through each of the 84 exterior vertices. The triples give 420 edges. A three-label degree formula determines the 84 other edges with no extra choices. A remaining cover test asks for at least two common neighbors on 2,142 specified pairs. [Proof, parity checks and reconstructor](triangle-tiling/README.md).

An explicit packing at the requested size passes all local triple reconstruction tests. Of its 2,142 required pairs, 882 have too few common neighbors. The induced far graph has signed Gram rank 59. Its first twelve neighborhood lists already give a determinant of 63 modulo 101. They cannot be part of a solution with these labels. One two-edge switch changes the rank by at most four. [Packing, independent verifier and twelve-row obstruction](affine-control/README.md).

## Other reductions and exact tests

* [A square and its four triangle tips](square/README.md). The square and its tips together leave at most nineteen vertices without seed neighbors. Once all edges touching the other vertices are supplied, the hidden graph has a deterministic decoder.
* [A rank-thirty characterization of the labeled 84-vertex exterior](paired-star/paired-star-gram.md) and [the last two Gram dimensions](completion/README.md). Once the 39-vertex near graph and its incidence with all far vertices are fixed, for a suitable triangle at most nine far neighborhoods must be supplied before the dimension-two decoder. These are conditional completion results.
* [The quotient of a near graph by its mate pairs](prisms/README.md), [the four-grid branch](prisms/twelve.md) and [the three-grid branch](prisms/eighteen.md). The three-grid branch gives 563 local models, all of which pass a sixty-triple test on eighteen vertices.
* [Triangle spreads in an aligned branch](triangle-spread/README.md). The 192 initial types all pass an uncolored subset-design test.

The theorems are written mathematical arguments. The controls use exact integer or rational computations. None of the new equivalences is certified end-to-end in Lean. No 99-vertex solution or general nonexistence proof was obtained.

Prepared for Cryptokraken974. The [previous round](https://github.com/Cryptokraken974/open-math-agents/tree/962196aefd1543c86b9841b8de640ff811f52e1b/research/conway99/single-claw) gives the unlabeled four-point criterion.
