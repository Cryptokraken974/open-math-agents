# A 504-edge packing problem on the 84 outer vertices

Let F be the complete graph on fourteen labels with one perfect matching deleted. Write i' for the mate of i. Its 84 edges are the vertices of a new simple graph H. For distinct edges x,y of F, require

    codeg_H(x,y) + 1_{xy in H} + |x intersect y| <= 2.                    (1)

The following are equivalent.

1. A strongly regular graph with parameters (99,14,1,2) exists.
2. Some H satisfying (1) has 504 edges.

Every 504-edge H reconstructs a Conway graph on the fixed labeled set, by adjoining the fourteen original labels and a root. The root is adjacent to all fourteen labels, the labels induce the specified matching, and x is adjacent to its two endpoints. Thus every completion edge outside H is prescribed. A proof of nonexistence can equivalently establish that any H satisfying (1) has at most 503 edges. Existence in either formulation remains open here.

## From a Conway graph to H

Fix a vertex. Its fourteen neighbors form a perfect matching since each incident edge lies in exactly one triangle. Each of the 84 other vertices has two neighbors among the fourteen. Their pair cannot be matched: a matched pair already has its unique common neighbor at the root. Each unmatched pair has exactly two common neighbors, one the root. The other cannot be inside the root neighborhood, since that induces a matching, and is the unique corresponding outer vertex. This identifies the outer vertices with E(F). Their graph has degree 12 and hence 504 edges. Common neighbors of two outer vertices are either outer vertices or the members of their intersection as edges of F. This proves (1), with equality.

## Saturation on the outer vertices

Let K denote the adjacency matrix of H and U the 84 by 14 unsigned edge-versus-vertex incidence matrix of F. Summing (1) over unordered pairs accounts for each H-wedge once. All degrees d_x in H sum to 1008. Thus

    sum_x binom(d_x,2) >= 84 binom(12,2) = 5544.

Meanwhile, there are 84 choose 2 = 3486 pairs. Each of the fourteen labels lies on twelve F-edges. Their 14 binom(12,2) pairwise incidences and the 504 edges of H leave exactly

    2 binom(84,2) - 14 binom(12,2) - 504 = 5544

for the sum of codegrees. Equality throughout forces all degrees to be 12 and every pair constraint to be tight. Writing J for the all-ones matrix of the indicated size, including the diagonal gives

    K^2 + K = 12 I + 2 J - U U^T.                                         (2)

In particular K commutes with U U^T, since it commutes with J by regularity.

## The missing mixed equations are forced

Write M for the 14 by 14 permutation matrix swapping mates. Directly counting F-edges gives

    G = U^T U = 11 I + J - M.

It is positive definite. On constants it has eigenvalue 24, on mate differences 12, and on mate-symmetric vectors perpendicular to constants 10. Hence U has full column rank. The column spaces of U and U U^T coincide and K preserves this space. There is a unique matrix C such that KU = UC. Commuting K with U U^T on the columns U shows CG = GC. Symmetry of K gives GC = C^T G. Hence C is symmetric. Since U times the constant vector is twice the constant vector and K has row sum 12, C has row sum 12 too. It commutes with J and therefore with M. Applying (2) to the columns U, using J_84 U = 6 U J_14, gives

    C^2 + C = 12 I + 12 J - G.                                           (3)

Index the seven mate pairs by i and their individual labels by i+ and i-. On the subspaces of vectors constant and opposite on each mate pair the representing 7 by 7 matrices of C are respectively

    S_ij = C_(i+,j+) + C_(i+,j-),   T_ij = C_(i+,j+) - C_(i+,j-).

Both are symmetric. By (3), T has eigenvalues in {0,-1}. On the sum-zero subspace of the seven pair sums S has eigenvalues in {1,-2}; on constants it is 12. In particular E = S - 2 J_7 + 2 I_7 is three times an orthogonal projection with E 1 = 0.

For every fixed column of C and all different nonmate labels p,q, the sum C_pj+C_qj is integral (it is an entry of KU). Any two labels have a common F-neighbor, so all entries of this column differ by integers. A nonmate pair shows that their common fractional part is 0 or 1/2. By symmetry this same fractional part alpha applies to the whole matrix. Consequently S, T and E are integral.

The integral matrix -T is an orthogonal projection. Its diagonal entries are 0 or 1 and equal the sums of squared entries in their rows. Thus T is diagonal. If e = E_ii, positive semidefiniteness and E^2 = 3E show that the sum of the squared off-diagonal entries in this row is 3e - e^2 <= 2, since e is integral and belongs to [0,3]. For i != j, T_ij=0 yields E_ij = 2 C_(i+,j+) - 2. This is even when alpha=0 and odd otherwise. Six odd entries in each row are impossible, so alpha=0. Every off-diagonal entry of E is now even, and their squares sum to at most two per row. Thus E is diagonal. Its zero row sums imply E=0. Now S_ii=0, and T_ii has the same parity as S_ii because C is integral. The only even value allowed for T_ii is zero. We have proved

    C = J_14 - I_14 - M,   KU = U(J_14 - I_14 - M).                        (4)

To complete the proof, adjoin the root and fourteen labels as above. Equation (2) gives the required common-neighbor counts for two outer vertices. For a label i and an outer vertex x the count is KU_(x,i) + U_(x,i'), equal by (4) to 2 - U_(x,i). The root and any label share exactly its mate; the root and any outer vertex share precisely the two endpoints. Two mates share only the root, and two nonmates share the root and their F-edge. This verifies all pairs and proves the equivalence.

## Scope and controls

This is a written matrix and integrality proof. The old 690-edge Lean reduction does not formalize it. The graph on 84 labeled outer vertices has appeared in previous rooted reductions. The claim proved here is that the outer-edge count and outer-pair upper bounds alone already imply every omitted mixed equation.

The same argument applies to a strongly regular (v,k,1,2) target with k=2t, v=1+k+k(k-2)/2, and t>=4. The (k-2)-regular exterior now has n=k(k-2)/2 vertices and n(k-2)/2 edges. In (2) the scalar term is (k-2)I; G=(k-3)I+J-M. The eigenvalues of C on mate differences and on nonconstant mate sums are unchanged. The formula E=S-2J_t+2I_t continues to hold. The parity contradiction uses t-1>=3. The nine-vertex rook graph (k=4) has t=2 and does not meet this rank argument's hypotheses. The control verifies its concrete exterior and, independently, the universal local spectral/integrality computation at k=14 and all rooted identities on the known graph with (v,k,1,2)=(243,22,1,2).
