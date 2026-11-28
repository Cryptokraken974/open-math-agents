# Ternary triangle labelings and a rank obstruction

Let G be a strongly regular (99,14,1,2) graph and let N be its 99-by-231 point-triangle incidence. Each point is in seven triangles and its fourteen neighbors form a matching. Write D for the solution space of Nᵀx=0 over F3. Constants belong to D. The results below apply to every putative graph without any assumptions about symmetry or the existence of nonconstant labelings.

**Result.** The rank of N over F3 is at least 87. Every nonconstant x∈D has one of the twelve unordered fiber profiles printed by certificate.py. Every color occurs between 24 and 51 times and every color class has size divisible by three. Degree-wise moment and local tests leave only 107 combinations of profile and rainbow-triangle count. These are necessary conditions; existence of a nonconstant x is undecided.

## Class moments and an exact local test

Each graph triangle is either monochromatic or has all three colors. If only two colors occurred, the graph would split, so every nonconstant word uses all three. Let n_i be the three class sizes; put P=n₀n₁+n₁n₂+n₂n₀. For each point v let r_v be the number (0 through 7) of rainbow triangles containing v. There are 14−2r_v neighbors of v's own color and r_v of each other color. Each color class has the same sum of r_v, namely t, the total number of rainbow triangles. Thus 7n_i−t is a multiple of three. Write M_i=Σ r_v² on class i. For distinct i,j,k the (i,j) indicator product against A²+A=12I+2J gives

    29t−2M_i−2M_j+M_k=2n_i n_j.
    3M_k=2n_i n_j+29t−4P/3.

These follow by multiplying, for each possible vertex color, its two class-neighbor counts. In particular P is divisible by three. For each sorted positive (n₀,n₁,n₂) summing to 99 and each possible t, fibers.py checks that each class can contain n_i integers from 0 through 7 of sum t and squared sum M_i, by exact dynamic programming. This leaves thirteen profiles.

For the refinement let m_{v,j}=Σ r_u over neighbors u of v in class j, and put ζ=exp(2πi/3), z_v=ζ^{color(v)}. Then Az=(14−3r)z pointwise. Applying the strongly regular identity gives A(rz)=(66−15r)z−(2/3)Σ_j n_j ζ^j. Thus for a point of color i the following integer must be the same for all j:

    3m_{v,j}+2n_j−(198−45r_v)·1_{i=j}.

The reason is that 1+ζ+ζ²=0 spans all rational relations of the three roots of unity. In refine.py possible r-values are removed only when the remaining points of their own class cannot have the required moments, or when these three integer sets do not intersect for the prescribed neighbor counts. Allowing values to be reused can only enlarge the sets, so rejection is sound. This removes the last profile with minimum color size 21. The rest are:

    (24,24,51)  (24,27,48)  (24,30,45)  (24,33,42)  (24,36,39)
    (27,27,45)  (27,30,42)  (27,33,39)  (27,36,36)
    (30,30,39)  (30,33,36)  (33,33,33).

## Many small words forced in the dual code

Let B_j count the words of weight j in D-perp, which contains every triangle incidence and its negative. No two graph triangles share more than one point. There are 99·C(7,2)=2079 unordered intersecting pairs. Subtracting their two incidences, with both sign choices, gives 4158 distinct weight-four words. Each sign pair is an edge and its unique triangle determines the omitted point. The 24,486 unordered disjoint pairs give four signed sums each and hence B₆≥97,944. A uniform-sign support of two disjoint triangles contains exactly those two triangles: an additional triangle would have to use two points in one and therefore be that triangle. With opposite signs the separate supports specify both triples.

Fix an unordered intersecting pair of triangles with common point h. Exactly 200 other triangles avoid all five of its points. Indeed 19 triangle lines meet each original line counting itself, and the seven through h meet both. A further line meeting both away from h is impossible: the two chosen points belong to distinct matching edges of N(h). Give the intersecting pair opposite coefficients, and the disjoint third triangle either coefficient. The signed sum has weight seven, with two points of one sign and five of the other. These four sign assignments across all choices give distinct words. The two minority points determine h by the uniqueness of the third point of their triangle. The five majority points consist of the other two original points, which form an edge with third h, and the disjoint triangle. The only triangle on those five is that disjoint triangle: a different one would require either two of its points or the original edge, whose third h is absent. Therefore B₇≥4·2079·200=1,663,200.

