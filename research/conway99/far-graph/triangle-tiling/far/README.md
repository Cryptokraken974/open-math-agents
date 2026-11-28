# A 60-vertex induced graph uniquely determines a Conway 99-graph

**Theorem.** Let F be the complete graph on twelve specified labels with the six mate edges deleted. Given an 8-regular graph D on the 60 edges of F, one can decide deterministically if D is the far graph of a Conway 99-graph with those labels. If so, the entire completion is uniquely determined up to interchanging the other two vertices of the chosen central triangle. The reconstruction uses finite counting, sign propagation in twelve auxiliary graphs, and exact linear algebra. No near-vertex adjacencies, incidence tables or signs have to be guessed.

Consequently existence is equivalent to finding a single labeled 8-regular graph D that passes this deterministic test. The initial 60-vertex graph and its labeling remain unknown. In particular the theorem does not claim the unlabeled far graph determines a completion independently of the label assignment.

## The first fiber and the combined incidence of the other two

Pick any triangle with vertices r, u and v. Their sets of 12 other neighbors are disjoint and form the near fibers N_r, N_u and N_v. Each near vertex sees one near point of each color: its own fiber contributes its internal matching, and its one neighbor in another fiber follows by counting common neighbors with the other central vertex. Thus the near graph is cubic. Every far vertex has precisely two neighbors in each near fiber and eight neighbors in the far graph D. Each near vertex sees ten far vertices.

Label the twelve points of N_r by 0,...,11 with mates 2i,2i+1. The sixty far points are canonically the nonmate pairs x from N_r: their neighbor pair in N_r cannot be matched (r already supplies a shared neighbor). Each nonmate pair has exactly one common neighbor besides r, which is not in N_r since it is matched; it cannot lie in either other near fiber since those vertices have just one N_r-neighbor. Write E for this fixed 60-by-12 array of pair indicators. Index the other two fibers with the same labels, so u_p is the unique near neighbor of p in N_u, and v_p its unique near neighbor in N_v.

Let A and B be the unknown 60-by-12 zero-one far incidence arrays of N_u and N_v. Each has row sum two. For x a far point and p a label define

    C_xp = 2 − [p or its mate occurs in x] − # {y in N_D(x) : p occurs in y}.

This is necessarily C=A+B. Indeed x and p must have 2−[p in x] common neighbors. Among N_r their only possible common neighbor is the mate of p. Among far vertices the common-neighbor count is the displayed D-count, and among the other two near fibers the only possible common neighbors are u_p,v_p. Reject C outside {0,1,2} or a row sum other than four. The target sizes already force row sum four for 8-regular D.

Set W=A−B. A column entry C=0 or 2 forces the signed entry to be zero; C=1 allows −1 or +1, and each signed row sums to zero. Thus a row has one, two or six options. Write W_x for the corresponding row vector. The common-neighbor counts on all far pairs, including their degree on the diagonal, give

    E Eᵀ + A Aᵀ + B Bᵀ = 12I + 2J − D² − D,
    G := 2(12I + 2J − D² − D − E Eᵀ) − C Cᵀ = W Wᵀ.

Every entry of G is computed from D. No split choices entered this formula.

## Restrictions on the 60-vertex graph before reconstruction

For each far vertex x, its eight neighbors, viewed as edges of the twelve-label graph, have degree at most one on x’s two labels and their mates and at most two elsewhere. Those eight edges therefore form exactly four path components (isolated labels count as paths) and possibly additional cycles. This follows from C≥0 and the identity n−e=12−8=4 for a disjoint union of paths and cycles.

The ten far points containing a fixed label p induce either five independent edges or four independent edges plus two isolates. Indeed a point x containing p has degree 1−C_xp inside that star. The edge p–u_p has exactly one common neighbor, either v_p if u_p and v_p are adjacent or a single far point containing p. The same holds with the two colors exchanged. In the latter case their far neighbors containing p are distinct since C_xp≤1 there.

There is also a linear filter on the full set of far edges. Let M be the twelve-label mate permutation, M_u,M_v the matchings in the other near fibers, and F their crossing permutation. Then

    P=Eᵀ D E + 6(I+M) − 14J = M_u + M_v + F + Fᵀ.

