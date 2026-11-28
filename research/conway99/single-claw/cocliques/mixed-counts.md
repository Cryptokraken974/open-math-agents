# Mixed common-neighbor equations are redundant across an independent set

Let A be any 14-regular simple graph on 99 vertices, and let C be any independent set, possibly with neighbors of nonuniform multiplicity outside C. Suppose every pair of vertices of C has exactly two common neighbors. For every pair of distinct outside vertices require only the upper bound
`adjacency + number of common neighbors ≤ 2`. Then A is a Conway graph. No assumption on pairs with exactly one endpoint in C is necessary.

Write A=[[0,N],[Nᵀ,H]] and Q=12I+2J−A²−A. Each row of Q sums to zero. Its CC block vanishes, including the diagonal, by the hypotheses and 14-regularity. The total of its C-to-outside entries consequently vanishes, so the total of its outside-to-outside entries vanishes as well. These latter entries are nonnegative, including the zero diagonal. Thus Q=[[0,X],[Xᵀ,0]]. Because A commutes with J, A commutes with Q. The lower-left block gives HXᵀ=0. In particular

    tr(A²Q) = 2〈NH,X〉 = 2 tr(N H Xᵀ) = 0,
    tr(AQ)  = 2〈N,X〉,       tr(Q²) = 2〈X,X〉.

Taking the trace of Q times its defining equation and using tr Q=tr(JQ)=0 now yields

    sum_(c,v) [ X_cv² + N_cv X_cv ] = 0.

Each summand is a nonnegative integer since N is binary. Therefore an entry of X is zero unless N=1 and X=−1. Its zero row sums imply X=0. The full strongly regular identity follows. The same argument applies to other compatible parameters with μ−λ=1.

Equivalently for the tight branch, take any super-simple 2-(22,4,2) design and find an arbitrary graph H on its 77 blocks with 385 edges and

    codeg_H(b,d) + H_bd + |b∩d| ≤ 2     for b≠d.

This is sufficient. Summing, the permitted codegree total is 2·C(77,2) − 385 − 22·C(14,2) = 3,465. Convexity of sum_b C(deg_H(b),2), whose degrees sum to 770, gives the reverse inequality with equality only for constant degree ten. Adjoining the 22 independent point vertices now makes every degree 14, and the preceding trace argument applies. Conversely, any graph with a tight coclique yields such a packing.

IntegralProjection.lean checks the elementary integer equality argument in its equivalent sign convention d=−X. It assumes the scalar sum-of-squares identity. The derivation of that identity from the block matrices is the written proof above.
