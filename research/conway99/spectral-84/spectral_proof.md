# Reconstructing a rooted Conway graph from an unlabeled spectrum

A Conway graph exists if and only if there is a finite simple graph whose adjacency spectrum is 12 (once), 3 (40 times), 0 (7 times), −2 (6 times), and −4 (30 times). The inverse construction is canonical up to isomorphism fixing the root.

The forward implication is Theorem 2 of Joseph Natal and Oleksiy Al-saadi, *A Spanning Subgraph of Conway's 99-graph* (arXiv:2610.16266v2). The converse below takes only the eigenvalues and their multiplicities as hypotheses.

## Recover the missing incidence graph

Write H for the candidate adjacency matrix. It has order 84. Its squared eigenvalues sum to 1008, so its average degree is 12. The constant vector attains the largest Rayleigh quotient, hence H is 12-regular. The eigenvalue 12 is simple. With J the all-ones matrix set

    D = 10I + 2J − H² − H.

The diagonal is zero, the row sum is 22, and every entry is integral. On the constants D acts by 22. On the other four eigenspaces its eigenvalues are 10 (multiplicity 7), 8 (multiplicity 6) and −2 (multiplicity 70). Consequently

    tr(D²) = 22² + 7·10² + 6·8² + 70·2² = 1848 = 84·22.

The sum over all entries of D_ij(D_ij−1) is zero. Each summand is a nonnegative integer, so every entry is 0 or 1. This gives a connected 22-regular graph with smallest eigenvalue −2. Connectivity follows from simplicity of its valency as an eigenvalue.

By Theorem 8.4.1 of Brouwer and Haemers, *Spectra of Graphs*, a connected regular graph with least eigenvalue at least −2 on more than 36 vertices is a line graph or a cocktail-party graph. The latter would have degree 82 on these vertices. Thus D is the line graph of some connected simple graph F, taken without isolated vertices. Its unsigned edge-by-vertex incidence U satisfies UUᵀ=D+2I, of rank 14. The kernel equation Ux=0 says that coordinates have opposite values at the endpoints of every edge. Consequently a bipartite F would have 15 vertices, too few for 84 edges since a bipartite graph on 15 vertices has at most 56. Hence F is nonbipartite, with 14 vertices. Each of its edges joins endpoints whose degrees sum to 24, since its corresponding line-graph vertex has degree 22. These degrees alternate along paths. An odd cycle forces both values to be 12 and connectivity propagates that value. Thus F is the complete graph on 14 vertices with a perfect matching removed. Its 14 stars are precisely the 12-cliques of D, so the hidden labels and their matching are determined up to renaming.

## Recover the Conway graph

Let M interchange the matched pairs on the 14 labels. Then UᵀU=11I+J−M. On constant label vectors U maps to constants. On vectors that change sign across each matched pair, U maps to the 10-eigenspace of D, where H acts by 0. On vectors constant on each pair and with coordinate sum zero, U maps to the 8-eigenspace of D, where H acts by −2. Since H acts by 12 on constants this proves

    HU = U(J−I−M).

Adjoin one vertex per label and one root. Keep H on the original 84 vertices. Join each of them to the two labels given by its incidence row, join matched labels, and join the root to all labels. Two exterior vertices have the required counts by H²+H=12I+2J−UUᵀ. For an exterior vertex x and label i, the count is (HU+UM)_xi=2−U_xi. Two labels share the root, and share one exterior vertex exactly when they are not mates. The root shares one neighbor with each label and two with each exterior vertex. This proves the converse.

## Reproduce the construction

Run python3 spectral_reconstruction.py for a positive control on the 220-vertex exterior of the known 243-vertex ternary graph. It scrambles the labels, checks the full adjacency spectrum by integer arithmetic, reconstructs the 23 deleted vertices, and compares the result against the original after identifying the recovered stars. An input candidate for Conway is a JSON list of 0-based edges on 84 vertices. Run python3 spectral_reconstruction.py candidate.json. The code checks the spectrum, reconstructs the full graph, and checks every pair directly.

References: https://arxiv.org/abs/2610.16266 and https://aeb.win.tue.nl/2WF02/spectra.pdf (Theorem 8.4.1).
