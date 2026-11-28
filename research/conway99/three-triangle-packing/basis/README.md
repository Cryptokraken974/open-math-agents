# A 41-vertex unlabeled seed with a forced nine-point neighborhood

Every graph with parameters (99,14,1,2) contains, among the sixty vertices avoiding a distinguished triangle, a positive definite basis on 41 vertices. Nine of the 41 induce the same graph in every solution: a hub adjacent to eight vertices with exactly one edge among them. The remaining 32 vertices require no endpoint labels. This gives an exact construction test conditional on the 41-vertex input; the number of viable inputs is unknown.

## Orthogonal projection

Let A be full adjacency. The SRG equations give the positive semidefinite Gram matrix L=27I−9A+J, of rank 44. See the [unlabeled 60-vertex theorem](https://github.com/Cryptokraken974/open-math-agents/tree/ea29b1f9d0f1004309f2ea0f0a9b62ceafcf92ac/research/conway99/unlabeled-search/unlabeled). The three central vertices form a triangle with Gram block T=36I−8J; hence its inverse is I/36+J/54. Each far vertex has cross column 1 and every near vertex has cross column 1−9e_i, where i indicates its center. The 60 far points and three centers together span the 44-dimensional space: an unrepresented direction would give a −4 adjacency eigenvector supported on the 36 near vertices, whereas their induced graph is cubic. Orthogonally project away all three center vectors and multiply the projected inner products by 4/3. The projected far vectors span all 41 remaining dimensions, with Gram

    H = 36I−12D+J.

Indeed the full projection onto the centers between two far vertices is 1/4; between far and near vertices it is −1/2; and between two near vertices of colors i,j it is (1+9[i=j])/4. The resulting far–far off-diagonals are 1−12a, mixed off-diagonals 2−12a, and near–near off-diagonals 1−3[i=j]−12a, where a is adjacency. Far norms squared are 37 and near norms squared are 34. In particular the pair colors of near points are determined by inner-product residues modulo 12.

Every far vertex x has six near and eight far neighbors in the full matching on its fourteen neighbors. If j_x pairs of near neighbors are internally matched, exactly 1+j_x pairs of far neighbors are matched. Only cross-color near edges can contribute to j_x since a same-color edge already has a central common neighbor. There are only 36 cross-color near edges, each with at most one common far neighbor. Thus at most 36 of the 60 far points have positive j_x. For any other x, choose its full nine-point closed far neighborhood. Its principal H block is positive definite. The eight-leaf block 36I−12A(leaves)+J is positive definite since the leaf graph has maximum degree one. Eliminating it leaves a positive scalar 64/5 at the hub, and the full determinant is 40,122,452,017,152 (integer replay in basis.py). Extend the nine vectors to a basis of 41 actual far vertices, with induced graph B. No automorphism or point symmetry has been assumed.

## Exact recognition route

Reject if P=36I−12B+J is not positive definite or pair and degree caps fail. The unknown nineteen far points span e(B)−88 edges by eight-regularity. Also 1^T P 1>0, hence 88≤e(B)≤131.

For an omitted far point with neighbor subset S on the 41 anchors, its cross column is b=1−12·1_S, its unique projection has norm b^T P^{-1} b=37, and its full projected vector lies in this span. Enumerate candidate subsets of size at most 8 and at least max(0,96−e(B)). An anchor already of degree eight cannot be used. For i,j both in S it is necessary that B_ij+(B²)_ij≤1, and |N_B(i)∩S|+[i in S]≤2 for every i. Both conditions follow from the global pair counts. Given a surviving pair of profiles b,c, their cross is forced to b^T P^{-1}c. The only permissible values are 1 and −11, and each determines adjacency. Distinct omitted vertices have distinct profiles because otherwise their dot product is 37. Select nineteen mutually compatible profiles so all degrees are eight. For each resulting 60-point graph apply the previous complete unlabeled recognition test. A genuine graph produces one of these outcomes. A finished 99-point graph receives a direct degree and every-pair check.

Alternatively compute all remaining vertices at once. Candidate near profiles have at most ten anchor neighbors, b=2−12·1_S and b^T P^{-1}b=34. Mixed and near–near cross values above determine all edges and the same-color relation. The latter must be a partition into three classes of twelve. This version can take a supplied family of candidate profiles directly. It does not certify that the true profiles can be guessed cheaply. The projected rank proposition uses the same Gram representation as the earlier 60-point result.

## Concrete failed seed

example.edges is a 41-vertex induced patch sampled from the ternary graph, with the fixed nine-point neighborhood, 89 edges, degrees at most eight, valid induced pair upper bounds, and positive definite P in the Conway parameters. The complementary nineteen vertices would span one edge, so each would have seven or eight neighbors on the anchors. Exactly 2,116,584 seven-subsets and 3,333,368 eight-subsets pass the preliminary local restrictions. Two modular versions of the necessary norm test reduce these to four. Their exact squared norms, over a common denominator 199880738134973, have numerators 8584972932173465, 7240625191094873, 9609759235692113, and 10408293383358089. None is 37. Thus there is no possible next far vertex in this example. This excludes one explicit 41-vertex seed, not the other seeds or the Conway graph.

## Positive control and replay

For the (243,22,1,2) ternary graph, start from 108I−27A+2J. Orthogonal projection off three centers and scaling by 20/9 gives residual dimension 107. Far–far entries are 4−60a with squared norm 244; mixed entries are 6−60a; and near–near entries are 3−12[i=j]−60a with squared norm 231. The decoder received the adjacency among 107 anchors and the unordered, typed anchor-neighbor sets of the 133 other noncentral vertices. It recovered all 8,778 formerly hidden pairs among these 133 and all three center colors. All 29,403 full pair counts passed. The test supplied the neighbor subsets; this particular replay does not enumerate them from the 107-point graph alone.

    c++ -O3 -std=c++17 far_rows.cpp -o /tmp/conway-far-rows
    python3 complete41.py example.edges /tmp/conway-far-rows
    python3 basis.py
    python3 basis.py control-input.json
    python3 control.py
    python3 moments.py --quotient

The optional --quotient flag requires the z3 executable on PATH. The main exact computations require only C++17 and standard Python. For a general eligible input, pass an output directory as the third argument to complete41.py to save surviving sixty-point graphs. Compile enumerate.cpp from the preceding [60-point packet](https://github.com/Cryptokraken974/open-math-agents/tree/ea29b1f9d0f1004309f2ea0f0a9b62ceafcf92ac/research/conway99/unlabeled-search/unlabeled), run it on each 60-point file to generate support candidates, then run recognize.py on the graph and candidates. A finite search can be large. sample.cpp plus search.py regenerate the supplied negative seed with the original C++ standard-library shuffle; the edge file itself is the portable input.

The companion two-triangles.md proves a restriction on two noninteracting triangles which uses the same projection technique. These are written proofs and exact computational checks. No Lean formalization or proof of existence/nonexistence is claimed.
