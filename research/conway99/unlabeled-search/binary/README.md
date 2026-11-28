# At least eight binary dimensions in the sixty-vertex far graph

Suppose a Conway graph exists. Fix one triangle with near fibers R,U,V, twelve vertices apiece. Label these fibers so r_p is adjacent to both u_p and v_p. Every far vertex has exactly two neighbors in U and two in V. Write A,B for these 60-by-12 pair-incidence arrays, W=A−B and C=A+B. C is already explicitly determined by the labeled eight-regular far graph D in the preceding round.

**Theorem.** Over the two-element field, C and W have the same rank, and it is at least eight. The real rank eleven was previously proved. The bound of eight is an unconditional exclusion incorporating a small finite census. There is a rank-seven example satisfying the weaker pair and incidence caps, supplied as a check.

## Four-label dependencies force two-factor geometry

Let K be the right kernel of C modulo two. It contains the all-ones vector. For each label p, T_p is the set of rows where C_xp is odd. The two near points u_p,v_p each have ten far neighbors. Since they share r_p, they have at most one far neighbor in common, hence |T_p| is 18 or 20. For p≠q the two same-color pairs have at most one common far neighbor each, and the two cross pairs at most two each. Thus |T_p intersection T_q|≤6.

For a word with support S in K, every row has even total intersection with these support columns. At a row meeting t columns of S we have t≤2 binom(t,2) for even t. Summation gives 18|S|≤2·6 binom(|S|,2). In particular the minimum nonzero weight is at least four. When |S|=4, all inequalities are equalities. Every p in S has exactly one double row (C_xp=2), each pair p≠q in S has the full six odd intersections, and no row meets more than two of the odd supports.

On S, each same-color pair therefore has one far common neighbor and its central neighbor, so it is nonadjacent. A cross pair u_p,v_q with p≠q in S has two far common neighbors and is nonadjacent. For p=q, the far double row and r_p exhaust its two common neighbors and again it is nonadjacent. None of these cross pairs may have an additional common neighbor in either U or V.

Let m_u,m_v be the internal near matchings and f the matching from U to V. On U union V these form a two-factor. Each cycle alternates an internal edge with a crossing edge, and an even number of crossing edges is needed, giving cycle lengths divisible by four. In this two-factor the eight points X={u_p,v_p:p in S} are independent. Their 16 outgoing incidences have distinct outside endpoints. In U, for example, an endpoint receiving two would be adjacent internally to a member of U_S and by a crossing edge to a member of V_S, giving the forbidden common neighbor. Hence every outside point has exactly one neighbor in X. Around each cycle every third point must be in X. Each length is divisible by twelve; the only possibilities are one cycle of length 24 or two cycles of length 12.

If two distinct four-supports intersect, their selected phases agree on at least one such cycle. The number of common selected points over both layers is therefore at least four and a multiple of four. Thus the supports meet in two labels. Their symmetric difference is a third four-support. The three supports together put *every pair* of their six labels Q in some four-support. As above, m_u and f carry Q into its six-label complement, hence onto that complement. Therefore f(m_u(Q))=Q, supplying a forbidden two-step near path between a U label of Q and a V label of Q. This proves that different weight-four supports are disjoint. If any one exists, the two-factor restriction holds for the chosen triangle.

There is also a necessary unmodded row constraint. With S of size four, exactly 36 far rows have two odd columns of S, because the six pairs occur six times each. There are four distinct further double rows, one for each p in S. A double at p cannot coexist with any incidence at q in S distinct from p: even one such row would add to an already saturated pair of columns, which allow six total signed common occurrences. The four double rows are distinct for the same reason. Thus each of forty far points sees two points of X, and the other twenty see none. Write O for the twenty and f_S(x)=|x intersection S| on the far edge labels. For the full adjacency H, H1_X is (0,4,4) on the center, 2·1_S on R, the complement-of-S indicator on each of U,V, and 2(1−1_O) on the far layer. At a far x, substituting in (H²+H)1_X=12·1_X+16·1 gives the exact identity

    D 1_O = 2·1 + f_S.

