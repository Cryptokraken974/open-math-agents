# Completing the far graph with at most ten anchor neighborhoods and a parity test

In a Conway graph take a triangle, its three fibers of twelve near vertices and its sixty far vertices. Fix the cubic near graph and the full near-to-far incidence. We show that, for a suitable triangle at any root, guessing at most ten independent far-vertex neighborhoods reduces every other edge decision to a polynomial-time parity test. If the cubic near graph is connected the bound is seven far neighborhoods. These bounds concern the far-completion phase. Finding valid near graphs and incidences is still required.

## Dimension of the known 39-point triangle scaffold

A Conway graph with adjacency A gives a Gram matrix K=27I−9A+J of rank 44: K is positive semidefinite with its nonzero eigenvalues all 63. Conversely, **any** 99-by-99 PSD matrix of rank at most 44, diagonal 28 and distinct-point entries −8 or 1 gives a Conway graph by making entries −8 the edges. To see this, if m is its edge count, positivity of the total vector gives 12474−18m≥0. The trace bound gives 2772²≤44(87318+126m). These coincide exactly at m=693. Hence K annihilates the all-ones vector and K²=63K, which give valency fourteen and A²+A=12I+2J. This tight-frame observation appears in the prior 44-anchor construction.

Let N be the 36-vertex near graph. It is cubic, partitioned into three color fibers of size twelve with exactly one neighbor in each color for each near point. Its three cross-color matchings imply every connected component meets all colors equally often; its internal matching makes each such size even. Let c be its number of components.

On the 33-dimensional subspace of vectors on the near points with sum zero in each color, K acts as a quadratic form by 9(3I−N). Its kernel there consists of component-constant vectors with zero total, of dimension c−1. This subspace is K-orthogonal to the central triangle and to the three near color indicators, since the near color partition is equitable. The remaining six-dimensional space has Gram rank exactly three: the three triangle vectors are independent (diagonal 28 and off-diagonal −8); the sum of the twelve vectors in the color of a central point p equals −4 times its vector minus the vectors of the other two central points, since KA=−4K. Equivalently this last relation follows by multiplication within the known 39-by-39 block itself. Therefore the 39-point scaffold has rank 3+33−(c−1)=37−c. The missing Gram dimension is 7+c, agreeing with the earlier far-spectrum identity.

Choose an arbitrary root. Every 6-vertex near component is a triangular prism: its two vertices per color are matched internally, and in a true graph all three cross matchings must form two triangles. Indeed an alternative twisted component is K3,3, in which two same-side points have three common neighbors. The central triangle together with that prism forms a 3-by-3 rook grid. Conversely a grid containing the triangle uses six near points inducing a prism, closed because the near graph is cubic. The seven triangles through the root each belong to some number g of grids. Each grid through the root uses exactly two of those triangles. The prior upper bound of 13 grids through the root guarantees a triangle with g≤3, since the seven counts sum to at most 26. Writing the component sizes as 6m gives a partition of six, with g singleton parts. Hence c≤g+floor((6−g)/2)≤4 for this triangle. The other c cases 5 or 6 may occur on different triangles and the conditional bounds remain valid there.

## Exact last dimension by sign propagation

Fix all near edges and all near-to-far incidences. For the remaining far graph the rows touching the 39-point scaffold are now known. Choose a largest independent basis there. Guess full far neighborhoods of 6+c further vertices whose Gram vectors extend this basis independently. Every genuine solution supplies such a choice, since the whole matrix has rank 44. The combined independent anchor matrix P of order 43 must be positive definite. Each far vertex has exactly eight far neighbors, so these extra guesses list at most 8(6+c) distinct far edges. For the triangle just proved to exist this is at most 80; for connected N it is 56. A full far graph has 240 edges.

