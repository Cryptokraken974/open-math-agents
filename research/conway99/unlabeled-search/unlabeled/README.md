# Recognizing a Conway far graph without any given endpoint labels

Fix a triangle in a hypothetical strongly regular graph with parameters (99,14,1,2). Its 60 far vertices see no triangle vertex. They induce a simple 8-regular graph D. The other 36 vertices each see exactly one triangle vertex. Call the associated three classes their colors. The result here begins with D alone; neither the twelve endpoint labels nor their identifications with the 60 vertices are given.

**An unlabeled D is the far graph of a Conway graph if and only if its compatibility graph, constructed below, contains a clique of size 36. Its clique number is at most 36.** The construction uses exact rational scalar products. Unlike recognition from a fixed labeling, the clique problem may require search, and there can be multiple support families.

## Far Gram geometry

Use ordinary adjacency matrices, and put K=27I−9D+J on the 60 far points. Reject unless K is positive semidefinite of rank 42. In any solution the full Gram matrix on 99 points is L=27I−9A+J. The strongly regular equations imply L is positive semidefinite of rank 44, has diagonal 28, and has off-diagonal −8 on edges and 1 otherwise. Its nonzero eigenvalue is 63. Here and below K⁺ denotes its Moore–Penrose inverse; the quadratic forms are rational because the data and their ranges are rational.

Since K1=15·1, the projection of each center onto the far span is the same vector h, with squared norm 4. Its cross column into the far span is the constant vector 1. Subtracting this projection leaves three vectors c_0,c_1,c_2 with Gram diagonal 24 and off-diagonal −12, an equilateral triangle spanning two dimensions. The far and center vectors together span the full Gram space: a missing direction would give a nonzero eigenvector of A of eigenvalue −4 supported entirely on the 36 near points. But the induced near graph is cubic, so its eigenvalues are at least −3. Thus the far rank is 44−2=42.

Every near point sees a 10-element subset S of the far graph. Write s for its binary indicator and b_s=1−9s. Its projection to the far span must have cross column b_s and hence squared norm b_sᵀK⁺b_s. Its projected dot product with any center is 1ᵀK⁺b_s=−2. To have dot −8 with its own center and 1 with both others, its plane component must be −c_i/4 for its color i. Its remaining squared norm in the far span is therefore 28−24/16=53/2. Since b_sᵀK⁺b_s=−8+81sᵀK⁺s, the exact candidate tests are

    |S|=10,   s in im K,   108 sᵀK⁺s=46.

Necessary optional uncolored filters for enumeration are D_xy+(D²)_xy≤1 on pairs in S and |S∩N_D[x]|≤2 at every far vertex x. They follow from the total common-neighbor budgets for two far points in S sharing their near neighbor and for a near/far pair. Consequently one may generate all candidate supports as ten-cliques of the first pair relation, with the closed-neighborhood cap and the two rational tests.

## Compatibility and sufficiency

Make three copies (S,i) of every retained support, one for each color. Distinct supports are joined when q=108sᵀK⁺t belongs to the appropriate pair of values.

| Colors | q for an adjacent near pair | q for a nonadjacent near pair |
| --- | --- | --- |
| Same | −2 | 10 |
| Different | 1 | 13 |

Indeed the projections contribute −8+81sᵀK⁺t. The plane contributes 3/2 in one color and −3/4 across colors. The table specifies exactly when the full dot product is −8 or 1. Two copies of the same support are incompatible. In particular once two distinctly colored anchors are fixed, every candidate compatible with both has at most one possible color. The clique search need not guess a full far labeling.

A clique of b points extends the 63 far and center vectors to 63+b vectors in at most 44 dimensions, with all norms squared 28 and off-diagonal terms 1 or −8. To see the exact upper bound, let n=63+b, m be the number of off-diagonal unordered pairs of product −8, and L' be the resulting Gram matrix. Positivity on constants gives 18m≤n(n+27). Then

    (28n)² ≤ 44 tr((L')²) = 44[n(n+783)+126m] ≤44n(8n+972).

Thus n≤99 and b≤36. At b=36, equality throughout implies L'1=0 and (L')²=63L'. With A' defined by dots −8 this gives A'1=14·1, and expansion of the squared identity yields (A')²+A'=12I+2J. Consequently the constructed graph is a genuine Conway graph, the three designated centers form a triangle, and the 60 original vertices constitute exactly its far graph. The converse follows from the Gram geometry already derived. No assumptions on the number of selected vertices per color, near adjacencies or endpoint incidences are needed for sufficiency.

## Five mate blocks and at most 512 assignments

