# A 79-vertex input with deterministic reconstruction

There is a Conway graph if and only if there is a simple input graph on 79 vertices for which the following polynomial-time procedure succeeds. At each step choose any known vertex x of current degree 13. Introduce its unique missing neighbor y. Join y to x. For every other known vertex w, set adjacency(y,w) to 2−adjacency(x,w)−number of known common neighbors of x and w. Reject if the result is outside {0,1}. Stop with failure if no pivot remains. At 99 vertices verify all pair counts directly.

Sufficiency follows by verification. To prove necessity we exhibit a removable set of at least 20 vertices in any Conway graph. Give the vertices a uniform random linear order. Mark y when y is the *latest* member of the closed neighborhood N[x] of at least one neighbor x. Initially retain all unmarked vertices. Each marked y has a witness x that occurs earlier. In increasing order of the marked vertices, x and all of its neighbors except y are already known when it is y’s turn. The common-neighbor equation then uniquely forces the described row. The usual monotonicity of this vertex-forcing rule guarantees the same closure in any order. We may mark fewer than all eligible vertices to start with exactly 79 retained vertices.

For one y, its fourteen neighbors form seven mate pairs. An exterior vertex is uniquely identified by two nonmate neighbors of y. For neighbor x, the set N[x] excluding y therefore consists of x and its mate, and the twelve exterior pairs through x. Among j selected witnesses, say q complete mate pairs occur. The union of their sets has 14j−binom(j,2)−q elements. There are binom(7,q)binom(7−q,j−2q)2^(j−2q) choices. The probability of y occurring after every member of that union is one divided by its size plus one. Inclusion-exclusion gives the expected total number of marked vertices as

    898417354501307048866933 / 45586407197340928261980 = 19.70800968…

The number marked is an integer, so at least one ordering gives twenty. The existence of a 79-point input and deterministic decoding follow. This is an existence bound on the seed size; it supplies no 79-point witness. The seed can span many fewer edges than a complete Conway graph. No symmetry constraint is placed on the completed graph.

## Related 44-anchor clique formulation

If one is prepared to search for a compatible set of 55 additional vertices rather than force successive rows, 44 arbitrary anchors suffice. Choose a simple anchor graph L on 44 vertices with K=27I−9A_L+J positive definite. For each vector b in {−8,1}⁴⁴ keep it if bᵀK⁻¹b=28. Join b,c exactly when bᵀK⁻¹c belongs to {−8,1}. A 55-clique yields the remaining Gram vectors, uniquely determined in the span of the anchors, and hence a complete Conway graph. Every solution permits some 44 anchors.

Indeed n vectors in R⁴⁴ with squared norm 28 and mutual inner products −8 or 1 have n≤99. If m unordered pairs have inner product −8, positivity of the sum vector's norm gives 18m≤n(n+27). The trace bound for a positive semidefinite Gram matrix of rank at most 44 gives

    (28n)² ≤ 44(n(n+783)+126m) ≤ 44n(972+8n).

This implies n≤99. Equality forces a centered Gram matrix with its nonzero eigenvalues all 63. Writing it as 27I+J−9A gives the Conway quadratic identity and regularity. Conversely the Gram construction of a true Conway graph has rank 44 by its spectrum. This is the star-complement method expressed as a two-distance-set search.
