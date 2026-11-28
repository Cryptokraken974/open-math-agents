# Abelian Cayley search on 84 vertices

The two abelian groups of order 84 are C84 and C42 × C2. Every undirected loopless 12-regular Cayley graph chooses a set of nonidentity generators closed under inverses. The program enumerates all such sets, including those generating a proper subgroup. The adjacency eigenvalues are the character sums over the set. The objective is the largest absolute value after adding 1/2, with the trivial character omitted exactly once.

For a generator pair the contribution is 2 cos(2πh/84). For an involution it is exactly ±1. The Python program brackets each required cosine using rational arithmetic, Machin's formula, and Taylor remainder bounds. The stored approximations have absolute error at most one unit in the eighth decimal place per inverse pair. There are at most six pairs. Each computed objective, and hence its minimum, differs from the exact value by at most 0.00000006. Nontrivial conjugate characters have the same real sum.

| Group | Connection sets | Minimum using rounded coefficients |
|---|---:|---:|
| C84 | 4,496,388 | 4.90175603 |
| C42 × C2 | 5,812,404 | 4.90581321 |

These are counts of connection sets, including isomorphic graphs. Every graph in these two classes has objective greater than 4.90. For direct products the printed index a*h+b denotes (a,b) in C_m × C_h. The printed generators are inverse-orbit representatives.

From this directory:

    python3 make.py
    c++ -O3 -std=c++17 census.cpp -o census
    ./census 84 characters.txt
    ./census 42 characters.txt
