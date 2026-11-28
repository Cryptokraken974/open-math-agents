# A ninety-vertex construction target for the induced-grid branch

A Conway graph containing an induced 3-by-3 rook grid exists if and only if there is a simple 13-regular graph H on 90 vertices with all its adjacency eigenvalues on the zero-sum subspace in [−4,3]. Such an H determines the extension up to labels.

For necessity, the nine-set of a rook grid attains equality in the projection calculation in dense-nine.md. Every exterior vertex therefore has exactly one neighbor on the grid and its remaining degree is 13. Extending any zero-sum vector on the exterior by zero proves the required Rayleigh bounds.

For sufficiency, write H for the adjacency, and Q=12I+2J−H²−H. Q has diagonal one and constant row sum ten. On the zero-sum space its eigenvalues are (3−λ)(4+λ)≥0. Its Gram vectors have unit length and integral pairings, so are equal, opposite, or orthogonal. In any parallel class, the positive common row sum prohibits both signs appearing: inner product with the sum of all vectors would take opposite values. Hence all vectors in a class are equal, and the row sum makes each class size ten. We have Q=UUᵀ, where U is the matrix of nine class indicators.

Since H commutes with Q, its class partition is equitable. Write HU=UC with C the integral class-neighbor matrix, symmetric because the classes are equally large; C has row sum 13. From H²+H=12I+2J−UUᵀ one obtains C²+C=2I+20J on the class space. Put R=2J−I−C on nine indices. A direct multiplication gives R1=4·1 and R²+R=2I+2J. Thus each i has

    sum_j R_ij (R_ij−1)=−R_ii.

The summands are nonnegative integers, so R_ii≤0. A negative diagonal already has R_ii(R_ii−1)>−R_ii, hence all diagonals are zero and every entry is 0 or 1. R is the unique strongly regular (9,4,1,2) graph, the rook grid. Adjoin R and connect each of the ninety vertices to its class center. The external pair equation is H²+H+UUᵀ=12I+2J. The mixed equation HU+UR+U=2J follows by definition of R. Finally UᵀU=10I and R²+R=2I+2J give the grid-side equation. All vertices have degree 14. The classes and grid matrix were forced.

## Order exclusion

For any simple 13-regular graph with the same spectral band, no order at least 85 other than 90 is possible. The set of all admissible orders therefore has maximum at most 90. Equality is equivalent to existence of a Conway graph containing a grid. Orders are even by valency. For even n≥86 take the same unit Gram, now with positive row sum q=2n−170. Again Q is a union of all-ones blocks of size q, and if t=n/q then q(2t−1)=170. The only (n,q,t) are (86,2,43), (90,10,9), (102,34,3) and (170,170,1). The class quotient on nonconstants obeys C²+C=(12−q)I. At 86 the roots have nonsquare discriminant 41 and equal multiplicities 21, so tr C=13−21<0, impossible for the nonnegative quotient. At 102 the discriminant is negative. At 170 we have Q=J, hence on the 169-dimensional zero-sum space H has eigenvalues 3 and −4. Trace zero would force the −4 multiplicity to be 520/7. This proves the bound.

## Pair-count and component version

Alternatively let s(i,j)=H_ij+|N(i)∩N(j)|. If all distinct pairs have s∈{1,2}, define D to join pairs with s=1. Then D=11I+2J−H²−H is simple 9-regular. H extends by an induced rook grid exactly when D has no induced three-vertex path: that condition gives nine disjoint cliques of ten, making D+I=Q positive semidefinite. It even suffices that D have at least eight components.

To prove the latter, D commutes with H and is regular, so the indicators of its components span the top eigenspace of D, preserved by H. Write c_ij for the common number of H-neighbors in component j of a vertex of component i, and s_i for the size of i. Counting gives s_i c_ij=s_j c_ji, sum_j c_ij=13 and c_ii<s_i. On component-space the square of the quotient obeys

    sum_k c_ik c_kj + c_ij = 2[i=j]+2s_j.

All s_i are even and at least ten since D is 9-regular. The finite check components.py enumerates the sorted component sizes, then every allowed quotient row using its weighted squared norm, and checks all row pairs. Among the seven profiles with eight components none survives. Nine components necessarily give nine K10. The sole seven-component profile surviving the quotient conditions is six twelves and one eighteen; its survival is only arithmetic feasibility.

One can also search arbitrary graphs with at least 585 edges on 90 vertices, imposing only s≤2 and a proper nine-coloring of the graph of pairs with s=2. The color classes give an upper bound on the sum of all s values of 2·binom(90,2)−9·binom(10,2)=7605. The lower bound is |E|+sum_x binom(d(x),2)≥585+90·binom(13,2)=7605. Equality makes every color class size ten, every degree 13 and every pair cap tight, giving the criterion already proved.

Run check.py for a standard-library control and an exact completion checker for 0-based JSON edge lists. Its small positive control removes and reconstructs a triangle of the 9-vertex rook graph with the analogous parameters. Run components.py for the quotient census.
