# A single forbidden pattern suffices for the 84-vertex Conway exterior

Let H be a simple 12-regular graph on 84 points. For different x,y let s(x,y) be their common-neighbor count plus their adjacency indicator. Require all scores in {1,2}, then form D by joining the score-one pairs. **H extends to a rooted Conway graph exactly when D has no induced claw.** Equivalently, for each vertex of D its neighborhood contains no independent triple. Failure requires either one pair of H with a wrong score or four vertices defining a claw in D. Computing those scores uses H's entire neighborhood table.

Necessity follows directly: the auxiliary graph of a rooted Conway exterior is the line graph of K14 minus a perfect matching. Each neighborhood of a line graph splits along its two endpoints, so no independent triple fits there.

For sufficiency, the [local two-coloring proof](neighborhood_coloring.md) already recovers the rooted Conway graph whenever D is quasi-line (all its neighborhoods can be covered by two cliques). It proves D is 22-regular, all its nonprincipal eigenvalues are at most 41/4, and its clique number is at most 12. The spectral bound implies connectedness.

Assume D is claw-free but is not quasi-line. Its independence number is at least 4 because three closed neighborhoods cover at most 69 vertices; a maximal independent set is dominating. By Fouquet's lemma, a vertex whose neighborhood cannot be covered by two cliques is the center of an induced five-wheel. The strip lemma of Faenza, Oriolo and Stauffer then supplies an induced subgraph on a vertex set S with independence number at most three. The five-wheel center lies in the core, which has no neighbor outside S. Every edge leaving S passes through one of at most two boundary cliques A. For each such A the union of A and its neighbors outside S is itself a clique. These statements use exactly Lemmas 3.1 and 6.4 and Definition 6.1 in the [authors' manuscript](https://www.epfl.ch/labs/disopt/wp-content/uploads/2018/09/fos_jacm_submitted.pdf).

All 22 neighbors of the center belong to S, giving |S|≥23. A maximal independent set of the induced graph D[S] covers S by at most three closed neighborhoods, giving |S|≤69. A boundary clique A of size a has at most 12−a external neighbors, so it accounts for at most a(12−a)≤36 cut edges. The whole cut has at most 72.

On the other hand the second Laplacian eigenvalue of D is at least 22−41/4=47/4. The centered indicator of S gives the cut bound

    cut(S) ≥ (47/4) |S|(84−|S|)/84 ≥ (47/4)·69·15/84 = 16215/112 > 144.

This contradiction proves that D is quasi-line, hence reconstructs as claimed. The result is a written mathematical proof; check_claw.py carries out the elementary candidate test using exact integer adjacency rows. No existence claim follows until a passing H is provided or all such H are excluded.