In particular P is entrywise nonnegative with row sums four and diagonal in {0,2}. These inequalities depend linearly on D, applying before any Gram calculation. For example for distinct nonmate p,q the count EᵀDE_pq is at least fourteen. For the proof sum the elementary mixed-pair formulas for both colors from the final reconstruction below and use EᵀE=9I+J−M. In valency k the coefficients 6 and 14 become k−8 and 2k−14.

## Rank exactly eleven, with sharp-form spectral constraints

The rank is at most eleven from W 1=0. A necessary stronger test is that G has exactly eleven nonzero eigenvalues and every such eigenvalue is in [12,49/2]. To see this, put T=[E A B]ᵀ (36-by-60), denote the cubic near adjacency by N, and let Z be its 3-by-36 color incidence. The near-pair equation gives TTᵀ=12I+2J−N²−N−ZᵀZ. For any centered real column h on the twelve labels, extend it to the vector z=(0,h,−h) on the three near fibers. Then Tᵀz=Wh. The N_r component of Nz is zero because each p has precisely the other-fiber neighbors u_p and v_p. On the remaining 24 coordinates, multiplication for this vector uses the induced 2-regular graph P: one neighbor within its own fiber and one across the pair of fibers. Consequently

    ||Wh||²=12||z||²−z_*ᵀ(P²+P)z_*,       z_*=(h,−h).

Every eigenvalue of P lies in [−2,2], making the eigenvalues of P²+P lie in [−1/4,6]. Since ||z||²=2||h||², the two-sided estimate and rank follow. This interval is a necessary bound; attainment of either endpoint by a Conway graph is not claimed.

## All signed entries are forced by D

Write S_x for the support of W_x, known from C, and T_p={x:p in S_x}. The near vertices u_p and v_p have a common neighbor p and can therefore have at most one far neighbor in common. Each has ten far neighbors; in W the common ones cancel. Thus |T_p| is 18 or 20.

For x,y in T_p, the computable equality

    |G_xy| = |S_x intersect S_y|

holds precisely when all overlapping coordinatewise sign products have the same sign. In this case the nonzero sign of G_xy is the product W_xp W_yp. Form a graph J_p on T_p, inserting exactly these edges with their signs.

To prove that every J_p is connected, in a true completion orient each signed row in T_p independently so its p-entry is positive, solely for counting. For any q different from p, at most two rows in T_p have normalized sign + at q: both known memberships must belong to N_u or both to N_v. The same-fiber near pairs u_p,u_q and v_p,v_q each have one common neighbor already in the central triangle and so allow at most one far common neighbor. At most four rows in T_p have normalized sign − at q: each of the two cross-fiber pairs admits at most two far common neighbors. These counts are invariant under the temporary sign normalization.

In a chosen weight-four row, the other three nonzero entries consist of one positive and two negatives. Every distinct nonneighbor in J_p must oppose the row at some other common coordinate: at p the sign product is already positive. At most 4+2+2=8 rows can oppose these three signs. For a weight-two row the unique other sign is negative and at most two rows can oppose it. Hence every vertex of J_p has at most eight nonneighbors. Two components would each have at most eight points outside itself, incompatible with the at least eighteen vertices of J_p. This gives connectivity in every actual completion.

Propagating the edge products in J_p determines its whole column up to one sign. Reject a sign conflict or a disconnected graph. Write Z for one arbitrary choice of orientation for each propagated column. Then the true W must be Z diag(e) for a twelve-entry vector e of signs. The condition of row balance gives Z e=0. Since W has rank eleven, Z has nullity one, so e is determined up to a common reversal. Reject if there is no generating null vector whose entries all have equal nonzero absolute value. Check the reconstructed W against G, its prescribed support and its per-row balance, and compute A=(C+W)/2 and B=(C−W)/2. The remaining common reversal exchanges A and B, which simply swaps the central vertices u and v and their fibers. With T=[E A B]ᵀ the whole near–far incidence is now determined.