There is a smaller alternative to searching for 36 near points. An eligible mate block is an unordered pair of disjoint candidate ten-sets with metric value −2, representing the internal matching of one near color. Two blocks are joined if each of the four cross support pairs intersects in one far vertex and has metric value 10. Seek six mutually joined blocks. Indeed, writing d_x for the number of selected supports containing x in a b-block clique gives

    Σ d_x = 20b,     Σ d_x² = 4b² + 16b.

The second identity counts common far points for every pair of supports. Cauchy gives b≤6. Equality gives d_x=2 everywhere. Each far point is then a nonmate pair of the twelve newly obtained labels, and every such pair occurs once. Submit the thus-labeled D to the [deterministic reconstruction from a given labeling](https://github.com/Cryptokraken974/open-math-agents/blob/01ffb5f62f9ed20505b4faa184979a591f34e5d9/research/conway99/far-graph/triangle-tiling/far/README.md). At least one clique must pass the reconstruction exactly when there is a solution; the six blocks alone are not claimed sufficient without that final test.

Only five complete blocks are needed before the remaining labeling problem is tiny. At b=5 the two identities give Σ(d_x−1)(d_x−2)=0. Every term is nonnegative, so all multiplicities are one or two. There are 20 singly covered points. Each of the ten known supports has two of them, since its other eight points are its eight distinct intersections with nonmate supports. In any true completion, the two singly covered points in a given support must receive different missing labels. Thus each of the ten known labels provides one binary choice; interchanging the two missing endpoint labels reduces the total bound to 2⁹=512. Test the resulting two supports against all membership and metric conditions, then apply the deterministic labeled test. This bound holds per five-block clique. Generating the unlabeled D and finding suitable blocks still require work.

A cheap linear test can resolve this final choice. For the two singly covered far vertices i,j belonging to each known label, put v=e_i−e_j. The difference of the two unknown support indicators is the sum of these ten v with signs, and must belong to im K. Use a prime where K has its verified rational rank; any valid integer difference must then belong to im K modulo this prime too, by a nonzero rank minor. A one-dimensional nullspace for the resulting linear equations forces all signs with one global reversal. A higher nullity leaves the 512-option bound intact. On the valency-22 control, for each of the sixty ways to omit one mate block from a recovered true fiber, this test at prime 101 recovers all eighteen remaining signs uniquely up to reversal.

## Unlabeled positive control

The same method applies to the known (243,22,1,2) ternary graph. Use L=108I−27A+2J, of rank 110. The 180-point far graph D is 16-regular and K=108I−27D+2J has rank 108 and constant eigenvalue 36. Central projected norm is 20; center residuals have diagonal 90 and off-diagonal −45. Each near point sees 18 far vertices. Its plane component is −c_i/5. Its projected norm squared is 110−18/5. For distinct candidates use the projected cross form (2·1−27s)ᵀK⁺(2·1−27t) and add residual 18/5 in one color or −9/5 across colors. The required total is 2 or −25.

The scrambled 180-vertex input consists solely of the adjacency edges. No endpoint labels, near points or center colors are shown to the decoder. It found all 120 candidate 18-cliques, all of which pass the linear and norm tests. An exhaustive compatibility search found 12 colored cliques of size 60. They form exactly two disjoint families of 60 incidence supports, each with six permutations of the central colors. One family exactly reproduces the independently withheld true near supports. Every one of the 12 completions satisfies all 29,403 pair conditions. This also demonstrates at the analogous parameters why uniqueness of the labeling cannot be presumed. In the mate-block version, exactly 60 eligible blocks appeared. They formed six maximum cliques of ten blocks, and every one gave a passing labeling for the independent labeled reconstruction.

Replay from this folder with standard Python 3 and a C++17 compiler:

    python3 fixture.py
    c++ -O3 -std=c++17 enumerate.cpp -o /tmp/conway-unlabeled-stars
    /tmp/conway-unlabeled-stars control.edges > control.candidates
    python3 recognize.py control.edges control.candidates control.truth --all
    python3 mates.py control.edges control.candidates
    python3 lastmate.py control.edges control.candidates

To apply the independent labeled reconstruction to every recovered labeling, run python3 mates.py control.edges control.candidates ../triangle-tiling/far.

For the 60-vertex case the header of the edge file is "60 8 10", followed by zero-based, unordered edges. The optional truth file is used only after full reconstruction and was not involved in the recognition or enumeration. The matrix implementation uses fraction-free symmetric elimination instead of floating point. The proof is written mathematics and this replay is exact computation; there is no new Lean formalization.
