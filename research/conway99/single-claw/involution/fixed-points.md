# Every involution has exactly one fixed vertex

Let G be a Conway graph and tau any automorphism of order two. Write F for its fixed vertices, f=|F|, and e for the number of two-point orbits whose endpoints are adjacent. Then f=1 and e=7. No external fixed-set classification is needed.

Because 99 is odd and tau is nonidentity, f is odd and 1≤f≤97. Fix v∈F, and let d be its number of neighbors in F. The fourteen neighbors of v induce a perfect matching. Its mate map commutes with tau, so the fixed neighbors occur in mate pairs: d is even. The exterior vertices correspond to unordered nonmate pairs of neighbors of v, one exterior vertex per pair, by the lambda=1 and mu=2 conditions. This correspondence is equivariant. An invariant exterior pair consists either of two fixed labels or of a tau-transposition on nonmate labels. The former number is binom(d,2)−d/2. Hence the number b(v) of nonmate transpositions in N(v) is

    b(v) = f−1−d−(binom(d,2)−d/2) = f−1−d²/2.

The total number of transpositions in N(v) is (14−d)/2. The remaining transpositions, all of them mate edges, number

    a(v) = (14−d)/2−b(v) = 8−f+binom(d,2).

Nonnegativity of both quantities gives 1+d²/2≤f≤8+binom(d,2). Any adjacent two-point orbit has a unique common neighbor fixed by tau and is a mate edge there. Consequently

    e = sum_{v∈F} a(v) = f(8−f)+sum_{v∈F} binom(d_v,2),    0≤2e≤99−f.

Each edge between fixed vertices lies in a unique triangle, and its third vertex is fixed. The edges of G[F] are partitioned by triangles. Therefore 6 divides sum d_v.

For the remaining restriction, the adjacency A has eigenvalues 14 on constants and 3,−4 off constants, as follows from A²+A=12I+2J. Let the traces of tau on its two nonprincipal eigenspaces be a and b. Both are integers because the automorphism acts by ±1. Its trace on all vertices is f=1+a+b. The trace of A times the involution permutation matrix is 2e=14+3a−4b. Elimination gives

    7 divides 2e+4f−18.

These bounds determine f by elementary arithmetic. The possible pairs of fixed degrees and fixed counts are as follows; an entry with two degrees allows mixtures.

| f | allowed degrees |
|---|---|
| 1 | 0 |
| 3,5,7 | 0,2 |
| 9 | 2,4 |
| 11,13 | 4 |
| 19,21,23 | 6 |
| 33,35 | 8 |
| 51,53 | 10 |
| 73 | 12 |

For f=3,5,7, the number k of degree-2 vertices is divisible by three, and e=f(8−f)+k. None of k=0,3,…,f satisfies the trace congruence. For f=9 the number k of degree-4 vertices is divisible by three; e=5k, and the trace forces k=1 mod 7, impossible for k in {0,3,6,9}. For 11 and 13, the sum of degrees 4f is not divisible by six. For f=19,21,33,35,51,73, the value of e from the common degree exceeds (99−f)/2. For f=23 and 53 the common degree gives e=0, violating the trace congruence. This leaves f=1 and e=7. The complete integer enumeration is reproduced by fixed_points.py.

Thus the 42-orbit signed-matrix description in README.md covers every graph admitting an involution. A potential graph with no involution is outside this reduction. This does not assert priority over prior involution classifications.
