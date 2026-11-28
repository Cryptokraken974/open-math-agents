# A smaller starting set for the 60-vertex reconstruction

Every putative Conway graph has a choice of central triangle and labeled far vertex whose eight far neighbors realize one of the **1,715** entries in selected.txt. The entries are zero-based line indices in first-rows.txt, the previous census of 17,792 row orbits. Different entries need not be inequivalent under further operations. This is a sufficient search cover. An unlisted row can still occur elsewhere in a solution.

## Changing the central triangle

Fix nonadjacent vertices r and x of a graph with parameters (99,14,1,2). They have two nonadjacent common neighbors a,b. The fourteen neighbors of r induce a perfect matching M. Its other vertices lie at distance two and are naturally the 84 nonmate pairs of these labels: such a pair has the root as a common neighbor, the matching rules preclude further common points among the root neighbors, and the second common point gives its exterior label. The point x has pair {a,b}.

Consider the twelve neighbors of x outside the root neighborhood. Their label pairs are the edges of a simple 14-vertex graph L. At a label p its degree is 2−[p or its mate belongs to {a,b}]. Indeed p and x share 2−[p belongs to {a,b}] neighbors in the full graph, and exactly the mate contribution can lie within the root neighborhood. Thus L has four marked degree-one labels a,a′,b,b′ and ten degree-two labels. It excludes all mate edges and the distinguished edge {a,b}, since that would be x itself.

For each of the five mate pairs c,c′ disjoint from those four labels take r,c,c′ as central triangle. The point x is far, and its eight far neighbors are exactly the eight L-edges avoiding c,c′. The other four meet the deleted labels. Conversely, from a possible row on twelve labels, compute the four remaining endpoint incidences by subtracting observed degrees from the prescribed ones. Split them into two unordered pairs with distinct members in each, then add the two new labels to those pairs. This enumerates all possible L with that choice of central triangle. Exchanging the two new labels identifies the two orders of the split. Even the case of two identical residual pairs is included.

## An exact global average

For each root r, call a pair of exterior vertices a flip pair when its labels are {p,c} and {p,c′}, for c,c′ mates. There are 14·6=84 such unordered pairs. Write q_r for the number of these pairs that are adjacent in the full graph and h(r,x) for the number of them incident to x as adjacent flip pairs. Then Σ_x h(r,x)=2q_r. The only possible flip neighbors of x are {a,b′} and {a′,b}. These edges are exactly the potential adjacencies between opposite triangle tips around the square r,a,x,b. For instance the common neighbor of a and x is some point of L with label containing a. It is also adjacent to b′, the unique common neighbor of r and b, precisely when its exterior label is {a,b′}. This proves h(r,x)=h(x,r).

Let τ_r(x) be the total number of length-two paths of L whose endpoints are mates. A flip pair always has its shared root label p as a common neighbor. If adjacent it has no further common neighbor; if nonadjacent it has exactly one further common neighbor, necessarily exterior since the two exterior labels share only p. Counting all such exterior witnesses x yields Σ_x τ_r(x)=84−q_r. Since every root has 84 nonneighbors, the mean over unordered nonedges {r,x} of

    τ_r(x) + τ_x(r) + h(r,x)

is exactly two. In particular there is an unordered nonedge of weight at least two.

## Exchanging its endpoints

Remove the two common vertices a,b and consider just the bipartite edges between N(r) minus {a,b} and N(x) minus {a,b}. This is a graph with twelve vertices per side, two degree-one endpoints on each side and all other degrees two. On the root side the endpoints are a′ and b′. On the point side they are the two L-edges meeting a or b. Deleting a,b in the incidence graph of L gives this graph explicitly. Swapping r,x exchanges its two sides.

If the two paths each connect endpoints in the same side, we may choose the direction making the root-side path no longer than the point-side path whenever no other inequality has already broken the tie. For the special nonedge of weight at least two the following tests retain at least one direction.

