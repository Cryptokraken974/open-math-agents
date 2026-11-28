# Eigenfunction support and small switches in a Conway graph

Let A be the adjacency matrix of a strongly regular (99,14,1,2) graph. Its eigenvalues off the constants are 3 and −4, since A²+A=12I+2J.

## Minimum support at −4

Every nonzero −4 eigenfunction has at least 14 nonzero coordinates. Equality occurs precisely when its support induces the bipartite incidence graph of a symmetric 2-(7,4,2) design (the complement of the Fano plane). On that support the function is constant with opposite signs on the two sides.

To see this, separate positive and negative coordinates of the eigenfunction. Let M be the zero-one incidence matrix of edges between those two sets. If a,b are the absolute values on each side, M b ≥ 4a and Mᵀ a ≥ 4b because same-sign neighbors contribute with the opposite sign. Thus some connected component of the bipartite graph has spectral radius r≥4. Write p≤q for its part sizes and use M for its adjacency across those parts. Both pairs of rows and pairs of columns have scalar product at most two.

For p+q≤14 and p≤3, the row sums of MMᵀ are at most q+2(p−1)≤15, whereas r²≥16. For p=4,5,6 put G=MMᵀ. Its eigenvalues are nonnegative and the largest is ≥16. Hence tr(G²−G)≥240−(p−1)/4. The exact expansion gives

    tr(G²−G) = Σ_i d_i(d_i−1) + Σ_{i≠j} G_ij² ≤ 2q(q−1)+4p(p−1),

where the first bound counts common neighbors of distinct columns. For p=4,5,6 these upper bounds are at most 228,224,232, respectively, under q≤14−p. This is impossible. Thus p=q=7, and all the original support is on this component.

Take positive singular vectors α,β with Mβ=rα and Mᵀα=rβ. Summing the entries of MMᵀα and using the off-diagonal cap gives

    (r²−12) Σα ≤ r Σβ,    (r²−12) Σβ ≤ r Σα.

With r≥4 this forces r=4 and equality on both sides. Since all weights are positive, every two rows and every two columns have exactly two common neighbors. If row i has degree d_i and column j has degree e_j, (MMᵀ)M=M(MᵀM) now gives (2−M_ij)(e_j−d_i)=0 for every pair i,j. All degrees are equal and must be four. For the original eigenfunction the cross-neighbor inequalities are equalities by positivity of the Perron vector. This excludes same-sign edges and the absolute values are constant. Conversely the indicated induced bipartite graph has smallest eigenvalue −4, equal to the least eigenvalue of A. Extending its alternating constant eigenvector by zeros attains the full Rayleigh minimum, hence is an eigenvector of A.

An outside vertex therefore sees equally many points of each sign, and may see at most one of either sign because all same-sign pairs already have two common neighbors within the support. There are 70 vertices seeing one of each and 15 vertices seeing no support vertex. Each of the latter has exactly two common neighbors with each of the 14 support vertices. This uses all fourteen of its edges, which consequently go to the 70 active vertices. The set of 15 is independent. Its incidences with the 70 vertices give a simple 2-(15,3,2) design: each of its pairs has two common neighbors, the 70 block sizes have mean three, and their squared deviations vanish by the pair count. A repeated triple would violate the common-neighbor cap.

## Changes on a fixed labeling

For distinct solutions A,A' write D=A'−A and S for the vertices incident to the changed edges. D1=0 and AD+DA'=−D. The subspace W=im D is supported on S, invariant under A and A', and D is invertible on W. Hence A' restricted to W is similar to −I−A restricted to W. Trace D=0, and D is zero on W-perp, so the two eigenvalues 3 and −4 each appear on W with the same positive multiplicity. In particular rank D is even. No S of size ≤14 is possible: it would have to contain a full 14-point −4 support, whose induced bipartite graph has eigenvalues 4,−4,√2,−√2 and no 3.

If rank D=2, write D=uvᵀ+vuᵀ using its two nonzero opposite eigenvalues. The zero diagonal forces u and v to have disjoint supports U,V. On U×V every entry is a nonzero product of absolute value one, so rescale u,v to signed indicator vectors. Both sum to zero since D1=0. Let U have p vertices of each sign and V have q of each. The deleted edges include a complete bipartite graph on p and q vertices, as do the additions. If both sizes are ≥2, the common-neighbor caps force p=q=2; then |S|=8, already ruled out. Otherwise p=1 after interchanging the two sides. For every w outside S, the equation AD+DA'=−D at w and a point in V gives (Au)_w=0. Thus w has identical adjacencies to the two points of U. On V their adjacencies are complementary and are swapped. All other entries are untouched, so A' is precisely A with those two vertex labels transposed. For any two vertices of a Conway graph, if their adjacency is δ then they have 2−δ common neighbors; there are 14−δ−(2−δ)=12 exclusive neighbors on each side after excluding the two vertices themselves. Consequently |S|=26, with 24 undirected edges deleted and 24 inserted. Conversely every transposition yields such a rank-two difference.

In particular |S|≥16 always. The only remaining case is |S|=15 and rank D≥4. There are two independent −4 eigenfunctions on S, so a nonzero linear combination vanishes at a chosen point of S. The support lemma then gives an induced fourteen-point biplane. The remaining vertex touches at most two biplane vertices. The matrix induced on S is the bipartite incidence graph plus one isolated point, perturbed by a star of operator norm at most √2. Its second largest eigenvalue is at most √2+√2<3 by Weyl's inequality. But the matrix induced on S has a −4 eigenvector (hence largest eigenvalue at least 4 since it is nonnegative), and also a 3 eigenvector inherited from W. This is a contradiction.