## Dimension certificate

Let K_j(w) be the ternary Krawtchouk polynomial of length 99, the coefficient of t^j in (1+2t)^(99−w)(1−t)^w. By character orthogonality, Σ_{x∈D}K_j(wt(x))=|D|B_j. Consequently the sum on D of

    p(w)=4474 K₂(w) +571 (K₄(w)−4158)+7 (K₆(w)−97944)
                            +11 (K₇(w)−1663200)

is nonnegative. The three constants contribute p(0)+2p(99)=21189866647950. Every projective line of D modulo its constant subspace supplies six words (take a nonconstant word, vary its sign and add a constant). For a fiber profile (a,b,c), these six contribute 2[p(99−a)+p(99−b)+p(99−c)]. Exact evaluation on the twelve profiles gives an upper bound of −101024982. It follows that |D|≤3+6·21189866647950/101024982<3^13. Thus dim D≤12 and rank N≥87.

Run `python3 certificate.py` from this directory to reproduce the checks. No floating point, external library or Lean formalization is needed.

## What equality at rank 87 would force

Apply the same argument to 29(K₄−4158)+K₆−97944. If there is no profile (24,24,51), the constants contribute 75919279590 and every six-word orbit contributes at most −880848. Thus |D|<3^12. At rank 87 there must be a coloring with two classes A,B of size 24 and one of size 51. The profile enumeration allows t=141 or 144.

For t=141 the two small classes have Σr=141 and Σr²=835. The locally allowed values in each are 4,5,6,7, and the only possible multiplicities in that order are (0,5,17,2) and (1,2,20,1). Set h=1_A−1_B. Its coordinate sum vanishes and u=(A_G+4I)h/3 is a 3-eigenvector, by the strongly regular identity. On A its values are 6−r, on B they are −(6−r), and on the large class u=0. If either small class has a score of absolute value 2, reverse u if necessary to make it positive. Its total positive mass is at most 4+2=6, so the sum of the neighbors at this point is at most 6−2=4, contradicting 3u=6. Thus both small classes must have multiplicities (0,5,17,2).

The positive support now consists of five points in A having r=5, and two in B having r=7. All seven have at least three positive neighbors. The last two are nonadjacent (no monochromatic line through either), and the neighbors of either among the five are independent. Indeed joining two of them would produce a triangle with two colors. The two subsets have intersection at most two. Enumerating the 1024 simple graphs on five points and the two allowable subsets gives no seven-point configuration of minimum degree three satisfying the Conway pair upper bounds. The enumeration in smalltype.py works with labeled graphs, two distinct subsets of size at least three, rejects excess codegrees before and after extension, and has no isomorphism or solver dependency. This contradiction excludes t=141.

For t=144 each small class has Σr=144 and Σr²=864; zero variance forces r=6 throughout. Each of these classes consequently consists of eight disjoint triangles, and the bipartite graph between them is 6-regular. The difference of their indicators is a −4 eigenvector. Thus either rank over F3 is at least 88 or such a pair of disjoint 24-point sets exists. Run `python3 extreme.py` to replay the arithmetic and the finite exclusion.

## Consequence for integer and other finite-group labelings

The finite abelian group of formal point labels modulo relations that the three labels on each triangle sum to zero is Q = Z^99 / N Z^231. Its possible elementary divisors are only 2, 3 and 5, each to the first power. To see this, NNᵀ has eigenvalues 21,10,3 with multiplicities 1,54,44. By Cauchy–Binet, the square of the order of Q divides det(NNᵀ)=21·10^54·3^44: the index of the column lattice divides every maximal minor. In particular there is no 7-primary part. The all-ones vector has order dividing seven in Q because the sum of all triangle columns is 7·1, so its image vanishes. Now

    NNᵀ(6I−A)=(7I+A)(6I−A)=30I−2J

implies that 30 annihilates all of Q. Thus Q is a direct sum of binary, ternary and quinary vector spaces, with the corresponding ranks equal to the nullities of Nᵀ over the three fields. The determinant gives the quinary rank at most 27. Combining this packet with the preceding binary result gives binary rank ≤11 and ternary rank ≤12. The ternary rank is at least one because the constant labelings are admitted. Consequently any triangle-sum labeling into any abelian group is entirely determined by its elementary 2-, 3- and 5-torsion components.