For any vertex i outside the 43 anchors, b_i is its known inner-product column against the anchors. Put t_ij=b_iᵀP⁻¹b_j and d_i=28−t_ii. Include all unselected vertices of the original 39-point scaffold among the outside vertices so that all known entries are checked. Reject negative d_i. The residual Gram must have rank at most one. Thus each residual vector is a signed real scalar ε_i sqrt(d_i), ε_i∈{−1,1}. For each pair i,j, the allowed final entries are the singleton recorded value if already known, otherwise {−8,1}. A candidate value a is allowed only when (a−t_ij)²=d_i d_j. This comparison is rational. If either diagonal vanishes, a must be t_ij. Otherwise the sign of a−t_ij fixes ε_i ε_j. If neither sign works reject; if exactly one works impose that parity; if both work there is no restriction. Any inconsistent cycle rejects the instance. Conversely any solution to these XOR equations constructs a full PSD Gram matrix of rank at most 44 with the required entries. The tight trace identity then guarantees every Conway equation. Thus parity alone settles the last dimension, including when some residual vectors vanish. Enumerating the earlier anchors and neighborhoods could still be expensive.

The script xor_completion.py gives the integer arithmetic and sign verifier for uniform allowed off-diagonal values. The optional fixed-pair mask implements the additional known-entry restrictions. Bareiss elimination computes the Schur entries with one common positive determinant. All acceptance comparisons use integer squares. Its test cases exercise inconsistent signed cycles and zero residuals. Full graph positive controls use the 9-point rook graph and the known 243-point graph. Run:
    
    python3 core_rank.py
    python3 xor_completion.py --large

## The equivalent 24-point exterior frame

Let U be the binary incidence of the 84 exterior points, viewed as nonmate edges on the 14 root labels. For x,y let k be their count of equal labels and l their count of mate-label matches. The matrix

    G_xy = 24[x=y]−8H_xy−3k−l+2

equals 56 times the rank-30 orthogonal projector onto the −4 eigenspace of H. Indeed H²+H=12I+2J−UUᵀ. On the constants, differences of labels in mate pairs, and zero-sum mate-constant label vectors, the exterior operator H has respective eigenvalues 12,0,−2; UᵀU has 24,12,10. This gives G/8=3I−H−UCUᵀ, with C=(3I+M)/8−J/16 in label coordinates and M the mate permutation. On the orthogonal complement of U the eigenvalues are 3 and −4. The trace of H gives multiplicities 40 and 30 there.

For one root axis take the 24 exterior points S with exactly one label on it. H[S] consists of two 12-point matchings and one crossing perfect matching. The two signed-star indicators are in the kernel of the restricted Gram matrix, by G U=0. For a vector z orthogonal to both stars, zᵀ(3I−H[S])z≥||z||² because H[S] is 2-regular. Its vector of endpoint sums Uᵀz vanishes on the distinguished axis and has squared norm at most 2||z||², since each other signed label occurs twice. The highest eigenvalue of C is 1/2, so zᵀUCUᵀz≤||z||². Equality in both bounds requires z constant on H[S] components, equal on the two occurrences of each signed label, and equal on mates of those labels. Such a vector is constant on all four points of each cell and on the components of the graph obtained by projecting H[S] to the six other axes. Its zero-sum condition cuts this c-dimensional component-constant space down to c−1. The component count is precisely the above near-graph c: add the twelve labels with their mate edges and join each label to its two copies to realize the cubic near graph. Thus rank G[S]=24−2−(c−1)=23−c, leaving 7+c dimensions once again. The direct integer checks use all eleven partitions of six and 160 independently generated matching scaffolds. These are tests of the rank formulas, not examples of Conway graphs.

## A bounded two-dimensional finish with one fewer guessed row

Stop one dimension earlier by guessing only 5+c far neighborhoods, at most nine at the selected triangle, or six for a connected near graph. This amounts to at most 72 or 48 supplied far edges respectively once all near-to-far incidences are fixed. There are now 42 independent anchors. Every valid completion leaves residual vectors in a plane. If their squared norms are d_i then Σd_i=126: projection of the full tight frame onto the residual plane gives frame operator 63I₂. Consequently negative norms or a different trace reject immediately. There must be at least two nonzero residual vectors. All core vertices have zero residual since the anchors include a basis of its entire span.

