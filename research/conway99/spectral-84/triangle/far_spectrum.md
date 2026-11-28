# The far graph of a Conway triangle cannot be a Cayley graph

Let T be any triangle in a hypothetical (99,14,1,2) graph, N the cubic graph
on its 36 near vertices and D the degree-eight graph on its 60 far vertices.
Let B be the 36-by-60 near-to-far incidence matrix and U the three-by-36
color-indicator matrix. A near point has one near neighbor in each of the
three near colors. Each far vertex has two near neighbors in each color.
All arguments below allow arbitrary incidences with the rest of the graph.

## Spectrum

The strongly regular quadratic identity A²+A=12I+2J gives
BBᵀ=12I+2J−N²−N−UᵀU, BᵀB=12I+2J−D²−D, and
NB+BD+B=2J. The near color contrasts form a two-dimensional subspace,
annihilated by N and Bᵀ. If N has c connected components, its cubic
eigenvalue 3 has multiplicity c. On the orthogonal complement of the
three color indicators, BBᵀ equals (3I−N)(4I+N), which has kernel
precisely the component contrasts (N has no eigenvalue −4).
Indeed each component has the same number from each color because each
cross-color edge set is a matching covering the component. Thus B has rank
35−c. On the constants D acts by eight. Each of the remaining 34−c
image modes Bᵀv has D eigenvalue −1−β where Nv=βv. Off the all-ones vector
in ker B, D has eigenvalues 3 or −4 as follows from BᵀB.
The unmapped β values are c copies of 3 and two copies of 0, so the sum
of the 34−c mapped β values is −3c. Trace D gives 3 of multiplicity 18
and −4 of multiplicity 7+c from ker B. None of the mapped values is 3
or −4. Therefore D is connected, its second eigenvalue is exactly 3 and
its multiplicity is exactly 18. Equivalently,
(t+1)² χ_D(t)=(t−8)(t−3)^18(t+4)^7 χ_N(−1−t).

## Triangles of a transitive far graph

The triangles internal to N are disjoint and tricolored. If there are p
such triangles then 0≤p≤12. Each of the 36 cross-color near edges that is
not in one of those triangles meets a unique far vertex in its triangle.
The 18 same-color mate edges already use their central triangle vertex.
If a far vertex v sees a edges among its six near neighbors, its neighborhood
perfect matching leaves precisely 1+a pairs of its eight far neighbors
matched to each other. Summing over far vertices gives 3 times the number
of internal D triangles as 60+(36−3p), so D has 32−p triangles.
Vertex-transitivity forces this between-20-and-32 number to be divisible
by 20. Thus p=12, and every far vertex lies in exactly one far triangle.

## Case of a normal triangle subgroup

In an undirected Cayley realization of D on a group G, its 20 disjoint
triangles are a left-translation-invariant partition. The triangle K through
the identity is a subgroup of order 3: translation by any k in K sends K
to the triangle containing k, hence to K. If K is normal, the remaining six
neighbors of the identity belong to six distinct nontrivial cosets, since
two in the same coset would form a second triangle through the identity.
The cosets therefore give an equitable partition with quotient matrix
2I+Q, where Q is the adjacency matrix of a connected simple 6-regular graph
on 20 vertices. This assertion uses normality: right multiplication by a
connection element maps a whole coset to a fixed coset. All nonprincipal
eigenvalues of Q are at most 1. Write f(t)=(t−1)(t+4)². The eigenvalue
bound gives tr f(Q)≤f(6)=500, whereas the trace formula gives
tr f(Q)=tr Q³+7·120−16·20≥520, a contradiction.

## Remaining groups and exact census

There are 13 group types of order 60. Apart from A5 and C5×A4 all have
a normal Sylow 3-subgroup; see the GroupNames order-60 list. In the last
two cases conjugacy of Sylow subgroups lets one fix a representative K.
Enumerate all inverse-closed sets S consisting of K minus the identity and
six further nonidentity elements. For g≠identity count factorizations
g=s·t with s,t∈S, which is precisely its common-neighbor count with the
identity. The two elements of K in S must have count one, all other
elements of S zero, and all other nonidentity elements at most two.

For A5 there are 57,050 connection sets, 12,532 satisfying the triangle
test, and 1,876 satisfying both conditions. Of these, 123 have nullity of
D−3I at least 18 modulo 2; three of those do modulo 61. For each of
these three, exact integer characteristic polynomial calculation by Newton
identities gives eigenvalue 3 multiplicity 19 and −4 multiplicity zero.
For C5×A4 there are 3,978 candidates, 1,275 satisfying the triangle test,
222 satisfying both, and none passing the mod-2 nullity bound.
Integer nullity cannot exceed its reduction prime by prime. The provided
census uses only standard-library Python and a permutation group model.

This excludes a regular group action on D alone at every triangle.
The existence of a Conway graph remains open.
