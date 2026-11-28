# The binary cycle code and the integer Smith form of the 84-vertex graph

Let F be K14 with a perfect matching deleted. Index its 84 edges by x and the 14 labels by i. Let U be the unsigned 84 by 14 incidence matrix and M the permutation interchanging mating labels. The established rooted equations for a Conway exterior H are

    H²+H=12I+2J−UUᵀ,   HU=U(J−I−M),   UᵀU=11I+J−M.

H has eigenvalues 12,3,0,−2,−4 with multiplicities 1,40,7,6,30 respectively. All closures below are exact mathematical deductions.

## Binary criterion

Reduce entries modulo two. Set T=UMUᵀ and E=H+T. Since U1=0, T²+T=UUᵀ and HU=U(I+M); it follows that EU=0 and E²=E. Matrix E is symmetric with zero diagonal (the labels in any row of U are distinct nonmates). The range C of E is nondegenerate for the usual binary dot product, and E is precisely the orthogonal projection onto C. Its row vectors have even weight, since (E²)_ii is their weight modulo 2. They are also cycles in F since EU=0. Write W for the binary subspace consisting of even-weight edge sets of F having every vertex degree even. The (binary) incidence U has rank 13, and the odd cycles of F ensure dim W=70. T³=0 and ET=TE=0, so reduction of the characteristic polynomial of H gives dim C=40. In particular dim(W intersect C-perp)=30.

Conversely take a nondegenerate binary 40-dimensional subspace C of W. Compute the unique orthogonal projection E onto C, and interpret H=T+E entrywise as a simple graph. The diagonal of E is zero because its row space is even. One has EU=0 and H²+H=UUᵀ over the binary field. If H is 12-regular and has diameter at most two, then H gives an exact Conway completion. Indeed c_H(x,y)+H_xy+|x intersect y| is even for each x≠y. For intersecting pairs parity gives a value at least 2. For disjoint pairs the diameter bound gives the same. Summing over all unordered pairs gives exactly 2 binom(84,2). Thus every inequality is tight, yielding the earlier 504-edge packing criterion. In fact every genuine H has diameter at most two, since its outer codegree equals 2−H_xy−|x intersect y|.

For each x={a,b}, T is the adjacency mask of F-edges containing exactly one of a', b', where priming denotes taking the mate. It has 22 entries. HU gives one H-neighbor through a' and one through b', coinciding if and only if {a',b'} is a neighbor. The E-row at x therefore has weight 30 if these are distinct and 34 otherwise.

Both C and W intersect C-perp have minimum nonzero weight at least eight. For any vector in either, let S be its support of size s>0, n_x the number of H-neighbors of x in S, d_i the F-degree of the support at label i. Then sum n=12s and

    sum binom(n_x,2) = s(s−1)−e_H(S)−sum binom(d_i,2).

All d_i are even, so the final sum is at least s. For C we have H1_S=1_S modulo two and 2e_H(S)>=s. For its complementary subcode H1_S=0 modulo two. In either case, summing n<=2 binom(n,2)+(n modulo 2) gives 12s<=2s(s−2), so s>=8. Equality requires every positive d_i=2, every outside n_x in {0,2}, and H[S] a perfect matching for C or independent for the complementary subcode. The support in F is a union of disjoint cycles on eight distinct labels.

## Smith normal form

Over the rationals the action of H on im U is determined by HU=U(J−I−M), with principal, mate-difference and nonconstant mate-sum eigenvalues 12,0,−2. On its orthogonal complement the two eigenvalues are 3 and −4. The corresponding spectral projectors P3 and Pm4 yield two identities:

    H = −4I+(4UUᵀ−UMUᵀ+2J)/15+7P3,
    H =  3I+(−3UUᵀ−UMUᵀ+2J)/8−7Pm4.

They follow by testing on the stated eigenspaces, using UᵀU. The first projector has entries integral at 2, because all four differences between 3 and the other eigenvalues are odd (use the Lagrange formula for a spectral projector). The second projector has entries integral at every odd prime except 7, since the differences of −4 from 12,0,−2,3 are −16,−4,−2,−7. The images and kernels of those projectors therefore split the respective localized vertex lattices as direct sums. To recover the 2-primary Smith form of H one can compute the Smith form of the fixed numerator -60I+4UUᵀ−UMUᵀ+2J localized at 2, and replace forty entries of valuation 2 by forty units (replacing −4 by 3). At 3 use 24I−3UUᵀ−UMUᵀ+2J, replacing thirty entries of valuation 1 by units (3 becomes −4). The companion script performs elementary Smith pivoting over each prime-power ring. Both fixed matrices have rational nullity seven; the seven zero residues at precision 60 correspond to exactly those seven zero invariant factors.

The 2-primary nonzero valuations are 52 zeros, one unit valuation and 24 double valuations. The 3-primary valuations are 43 zeros and 34 ones. No other prime divides any nonzero Smith invariant: the product of these invariants divides the coefficient of t^7 in det(tI−H), since that coefficient is a signed sum of 77-row principal minors. Its absolute value is 12·3^40·2^6·4^30, having only prime divisors 2 and 3. Aligning the sorted primary lists gives the complete integer Smith diagonal

    1 (43 times), 3 (9 times), 6 (once), 12 (24 times), 0 (7 times).

As an independent determinant check, the saturated integer kernel equals U times all label vectors (a_1,−a_1,...,a_7,−a_7) with the seven a_i all integral or all half-integral. This lattice has Gram determinant 24^7/4. Dividing the product of nonzero eigenvalues by this gives 2^49·3^34, exactly the product of the 77 nonzero Smith factors.

The same fixed matrices determine the p-primary Smith invariants of H−tI for every integer t and every prime p other than 7 by subtracting tI before making the scalar replacements (when p differs from 2 and 7 use the second identity).