Let m be the number of nonzero residuals; pick a vertex of minimum positive squared norm d≤126/m. Its scalar product with vertex j lies in a closed interval of width 2sqrt(d d_j) by Cauchy–Schwarz. The two allowed final Gram entries differ by 9, even after the known projected inner product is subtracted. Both can lie in that interval only if d_j≥81/(4d). A vertex of zero norm therefore gives a forced entry or immediate rejection. Since all squared norms together sum to 126, the number of ambiguous partners of the pivot is at most

    min(m−1, floor(4·126·d/81)) ≤ min(m−1, floor(784/m)) ≤ 27.

For m≤28 the first term is at most 27; for m≥29 the second is at most 27. This also handles values m=2 and 3 without division by a zero pivot. The number 27 is a first interval-only bound. Tightness and valency give a smaller terminal list.

For q ambiguous partners let w_j denote the true residual inner product with the pivot. An alternative value is nine away and must lie inside the Cauchy interval as well. Summing 9≤|w_j|+sqrt(d d_j), then bounding both sums by Cauchy, gives

    9 sqrt(q) ≤ sqrt(d(63−d)) + sqrt(d(126−d)).

Here the sum of the squared true entries over all partners except the pivot is 63d−d². If q≥23 then m≥24 and d≤21/4. Both radicals increase over this interval. The right side is at most (sqrt(4851)+sqrt(10143))/4 <171/4 <9 sqrt(23). Thus q≤22.

To exclude q=22, the same inequality shows d>5, since sqrt(290)+sqrt(605)<9sqrt(22). Also 23≤m≤25 and d≤126/23<11/2. On ambiguous partners put ε_j=1 for an actual nonedge and −1 for an actual edge. Put ε_j=0 on the other nonzero partners, omitting the pivot. Every ambiguous partner is far and the far degree is eight, so L=Σ ε_j≥22−16=6. Each alternative value w_j−9ε_j lies in the Cauchy interval. Squaring and summing over the ambiguous partners yields

    81q ≤ 18 Σ ε_j w_j + Σ_ambiguous (d d_j−w_j²) ≤ 18 Σ ε_j w_j + 63d.

The last bound uses the total nonnegative slack over all vertices, d·126−63d=63d. The frame is centered because the original 99 vectors sum to zero and orthogonal projection preserves their sum. Hence the sum of w_j over the m−1 other nonzero residuals is −d. Centering both sequences on those coordinates gives

    Σ ε_j w_j ≤ −Ld/(m−1) + sqrt((22−L²/(m−1)) (63d−d²)).

Since m−1≤24, the first term is less than −5/4. The two factors under the square root are at most 20.5 and strictly less than 316.25, whose product is below 81². Therefore 81q <18·(81−5/4)+63·(11/2)=1782=81·22, a contradiction. On any completable input there are at most 21 ambiguous pivot entries. If more appear the input may be rejected.

After counting forced edges, choose the prescribed number k≤8 of the at most 21 remaining ambiguous entries. There are at most binom(21,8)=203,490 possible choices. Each can first be tested against the tight-frame second moment, Σ_j w_j²=63d for the residual pivot row including its diagonal. A passing row reduces the remaining problem to the rank-one parity test already proved. These worst-case counts bound just this final stage, conditional on all earlier inputs.

The implementation two_dimension.py uses scaled integers throughout and applies the rank-one test directly to the one-step Schur update. The controls check the interval bound for all 1≤m≤99 and the strict rational estimates in the 21-pair bound, exercise the algorithm on every two-anchor choice in the nine-point graph, and attempt complete recovery of the 243-point positive control after deleting all pairs among the 135 unanchored vertices. Run it with:

    python3 two_dimension.py
