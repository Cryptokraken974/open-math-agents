# An eight-vertex determining seed for boundary completion

Suppose that G is strongly regular with parameters (99,14,1,2), and take an induced square with cyclically indexed corners a0,a1,a2,a3. Such squares exist at each root: choose two nonadjacent neighbors there (the neighborhood induces a perfect matching). These have two common neighbors. The second cannot be another neighbor of the root since its neighborhood is a matching. Write ti for the unique common neighbor of ai and a(i+1). The eight corners and tips form the seed Q. Let D consist of points outside Q that have no neighbor in Q.

**Theorem.** Let h count the adjacent pairs of opposite tips, so 0≤h≤2. Then |D|≤19−3h. With the complete labeled adjacency data on all pairs having at least one endpoint outside D, there is at most one completion on D. A boundary-only algorithm either recovers that completion or rejects the proposed boundary. This is a result about the unspecified internal edges of D. The seed's eight rows alone do not give the whole boundary or a solution.

## Counting the hidden points

Adjacent corners have exactly their tip as common neighbor, and opposite corners already have both other corners. Each tip meets exactly the two corresponding corners. These facts give eight distinct seed points. Consecutive tips are nonadjacent: in the common corner's neighborhood each is already matched to the other corner on its own side. Thus the only tip-tip edges are the h opposite ones.

Every corner sends ten edges out of Q, and no outside vertex can see two corners. Thus 40 of the 91 outside vertices are near a corner and the other 51 are far. For a tip and one of its incident corners, their unique common neighbor is the other incident corner. For a nonincident corner, one common neighbor of the tip and corner is already the intermediate corner. Among tip neighbors inside Q, the opposite tip provides the second common neighbor precisely when the opposite tips are joined. If they are not joined, the second must be an outside point near that corner. Summing over the eight nonincident corner-tip pairs, there are 8−4h near-point/tip incidences. All tips together send 4·12−2h incidences out of Q, leaving 40+2h among far points.

The four consecutive pairs of tips have one common corner each and need one more common neighbor, outside Q. Two opposite tips have no common seed vertex and need 2 minus their adjacency indicator outside. Hence the number of pairs of tip incidences on the same outside point, counted with multiplicity, is 8−h. For a far point with t tip neighbors, its contribution to the incidence excess over one contact is max(t−1,0)≤t(t−1)/2. At least (40+2h)−(8−h)=32+3h far points touch a tip. Subtraction from 51 gives the asserted bound on |D|.

For an arbitrary (v,k,1,2) graph with such a square the corresponding numbers are 4(k−4) near points, 4k−16+2h far-point/tip incidences, and the same 8−h outside tip-pair collisions. This gives |D|≤v−8k+32−3h.

## Every nonempty induced subgraph of D has a point of degree at most four

Let S⊆D have s≥1 points and induced average degree d. Write A for the adjacency matrix of G and J for the all-ones matrix. The graph equations are A1=14·1 and A²=12I−A+2J. On the orthogonal complement of the constant vector, the eigenvalues of A are among 3 and −4. Centering the indicator of S gives d≤3+11s/99=3+s/9. If the minimum degree were at least five, we would have s=18 or 19 and 5≤d≤3+s/9.

The squared norm of (A−3I)1_S, divided by s, equals 21+2s−7d. All eight seed coordinates vanish. Inside S the mean of the vector equals d−3. Outside S its coordinates sum to s(14−d) and at most 91−s can be nonzero. Cauchy–Schwarz therefore gives

    21+2s−7d ≥ (d−3)² + s(14−d)²/(91−s).

For s=18 one has d=5, and the right side is 4+18·81/73>22. For s=19 one has 5≤d≤46/9, and the right side is at least 4+19·(80/9)²/72>24, whereas the left side is at most 24. This excludes minimum degree five throughout.

## Small subsets have distinct outside signatures

For any set R of at most 19 points in a genuine G, let B be the adjacency matrix from the rest of G to R. For each fixed k≤4 the column sums over different k-element subsets of R are different. In fact, suppose two such subsets give the same column sum and cancel their common elements to leave disjoint P,N of size j, 1≤j≤4. Each outside point sees the same number l of points of P and of N. The sum of outside degrees of points in P∪N is at most twice the sum of outside common-neighbor counts over the j² cross-pairs, because 2l≤2l². Writing c_R(i,j) for common neighbors within R, the sum of internal degrees into R of these 2j points is consequently at least

    28j−4j² + 2 Σ_cross c_R(i,j).

The union of their internal neighborhoods contains at least their total sizes minus the sum of every pairwise intersection. Intersections within each sign together cost at most 4·binom(j,2), since any pair has at most two common neighbors. Keeping the remaining nonnegative cross term gives

    |R| ≥ 28j−4j²−4·binom(j,2) = 6j(5−j) ≥ 24,

a contradiction. This signature property holds for sets R unrelated to the seed as well.

## Boundary-only algorithm

Maintain R⊆D with only pairs inside R unspecified. Every vertex v of R has known residual degree k_v=14−|N(v) outside R|. If some degree is invalid, reject. Choose v with minimum residual degree k. If k>4, reject by the induced-subgraph bound. For each u outside R the unknown neighbor set L of v in R must satisfy

    |N(u) intersect L| = 2−A_uv−|N(u) intersect N(v) outside R|.

Every term on the right is known. Compare this demand vector with outside column sums for all k-subsets of R minus v. If there is no match, reject. If two subsets match, the signature lemma rules out any completion of this boundary. Otherwise fill in the row of v and remove it from R, retaining its specified adjacencies. The largest step has at most binom(18,4)=3,060 subsets. Finally verify every degree and every common-neighbor count on the full graph. This algorithm is complete on boundaries of the stated kind and returns at most one graph.

## Controls and scope

Run `python3 control.py`. The script constructs and independently checks all degrees and common-neighbor counts in the nine-vertex rook graph and a 243-vertex ternary graph of parameters (243,22,1,2). It verifies the seed counts in both. For the chosen square in the 243-point graph, 90 points avoid the seed; the 19-point theorem is specific to the 99-point parameters. The test hides all pairs on a selected 19-point subset of those 90, gives the decoder the other adjacencies, and verifies every recovered edge and the full graph. Finally, exact rational arithmetic checks the two inequalities for every size and integral edge count with minimum-degree-five-compatible average. These are written arguments with numerical controls. No Conway graph or nonexistence proof is claimed.
