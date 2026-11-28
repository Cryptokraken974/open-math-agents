# Every root has a seven-plus-seven independent set

In any (99,14,1,2) graph, fix any vertex r. Among its 14 near vertices the seven mate edges form a perfect matching. Regard all 84 exterior vertices as the nonmate unordered pairs of near labels; a pair is exactly the two near neighbors of that exterior vertex. The exterior H is twelve-regular.

Independently choose one end of every mate edge to get a seven-set S. It is independent. The exterior vertices avoiding S form a set T of exactly 21 (the pairs of unchosen labels from distinct axes). All of T may be added without creating an edge to S. We show some T has an independent seven-subset.

Among the 504 exterior edges, precisely 84 join exterior labels sharing a near label. For each of the 14 labels its twelve incident points have exactly one neighbor each in that star, by the one-common-neighbor condition with that near label. For any exterior x=ij, exactly one H-neighbor contains the mate of i: the nonadjacent pair x and mate(i) requires two common neighbors, and i is the only near common neighbor. Similarly exactly one H-neighbor contains mate(j).

Call an axis clash an occurrence of a near label at one edge endpoint and its mate at the other. Let a be the number of label-overlapping edges with a clash; let b and c be the counts of disjoint-label edges with one and two clashes respectively. Summing over all x counts twice per clash, so a+b+2c=84. In particular c≤42. An edge with a clash never enters T. For all other edges the inclusion probability is 1/8 for shared-label edges and 1/16 for disjoint-label edges. Hence

    E e(H[T]) = (84−a)/8 +(420−b−c)/16 = (504−a+c)/16 ≤ 546/16 < 35.

Choose a T with at most 34 edges. It is diamond-free since every adjacent pair in the full graph has just one common neighbor. The following finite extremal bound shows it has independence number at least seven.

**Extremal bound.** Every diamond-free graph X on 21 vertices with independence number at most six has at least 35 edges. Here diamond-free means no K4 minus an edge as a subgraph, so all neighborhoods induce matchings plus isolated vertices.

The integer recurrence in independent-set-bound.py proves the bound. Write L(n,a) for a lower bound for e(X) if |X|=n and α(X)≤a, using infinity for impossibility. Start with 0 for n≤a and impossibility for nonempty n when a=0 or n>3 when a=1. For a proposed edge count m use Turán's bound from the complement, and consider each possible minimum degree d. Every vertex of degree j obeys d≤j≤2a, since its neighborhood contains an independent set of size at least ceil(j/2). At most floor(j/2) edges lie in that neighborhood. The graph remaining after deleting its closed neighborhood has n−j−1 vertices and independence at most a−1. This forces

    L(n−j−1,a−1)+jd−floor(j/2) ≤ m.

Write n_j for the number of vertices of degree j. Require a vertex at the chosen minimum d, sum n_j=n and sum j n_j=2m. Summing the remaining-edge bounds over every vertex also forces

    Σ_j n_j [L(n−j−1,a−1)+j²−floor(j/2)] ≤ n m.

Indeed each edge uv survives outside the closed neighborhood of exactly n−d_u−d_v+|N(u)∩N(v)| vertices. The sum of the common-neighbor contributions over edges equals three times the triangle count, which is at most Σ_v floor(d_v/2). The code finds the minimum left side by dynamic programming over degree sums and takes the least m surviving necessary conditions. It reports L(21,6)=35. This is a lower bound; sharpness is not required.

Together these give an independent set of size fourteen, consisting of seven near points and seven exterior points, for every choice of root. The graph-completion theorem in mixed-counts.md therefore applies unconditionally to some partition with fourteen independent vertices and 85 outside vertices.
