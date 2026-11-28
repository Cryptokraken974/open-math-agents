# Complementary 12- and 24-vertex patches in Conway's graph

Fix a vertex r in a hypothetical strongly regular graph with parameters (99,14,1,2). Its fourteen neighbors form seven matched pairs, called axes here. Every exterior vertex x has a distinct nonmate pair of root-neighbor labels, namely its two common neighbors with r. For each two axes there are four exterior vertices, a cell. The graph on the 84 exterior vertices is 12-regular.

Select three axes S. Write A for the twelve vertices whose two labels belong to S, B for the 24 whose two labels belong to the four other axes, and C for the 48 remaining vertices. For a vertex x, let d_A(x),d_B(x),d_C(x) count its exterior neighbors in the three parts. Each root label p occurs on exactly 2−[x has a label on the axis of p] exterior neighbors of x. This follows by counting common neighbors of x and p and subtracting the possible mate of p. For x in A the eight B-labels therefore contribute 16 incidences, giving 2d_B+d_C=16, while d_A+d_B+d_C=12. Thus d_B=d_A+4. For y in B, count the six A-labels to get 2d_A+d_C=12, hence d_B=d_A. Counting the A–B edges from both sides yields

    e(B) = e(A) + 24.

Also Δ(A)≤4 because the six labels on A contribute only eight endpoint incidences for x in A. Summing d_A+d_B or choosing complements does not require graph automorphisms.

## Existence of a sparse choice

Let e_i count exterior edges whose endpoint labels jointly use i axes. At each vertex x the four root labels on its two axes supply four endpoint incidences among its twelve exterior neighbors. Each edge of type 2 contributes four to the total over x; one of type 3 contributes two. Thus 2e_2+e_3=168. In the sum of e(A) over the 35 three-axis choices each edge of type 2 occurs five times, and each edge of type 3 once:

    Σ e(A) = 168 + 3e_2.

We use the rooted nine-point patch lemma and the thirteen-grid bound from the [nine-point density proof](https://github.com/Cryptokraken974/open-math-agents/blob/962196aefd1543c86b9841b8de640ff811f52e1b/research/conway99/single-claw/nine-vertex/dense-nine.md) and the [prior rook-grid board note](https://lefttosolve.com/api/desk/board?problem=Conway99Graph.conway99Graph&since=144279). A cell has 0,1,2 or 4 internal edges. It has 4 exactly when its two axes extend to an induced 3×3 rook graph through the root. The rooted patch has 14+e(cell) edges, and the cited lemma excludes 17 and characterizes equality at 18.

At most thirteen of the 21 cells can give a grid through r. Hence e_2≤13·4+8·2=68; some A has at most floor(372/35)=10 edges and its B at most 34. At a root on no grid, e_2≤42, hence some A has at most floor(294/35)=8 edges and its B at most 32. In particular this applies to a graph containing no induced 3×3 rook graph. In the other branch one can instead choose a grid: the ninety remaining vertices each have exactly one grid neighbor. Two grid points already have their required one or two common neighbors in the grid, and its nine points emit ninety edges in total.

## A finite list of initial shapes

Generate every unlabeled 12-vertex simple graph with zero to ten edges (6,370 graphs, including isolates). For the grid-free branch stop at eight edges. For each graph H require maximum degree four. Assign its vertices bijectively to the twelve unordered nonmate pairs on six labels, with the three axes given by consecutive pairs 01,23,45. Impose the following necessary conditions.

* For each distinct x,y require adjacency(x,y)+|N_H(x)∩N_H(y)|+|label(x)∩label(y)|≤2. The last term counts common root-neighbors.
* At each x and p, the number of neighbors labeled by p is bounded by the root quota above.
* Each cell obeys its allowed edge counts, with four excluded in the grid-free branch.

By transitivity of label permutations the first assigned vertex may always take the first label pair. Exhaustive backtracking leaves 3,835 shapes generally and **591** in the grid-free branch. Every hypothetical graph has a suitable start in the relevant list. These are unlabeled shapes of a twelve-point seed; the saved label permutations demonstrate a valid assignment for the local checks. When trying to extend a shape all admissible labelings must be considered. The figures do not count full graphs or independently solvable cases. The two bounds from this note and the 1,715-row bound in the companion note use separate choices of roots and should not automatically be imposed at the same root.

## Replay

From this directory, with Python 3 and a C++17 compiler:

    c++ -O3 -std=c++17 filter.cpp -o /tmp/conway-sparse-filter
    /tmp/conway-sparse-filter all.g6 /tmp/conway-shapes > /tmp/conway-counts
    /tmp/conway-sparse-filter all.g6 /tmp/conway-gridfree-shapes gridfree > /tmp/conway-gridfree-counts
    cmp /tmp/conway-shapes hits.txt
    cmp /tmp/conway-gridfree-shapes nogrid.g6map
    python3 check.py
    python3 control.py

all.g6 was generated with nauty 2.8.9, using geng -q 12 0:10. check.py independently computes the input counts by edge number using Burnside's lemma on the induced symmetric-group action on 66 pairs and verifies each supplied labeled certificate. control.py checks the incidence and complementary-patch identities on every triple of axes at one root of the 243-point ternary graph, using the corresponding degree-22 formula. These are mathematical and computational checks.
