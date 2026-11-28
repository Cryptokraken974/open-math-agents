# An exact reduction to three forbidden induced graphs

Let H be a simple 12-regular graph on 84 vertices. For different vertices i,j put s(i,j)=H_ij+|N_H(i)∩N_H(j)|. Reject any pair for which s is outside {1,2}. Form a second simple graph D on the same vertices by joining exactly the pairs for which s=1.

**Theorem.** H extends to a rooted Conway graph if and only if it passes the pair check and D has none of the following induced subgraphs.

1. A claw (one center, three pairwise nonadjacent leaves).
2. A complete graph on five vertices with precisely one edge missing.
3. A clique of four, a fifth vertex joined to exactly two of the clique, and a sixth vertex joined only to that fifth vertex.

The largest pattern uses six vertices of D. Computing its edges uses the common-neighbor counts in the entire H. An occurrence is therefore a local witness after those counts have been computed.

**Proof.** If H is the exterior of a Conway graph then the [rooted pair equations](outer_packing_proof.md) give s(i,j)=2−|i∩j|, where i and j are edges of the complete graph on fourteen vertices with a perfect matching removed. Consequently D is its line graph and contains none of the three obstructions.

Conversely, with all pair checks satisfied the adjacency matrix of D is

    D = 10I + 2J − H² − H.

It has degree 22. On the orthogonal complement of constants every eigenvalue has the form 10−t²−t≤41/4. Thus D is connected. D is also not a dumbbell consisting of two cliques sharing one edge: the two common vertices would have degree 83. Theorem 1.3 of Hong-Jian Lai and Ľubomír Šoltés, *Line Graphs and Forbidden Induced Subgraphs*, identifies exactly the three patterns above for graphs of this minimum degree that are not dumbbells. Since D avoids them, D=L(F) for a simple graph F, which we take connected after discarding isolated vertices. [Theorem 1.3 and Figure 1](https://math.wvu.edu/~hlai2/Pdf/Hong-Jian_Lai_Pdf/062-JCTB_2001.pdf).

F has 84 edges. Each edge joins vertices whose degrees sum to 24, by counting the adjacent edges. If all degrees are equal, they are 12. Otherwise the connected graph F is bipartite semiregular with distinct degrees r<s and r+s=24. Its s-side has 84/s vertices, which is at least two since s≤23. Let U be its unsigned edge-by-vertex incidence matrix. Two vertices on that side contribute the principal block sI₂ to UᵀU. Interlacing forces its second largest eigenvalue to be at least s≥13. Yet the nonzero eigenvalues of UᵀU coincide with those of UUᵀ=D+2I, whose second eigenvalue is at most 49/4. This contradiction forces regularity.

So F is simple, 12-regular on 14 vertices, and hence precisely the complete graph minus a perfect matching. Its recovered incidence labels give the saturated outer equations. The [integral quotient argument](outer_packing_proof.md) forces all mixed equations and recovers the missing fifteen vertices. This proof of the three-pattern test uses no classification of root systems.

The file candidate/patterns.py implements all three induced tests and the pair check using integer bitsets. Its controls include the three actual obstructions and the line graph of the complete graph on fourteen vertices minus a perfect matching. Construction searches may use these patterns as forbidden configurations once the relevant pair counts are fixed.
