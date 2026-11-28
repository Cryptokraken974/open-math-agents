# Reconstructing a Conway 99-graph from its 60 far vertices

A Conway graph is a strongly regular graph with parameters (99,14,1,2). The following is an exact equivalence. The proof is mathematical. The accompanying Python program gives an independent positive control at different strongly regular parameters.

## The 60-vertex criterion

Choose a simple 8-regular graph on 60 labeled vertices with adjacency matrix D. Let B be a binary matrix with 36 rows and 60 columns. Divide its rows into three fibers of twelve. Each column has exactly two ones per fiber, and each row has ten ones. Require
$$
 B^tB=12I+2J-D^2-D.
$$
Here I and J denote identity and all-ones matrices in the relevant dimensions. Define
$$
 C=2J-B-BD,\quad K=\ker B^t,\quad
 W=\operatorname{span}\{\mathbf1_1-\mathbf1_3,\mathbf1_2-\mathbf1_3\},
 \qquad H=CB^+ + 3(P_K-P_W).
$$
The three indicators refer to the three row fibers. Superscript + is the Moore–Penrose inverse and P denotes orthogonal projection. Every matrix in this formula is rational. In particular, P_K=I-BB^+. An entry of P_W in row fiber i and column fiber j is (3[i=j]-1)/36.

A Conway graph exists if and only if one such pair (B,D) gives an integral H. Each pair admits at most one completion with these labels.

### Necessity and the triangle partition

In a Conway graph choose any triangle. A point outside the triangle has at most one neighbor in it. Each of its three vertices has a fiber of 12 outside neighbors. Each fiber is matched internally because the 14 neighbors of a graph vertex induce a perfect matching. Between two fibers the edges form a perfect matching: for a near vertex in one fiber and the central vertex of the other, one common neighbor is the first central vertex, and the second must be in the other fiber. The 60 remaining far vertices each have precisely two neighbors in each near fiber, from their common-neighbor counts with the three central vertices. Each near vertex has ten far neighbors. Therefore D and B have the specified degrees and quotas, and the 36-vertex near graph H is cubic. Let T be the 3-by-36 incidence of the three fibers and let E=J-I be the adjacency of the central triangle. The adjacency matrix of the full graph is
$$
 A=\begin{pmatrix}E&T&0\\T^t&H&B\\0&B^t&D\end{pmatrix}.
$$
The equation A²+A=12I+2J yields the far Gram equation and HB=C. Moreover H sends every fiber indicator to the all-ones vector, so HW=0. On the image of B the equation HB=C determines H. Since H is symmetric and C maps into the image of B (as shown below), its orthogonal complement K is invariant under H. On K intersected with the orthogonal complement of W, both J and T vanish since the sum of all fiber indicators is the all-ones vector in the image of B. The near block of the full equation gives H²+H=12I on this subspace. Thus only eigenvalues 3 and -4 can occur there. A cubic graph has its spectrum in [-3,3], so H is three times the identity there. This proves necessity of the displayed formula and uniqueness.

### Sufficiency

D commutes with B^tB, since it is regular and the Gram expression is a polynomial in D and J. Therefore ker B is D-invariant. Both C and B vanish on ker B, because the row span of B contains the all-ones vector. This gives HB=C for the formula above, since B^+B is the projector onto the orthogonal complement of ker B. The columns of C lie in the column span of B. The operator CB^+ is symmetric. To see this, write B^+=(B^tB)^+ B^t. The product BDB^+ is symmetric by commutation of D and the symmetric matrix (B^tB)^+. Also JB^+ is a scalar multiple of J by the row and column sums of B. Consequently H is symmetric. It sends the all-ones vector to three times itself because B1=10·1 and C1=30·1. It vanishes on W because all three fiber indicators have identical images under B^t, so H sends each fiber indicator to the all-ones vector.

Assemble the real symmetric matrix A from the displayed block form and let R=12I+2J-A²-A. Its row sums vanish since every row of A sums to 14. Regularity also implies AR=RA. The far–far block of R vanishes by the Gram equation. The near–far block vanishes by HB=C. The center–far block vanishes because TB=2J. The center–near block vanishes from the fiber action of H. The center–center block vanishes directly from the triangle and the three twelve-element fibers. Thus only R_NN, the near–near block, could survive. Commutation now gives R_NN B=0. On K orthogonal to W the formula gives H=3I and both T and J vanish. Hence R_NN vanishes there. On W, H and J vanish and T^tT acts by 12, so R_NN vanishes there as well. These spaces and the image of B span the entire near space, proving R=0.