* When h=0, retain τ≥2 unconditionally. Also retain τ=1 if the two paths join opposite sides or the root-side path is no longer than the other. If neither endpoint has τ≥2, both must have τ=1, giving this choice of direction.
* When h=1, retain τ≥1. At least one of the endpoints qualifies.
* When h=2, retain τ≥1 unconditionally and retain τ=0 in the shorter-side direction, allowing opposite-side paths. If neither endpoint has positive τ, either is allowed before choosing the path direction.

For each retained L, form the set of its first-row orbit indices over the five possible deletions of a mate pair. Exhaustive generation from all 17,792 representatives gives 39,740 lifts before these tests and 4,653 distinct chart sets after them. The latter partition by their sizes 1,2,3,4,5 with counts 3,24,262,280,4,084. The supplied selection hits them all. No claim about minimum possible cover size is required.

## A second proof check and a limit of first-row testing

The independent verifier does not canonicalize a projected eight-edge row or call the cover generator. It closes just the 1,715 supplied representatives under generators of the group fixing {a,b}, obtaining exactly 1,163,415 labeled rows. It generates all possible two-label attachments by a separate four-incidence split. It tests each of their five deletions against that explicit lookup set. Of the 39,740 lifts, 24,147 admit a selected projection directly. The other 15,593 have 54 unpaired core signatures. Each signature records h, the path lengths and cycle sizes when the two paths have same-side endpoints, and otherwise only h. For each signature the verifier records the largest τ of an uncovered lift. Reversing the signature exchanges its path lengths. If it and its reversal both occur, the sum of their maximum τ values plus h is strictly below two. Therefore no qualifying unordered nonedge can miss the supplied set in both directions.

The same checker constructs a 28-vertex local model for every lift. The vertices are r, x and the union of their complete neighborhoods. Start with L's label incidence and the root matching. The two neighbors of x labeled at a or b are already matched in N(x) to a and b respectively. Of the other ten L-edges, each is disjoint from at least seven others because L has maximum degree two. There is a perfect matching pairing disjoint L-edges: their disjointness graph has order ten and minimum degree at least seven, so any maximal matching leaving two uncovered vertices can be augmented (otherwise the degrees of the two sum to at most eight). Add these five edges. The program directly checks all degree/common-neighbor requirements involving r or x and all pair upper bounds within each 28-vertex local model. Thus testing those two complete neighborhoods alone cannot prove any individual old first-row orbit impossible.

The standard partial Gram test also passes on these models. After eliminating the fourteen root labels as in the preceding spectral reduction, its twelve-point exterior block is proportional to 24I−8M_X−U(3I+M)Uᵀ+2J, where M_X is the five-edge exterior matching and U the twelve-by-fourteen incidence of L. Including x in the exterior span is redundant: in the full Gram formulation the vector of x equals minus one fourth of the sum of its fourteen neighbor vectors, whose full rows at these 28 points satisfy the required counts. The norms are ||M_X||≤1, ||3I+M||≤4 and ||U||≤2 since U has row sums two and column sums at most two. The block is positive semidefinite. The 28 points also fit under the full rank cap 44. These conclusions concern only this local model.

## Replay

first-rows.txt is the previous first-row census. All row numbers in selected.txt are zero-based. Both programs require a C++17 compiler.

    c++ -std=c++17 -O3 verify.cpp -o /tmp/conway-cover-check
    /tmp/conway-cover-check first-rows.txt selected.txt
    c++ -std=c++17 -O3 generate.cpp -o /tmp/conway-cover-charts
    /tmp/conway-cover-charts first-rows.txt /tmp/conway-charts.txt weighted

The independently checked selection is enough to reproduce the result. To inspect the 4,653 generated chart sets directly, check that each line of /tmp/conway-charts.txt has a nonempty intersection with selected.txt. These are finite exact checks accompanying a written counting and rerooting proof. No formal Lean result or full Conway witness is claimed.