This argument also works for the known valency-22 analogue, with |T_p| equal to 34 or 36. The bounds two, four and eight above do not depend on the valency. In the 243-point positive control every one of its twenty column graphs has minimum degree 27.

## Independent cross-checks for the signed lift

Two other exact methods in the audit code recover the same control. First write b_xp=1 for the negative sign. On an overlap S=S_x intersect S_y, the number of opposite signs is (|S|−G_xy)/2. Its parity gives a linear equation sum_{p in S} (b_xp+b_yp) = (|S|−G_xy)/2 modulo two, together with the row parities required by balance. The 243-point control has 720 binary variables and rank 719 in this system.

Second, if each G[T_p complement,T_p complement] has rank one below full signed rank, im G has only a single line supported on T_p. Normalizing those lines and imposing row balance is another reconstruction. All twenty complementary ranks in the control are eighteen, with full rank nineteen. The sign-propagation theorem itself requires neither alternative rank test.

## The final 36-vertex adjacency is forced

All near edges can be decoded by integer counts. For p≠q in N_u, no near point sees two members of one fiber, since each within-fiber or between-fiber near graph is a matching. The common center u accounts for one common neighbor; the rest are counted by (AᵀA)_pq. Consequently the within-fiber adjacency is

    [u_p adjacent u_q] = 1−(AᵀA)_pq,

and similarly with B for N_v. The results must be perfect matchings, written m_u and m_v. In N_r the matching m_r was fixed with the input labels and the matchings from N_r to the other two fibers pair p with u_p and v_p by construction.

Only the crossing between N_u and N_v remains. For p in N_r, compare its common-neighbor count with u_q, adjacent to p precisely if p=q. They have no central common vertex. Their possible common vertices within the first, second and third near fibers are respectively the mate of p (possible exactly when q=m_r(p)), u_p (possible exactly when p=m_u(q)), and v_p (possible exactly when it is matched to u_q). Their far common neighbors are counted by (EᵀA)_pq. Therefore

    [v_p adjacent u_q] =
        2 − [p=q] − [q=m_r(p)] − [p=m_u(q)] − (EᵀA)_pq.

Every edge of the full graph is now prescribed. Reject nonbinary values and check all final degrees and all common-neighbor counts directly; these final checks give sufficiency. Necessity has been proved at each stage. As an independent check the control also implements the [earlier algebraic reconstruction](https://github.com/Cryptokraken974/open-math-agents/blob/d065a056c7a4734c0785d166988a3cb6d0cdc485/research/conway99/spectral-84/triangle/reconstruction.md) using an exact inverse on the image of the near-to-far incidence.

## Reproducibility and positive control

From this folder, run `python3 control.py`, `python3 unseeded_control.py` and `python3 independent_overlap.py`. The last implementation independently computes all residuals, exact-overlap sign relations and the final sign kernel. It restores both original signed-fiber arrays on the positive control and rejects a degree-preserving two-edge switch on the same far graph. The scripts use standard Python and exact rational arithmetic. To try a candidate use `python3 solve.py candidate.json` with `{"valency":14,"edges":[[v,w],...]}`, where indices are the nonmate pairs in lexicographic order. Every completion step is deterministic. The reconstruction tests the Gram and the final graph directly. A malformed incidence is rejected.

As a positive control the program independently constructs the 243-point ternary graph with parameters (243,22,1,2) and verifies every pair. For degree 22 the far graph has 180 vertices, the three fibers have 20 vertices each and its signed rank is 19. The same derivation uses 20I in G in place of 12I and the signed spectral interval [28,81/2]. In reconstructing the near graph the kernel outside the contrasts has neither of its possible eigenvalues 4,−5 in a cubic spectrum, so it is zero; the displayed reconstruction formula still applies.

* The anchored control extracts **only 19 signed rows** (six options each) and the labeled D. All other 161 signed rows and all final edges are exactly the original labeled graph.
* The unseeded control provides **only the labeled far graph**. Sign propagation and the common-neighbor equations recover the full 243-point graph up to the single central interchange, with edge-for-edge equality and all 29,403 unordered pairs checked.
* These are exact numerical and algebraic controls. The mathematical reduction has not been formalized in Lean, and no degree-14 witness was obtained.