The same identity at r_p gives that the endpoint degree of p within O is 3+[its mate in S]. Thus O, viewed as twenty edges on twelve labels, spans 26+|S intersection mate(S)|/2 edges in D. When three disjoint weight-four supports partition the labels, their three O sets partition the far vertices: each row uses four incidences from U,V and for each support the count is zero or two.

## A short bound independent of the census

If K had dimension at least six, choose a six-dimensional subcode containing 1. The nontrivial weights range from 4 through 8 and are complement-symmetric. Let a,b be its counts of weight 4 and 5. Then a+b≤31. If generator columns i and j coincide, their pair is orthogonal to the whole subcode. Counting such pairs by the identity that the sum of a nontrivial binary character over a finite vector space vanishes gives their number as (4a+b−60)/16. To see this directly, sum ((12−2w)²−12)/2 over all 64 words of weight w counted with multiplicity, then divide by 64. Nonnegativity and a+b≤31 force a≥10, contradictory even to the weaker packing bound of nine four-supports meeting pairwise in at most one label. This proves binary rank at least seven by counting alone.

## Ruling out a five-dimensional subcode

Even if K has larger dimension, it suffices to rule out a five-dimensional subcode containing 1. Choose five independent coordinate columns and apply a change of basis to put them in systematic form I_5. Each other column must then have odd weight, since the sum of the five rows is 1. Sort the remaining seven column vectors: 170,544 multisets of seven vectors among sixteen odd vectors. Enumerate the 31 nonzero words, retaining minimum weight at least four and disjoint weight-four supports. Exactly 855 systematic representatives pass. Projecting each odd column to four bits gives a point of affine four-space over F₂; its fifth bit is forced by parity. Any affine change on that space lifts to an invertible linear transformation of the full five-dimensional column space preserving the all-ones codeword, since points lie in an affine hyperplane disjoint from the origin. Grouping the histograms of points under affine transformations gives three classes. The program uses only explicit invertible transformations; all original multisets are covered.

Each label now has a fixed binary vector c_p. Every far row selects a plus pair {p,q} and a minus pair {r,s} with c_p+c_q=c_r+c_s over F₂. The plus pairs run precisely once through all pairs other than m_u, since a nonmatched U pair shares its center and has no near common neighbor. The corresponding statement holds for m_v. In particular the two omitted six-edge matchings must have the same multiset of binary sums. Both must avoid all within-four-support pairs. Enumerate such ordered pairs of matchings.

For a crossing permutation f let F[p,q]=[q=f(p)], and let M_u,M_v be the internal matching matrices. The exact cross-fiber common-neighbor equations read

    Aᵀ B = 2J − I − F − M_u F − F M_v,
    Aᵀ A = 9I + J − M_u,     Bᵀ B = 9I + J − M_v.

The diagonal I in the first formula counts the r_p witness. For the 12-by-5 matrix c with rows c_p, Ac=Bc modulo two. Left-multiply by Aᵀ or Bᵀ. The first consequence is

    c_f(p) + c_f(m_u(p)) + c_m_v(f(p)) + c_m_u(p) = sum_q c_q,

and the reverse condition exchanges colors and f with its inverse. Enumerate f by the two images of each internal U matching edge. Impose that every four-support selects every third point of the 24-point two-factor as proved above. The three code classes have respectively 27,336, 14,208 and 13,056 ordered pairs of internal matchings at the preceding stage. After both binary equations there are zero, zero, and 768 possible triples. All twelve columns in the surviving code are distinct; permutations preserving this code and exchange of U with V split the triples into two classes of sizes 576 and 192.

For each, enumerate allowable rows (one unmatched plus edge, one unmatched minus edge, equal binary sums). Each unmatched edge must occur once in its own color. At each p,q the number of such rows with p positive and q negative is the prescribed entry of AᵀB above. The code makes one binary variable per admissible row and imposes these cardinalities. Each branch enumerates all ways to meet one equality after applying entries forced by zero or full quotas. The two systems fail in 36 and 131 recursive calls. Thus a five-dimensional subcode is impossible and rank over F₂ is at least eight.