It remains to check that real H represents a simple graph. For row i of H, the diagonal equation in R=0 and the row sum give
$$
 \sum_j H_{ij}^2+H_{ii}=3,\qquad \sum_j H_{ij}=3.
$$
For an integral H, every quantity H_ij²-H_ij is nonnegative. Their sum equals -H_ii. If H_ii=-t<0 the single diagonal contribution t²+t already exceeds t. It follows that H_ii=0, then all H_ij are zero or one. The whole matrix is therefore the adjacency of a simple graph satisfying the Conway conditions.

## Two permutations in place of arbitrary incidence

For each fiber in an actual solution, a nonmatched pair within that fiber has precisely one common far neighbor. It already shares the center, and cannot share any near neighbor because each near point has precisely one near neighbor in that fiber. A matched pair already shares the center and has no common far neighbor. Thus the 60 far vertices are in bijection with the edges of the graph K12 minus a perfect matching. This holds independently in the three colors.

Consequently an equivalent search fixes the first labeling and takes two permutations of the 60 edges for the other colors. Denote the adjacency matrices of the corresponding three line graphs by L0,L1,L2. The single integer equation becomes
$$
 D^2+D+L_0+L_1+L_2=6I+2J.
$$
Indeed each fiber incidence contributes 2I+Li to B^tB. For any candidate satisfying this equation, use its edge-endpoint incidences as B and perform the same rational integrality check on H. All near and mixed common-neighbor equations follow.

## Positive control

The accompanying control.py constructs the strongly regular graph (243,22,1,2) on a ternary vector space, verifies all common-neighbor counts, deletes the complete near block around each of three chosen triangles, and reconstructs it using D and B. Here each fiber has 20 vertices, the far graph has 180 vertices of degree 16 and the incidence matrix has rank 58. Its left kernel equals W, so the extra projection term vanishes for all three tests. For each triangle the modular solve proves invertibility over the rationals and the recovered matrix is checked in exact integer arithmetic. All 90 near edges and every one of the 1,770 near-pair adjacencies were recovered.

## A linear feasibility test with no binary near variables

Write r=rank B and a=dim ker(D-3I). On the kernel of B the only possible eigenvalues of D are 3 and -4, by the far Gram equation and orthogonality to the all-ones vector. Conversely every D eigenvector with either eigenvalue lies in this kernel. On the image of B the constant direction gives H eigenvalue 3. For D eigenvectors in the row space of B orthogonal to the constants, multiplication by B transports their eigenvalue theta to -1-theta for H. Consequently the trace of H on this image is 12-r+tr(D restricted to ker B). Adding the trace on the complementary space gives
$$
 \operatorname{tr} H=12-r+7a-4(60-r)+3(34-r)=7(a-18).
$$
In particular a=18 is necessary. Under this multiplicity condition, the integral-matrix test is equivalent to entrywise nonnegativity of H. Its diagonal is then zero since its trace is zero. Its entries lie between zero and one since each row sums to one over each fiber, so the row square-sum identity forces each entry to be zero or one.

An alternative needing only ordinary linear feasibility is to seek a symmetric nonnegative real matrix X with zero diagonal, each row summing to one on each fiber, and XB=C. For a=18 any feasible X automatically equals the required adjacency matrix. Indeed X and H agree on the image of B and both vanish on W. On the remaining orthogonal subspace H=3I, whereas X has maximum eigenvalue at most 3 by nonnegativity and its constant row sum. Thus H-X is positive semidefinite. Its zero trace forces X=H. This also allows the inequalities to be tested without computing an exact pseudoinverse.

## Constructive restrictions on the far graph

For each near label i, the ten far vertices carrying i induce in D a matching with four or five edges: the center of i pairs with i's own-fiber mate in its fourteen-vertex neighborhood. The other two near neighbors of i either pair together or each pairs with a distinct far point. The numbers of five-edge matchings in the three colors are equal, since each such label belongs to a near triangle of three colors. Write t for that common number. Among the 240 edges of D, exactly 144+3t edges are marked by belonging to these label matchings. Marks cannot coincide, since adjacent far points have only one common neighbor. Every unmarked edge belongs to exactly one purely far triangle. Those triangles have no marked edges, so their number is 32-t. In particular, when t=12 the three color markings induce three 2-factors on the sixty far vertices, and the remaining edges form twenty vertex-disjoint triangles.

