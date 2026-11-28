# Ten-row failure certificates and an explicit separation in the spectral objective

For a twelve-regular simple graph on 84 vertices put η=||2H+I−(25/84)J||₂. The norm is zero on constants and on the orthogonal complement is the maximum of |2θ+1| over the nonprincipal eigenvalues. At the 84-vertex spectral-band equivalence, a solution has η=7 and both θ=3 and θ=−4 occur. Every failure has η>7.0002.

Here is a uniform quantitative justification. The integral symmetric matrix K=12I+2J−H²−H has diagonal two. It is positive semidefinite if and only if every principal submatrix of order at most ten is positive semidefinite. First an entry of absolute value greater than two gives a bad 2-by-2. For an entry equal to ±2 either the two rows are equal up to its sign, or a 3-by-3 principal submatrix is already indefinite (a positive semidefinite Gram would have coincident or opposite vectors at that pair). In the first case omit one row and corresponding column, preserving semidefiniteness in both directions. The simplified K−2I is then the adjacency matrix of a signed simple graph. Vijayakumar's theorem says a connected signed graph of least eigenvalue below −2 already has an induced signed subgraph of at most ten vertices with that property. Components are handled separately. See G. R. Vijayakumar, Signed Graphs with Least Eigenvalue <−2, European Journal of Combinatorics (1992), DOI 10.1016/0195-6698(92)90027-W.

A minimal indefinite principal submatrix of K arising this way has order 2≤r≤10. Its determinant is negative. Indeed if it were singular and indefinite, some proper principal submatrix would be indefinite, since a singular symmetric matrix has a nonsingular principal submatrix of order its rank and of the same nonzero inertia. Minimality and interlacing leave exactly one negative eigenvalue −ε, all remaining eigenvalues positive with sum 2r+ε. The determinant is a nonzero integer, whence

    1 ≤ ε ((2r+ε)/(r−1))^(r−1).

By interlacing ε≤(η²−49)/4. If η≤7+1/5000 then ε≤70001/100000000 and the right hand side is strictly below one for each r=2,…,10. This gives the claimed gap. It justifies a small numerical search margin with an exact certificate; floating-point output alone must still have a certified error interval.

Exact control with standard-library fractions:
    
    from fractions import Fraction as Q
    e=((7+Q(1,5000))**2-49)/4
    assert e == Q(70001,100000000)
    for r in range(2,11):
        assert e*((2*r+e)/(r-1))**(r-1) < 1

To extract a failure certificate without enumerating ten-vertex sets, first test K by exact rational symmetric elimination. If it is indefinite, scan its indices, deleting an index whenever the surviving principal matrix is still indefinite. A rejected deletion need not be tested again: a positive-semidefinite principal submatrix stays so after later deletions. The resulting bad set is inclusion-minimal, hence has at most ten rows by the result above. At most n+1 semidefiniteness tests are required; exact elimination can be done in O(n³) arithmetic operations per test, or O(n⁴) overall. For the semidefiniteness test a negative diagonal or a zero diagonal with a nonzero entry in its row certifies failure. Remove a zero row and column; otherwise take a positive diagonal pivot and continue on its Schur complement. Fraction-free elimination, or reduced rationals whose entries are ratios of minors of the original integral matrix, gives polynomial bit complexity. Supply the surviving row indices and their negative integer principal determinant so another checker only needs the corresponding at most 10-by-10 matrix.