## An integral check on eleven far rows

Since W has integer rows of coordinate sum zero, all rows lie in the root lattice A_11. A basis is e_i−e_12, i=1,...,11, with inner product matrix I+J of determinant twelve. Consequently for any index sets I,J of eleven rows in the known signed Gram G=WWᵀ, det(G[I,J]) is twelve times the product of the two integral row-coordinate determinants. Every principal order-eleven minor is twelve times a square. In particular the finite-field ranks of G modulo two and three are both ≤10. The mod-two upper bound is already automatic for G constructed from a regular candidate, since G=CCᵀ modulo two and C has even rows. The integer square-class test also applies to smaller selected row families when they are already known to span: take a full independent set of eleven rows.

## Replay

Run `python3 replay.py` with a C++17 compiler. It generates the code types, the scaffold classes, and the two exact integer contradictions in a temporary directory. Results are in results.txt. As a positive control for the looser incidence conditions it reads a list of sixty selected edge pairs and verifies rank seven, uniqueness in each color, all label counts and the basic same/cross color caps. That list fails the full near scaffold constraints and is not a Conway construction. The rank-eight theorem combines a written mathematical argument with direct finite enumeration. It has no Lean formalization.

## When the binary rank must be at least nine

A rank-eight example of the full two-fiber relaxation is supplied in rank-eight-control.json. It realizes every unmatched pair exactly once on both sides and the exact cross counts for concrete internal and crossing matchings. Its binary signed rank is eight. The specific example cannot extend to the third fiber, as the final certificate below shows.

If K has no weight-four support, the true binary rank is at least nine. A hypothetical rank eight would give a four-dimensional binary kernel containing the all-ones vector and with minimum nonzero distance at least five. As above its columns are points in affine three-space, with multiplicity, and can be represented by the eight odd vectors in F₂⁴. Let b denote its number of words of weight five. Exactly 2b words have odd weight, so b is zero or four. The count of identical unordered column pairs, obtained by averaging ((12−2w)²−12)/2 over the 16 words, is 3+b/4. Twelve points in eight slots yield at least four identical pairs. Thus b=4 and exactly four slots contain two points, with the others occupied once. The four doubled points cannot form an affine plane: its complementary plane would give a word of weight four. Hence they form an affine basis, equivalent to {0,e₁,e₂,e₃} in affine three-space.

The same near matching sieve now takes just this one column multiset. It tests 924,747 ordered matching pairs, finds 153,600 crossing permutations satisfying the forward binary equation and zero satisfying both equations. This proves the conditional lower bound. Whenever the two-factor on the 24 near points has a cycle length other than twelve or twenty-four, a four-weight relation was proved impossible and this lower bound applies. In particular a 3-by-3 rook grid containing the chosen triangle gives a four-cycle on the two corresponding near fibers. The statement does not assume any triangle lies on such a grid.

## The rank-eight control fails at the third near fiber

Fix the sixty rows, U and V matchings, and crossing permutation f in rank-eight-control.json. A third-fiber point r_p with hypothesized internal mate r_q requires a ten-element far neighborhood E_p. For each i its intersections with the far neighborhoods of u_i and v_i must have sizes

    2 − [i=p] − [i=q] − [m_u(i)=p] − [f(i)=p],
    2 − [i=p] − [i=q] − [m_v(i)=p] − [f(p)=i],

respectively. The first subtraction accounts for adjacency, and the remaining three subtract the possible shared neighbors in R, the same named fiber, and the opposite fiber. The 24 counts are exact cardinality constraints on sixty binary row choices. Enumerate all their solutions for each ordered pair (p,q), p distinct from q. To select compatible columns, choose the first unused label p, branch on its unused mate q, on one candidate for E_p and one for E_q, and require the two columns to be disjoint. All intersections with previously assigned columns must have cardinality one. These requirements follow from the common center of distinct R points. All arbitrary matchings and column choices are covered. The column enumeration returns 984 candidates in all. The matching search terminates with zero completions after 198 nodes. An extension of this particular 60-row assignment is impossible. Other rank-eight assignments remain open.