## Far graphs with a partition into triangles

Suppose t=12. Every far vertex lies in exactly one far triangle. For each of the 20 far triangles count its full partners, meaning other far triangles joined to it by a perfect matching. Every triangle has at most four full partners and at least three partial partners.

Between two distinct triangles the edges are a matching, since the endpoints of any triangle edge have only its third vertex as a common neighbor. Write w_ij for the number of edges between triangles i and j, set w_ii=0 and let W0=(w_ij). Its row sum is 18. The far Gram identity implies that the maximum eigenvalue of D on the orthogonal complement of the constants is at most 3: for an eigenvalue theta on that space it gives 12-theta²-theta >= 0. Compression to vectors constant on each of the twenty triangles gives 2I+W0/3. In particular M=12I-4W0+3J is positive semidefinite, with M1=0.

Fix a triangle i. If it has a full partners, let s be their indicator on the twenty triangles. Then the inner products for the positive semidefinite matrix M are e_i^t M e_i=15, e_i^t M s=-9a and s^t M s <=12a+3a². Cauchy-Schwarz gives 81a² <=15(12a+3a²), hence a<=5. If a=5, equality holds, and M(3e_i+s)=0. Lift this vector to f on the sixty vertices, taking its value constant on each triangle. Its mean is 2/5. The centered lift attains Rayleigh quotient 3 for D, so Df=3f+2·1. At any vertex outside i and its five full partners, the right side equals 2. Any neighbor in triangle i would contribute 3 to the nonnegative left side. Thus no such vertex is adjacent to i, which contradicts the three outstanding external edges at i. Hence a<=4. At least six of the eighteen external edges must go to partial partners, each providing at most two. Also when a=4 the four full partner triangles have at most one edge between them, by the same inequality with s^t M s=96-8e.

It follows that D cannot be an abelian Cayley graph, even if B breaks all its symmetry. Indeed any vertex-transitive D has a multiple of twenty far triangles by transitivity and incidence counting. Since D has 32-t triangles and 0<=t<=12, that number must be twenty. Translation preserves their partition, and the triangle containing the identity is a subgroup of order three: translating by any element of this triangle takes it to the unique triangle containing that element, namely itself. All triangles are its cosets. In an abelian group the subgroup preserves every coset and is transitive on it. The edges between cosets would therefore be regular on each side, so each of the eighteen external edges at a triangle goes to one of six full partner triangles. That contradicts the bound of four. The same argument rules out an automorphism of D simultaneously cycling each of the twenty far triangles individually.

## Exclusion of every Cayley far graph

The preceding group argument covers every group whose order-three Sylow subgroup is normal, since translating by that subgroup then preserves all its cosets. Of the groups of order 60, only A5 and A4 times C5 have a nonnormal Sylow 3 subgroup. See Alfonso Gracia-Saz, *Classification of groups of order 60*, https://www.math.utoronto.ca/alfonso/347/Groups60.pdf , sections 1–3.

For each remaining group take one Sylow 3 subgroup H; all others are conjugate. An inverse-closed connection set for a possible far graph must include both nonidentity elements of H and six additional distinct nonidentity elements. Exhaust these choices. A candidate has a unique triangle through the identity with vertex set H. For its far adjacency D, offdiagonal entries of D² cannot exceed two. Also the rank over any prime field of D-3I cannot exceed its rational rank of 42. The exact counts at these filters were:

| Group | Connection sets | Correct identity triangle | Codegree cap | Rank at most 42 modulo 101 |
|---|---:|---:|---:|---:|
| A4 times C5 | 3,978 | 1,275 | 222 | 0 |
| A5 | 57,050 | 12,532 | 1,876 | 3 |

For any of the three survivors set w_ij=2-D_ij-(D²)_ij for distinct vertices. The ten far vertices incident to any near label must form a clique in w>0 and induce a perfect matching in D, since t=12. Each survivor has exactly 16,278 ten-cliques in w>0 and none induces a perfect matching. Hence no near label is possible. This finishes the Cayley far-graph exclusion without assuming any symmetry whatever of the incidence labels B. The companion file cayley_cliques.py implements all enumerations, codegrees, rank reductions and clique checks with integer operations in the Python standard library.
