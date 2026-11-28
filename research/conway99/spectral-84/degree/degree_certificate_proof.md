# Maximum degree at the 687-edge threshold

**Claim.** Let G be a simple graph on 99 vertices. Suppose distinct vertices have at most two common neighbors, and adjacent vertices have at most one. If G has at least 687 edges, its maximum degree is at most 14.

For m≥690 this follows from the locally Lean-checked inequality in All.lean. The following exact finite argument covers m=687,688,689. Its arithmetic is verified by a short Python verifier using integer multipliers. It is separate from the Lean theorem.

Let h=693−m, let A be adjacency, c=A², e_i=d_i−14, t_i=196−sum_{j in N(i)} d_j, and T=sum_i t_i. Each t_i is a sum of nonnegative deficits 2−A_ij−c_ij over j≠i. The identities sum e=−2h, T+sum e²=56h, and (At)_i=196e_i+14t_i−(ce)_i follow by summing degrees. Hence

    54h−183e_i = (T−(At)_i) + 14t_i + sum_{j≠i} e_j(e_j+1−c_ij).

Every term on the right is nonnegative, by integrality of e_j and c_ij between 0 and 2 for j≠i. In particular for h=4,5,6 every e_i≤1. Assume p>0 vertices have e_i=1 (the high vertices). On low vertices put q=−e_i>0. Write Q=sum q=p+2h, W=sum q², and k=54h−183. Then T=56h−p−W. The number r of high neighbors of a low vertex is at most min(p,14−q).

For each high vertex i the equation t_i=−14e_i−sum_{N(i)}e_j≥0 gives sum_{low in N(i)}q≥14, so p≥14−2h. Also i has 15 neighbors and each is low or has a low neighbor. Indeed an ordinary or high neighbor x of i has a positive term e_i among its neighbors and needs a low neighbor to keep t_x≥0. Each low j covers at most A_ij+c_ij≤2 of these neighbors. There are therefore at least eight low vertices.

The displayed deficit identity at any high i yields (T−(At)_i)+(W−Q)≤k. In particular W≤Q+k, each q(q−1)≤k, and W≤56h−p by T≥0. Cauchy gives Q²≤(99−p)W. Summing the same inequality over high i gives

    sum_j (p−r_j)t_j + p(W−Q) ≤ pk,

where r_j counts high neighbors for ALL vertices here. Every t_j≥0. Restricting the sum to low vertices gives the necessary inequality with t_j replaced by max(0,14q_j−r_j). If p≥15, all r_j≤15 and we additionally get (p−15)T ≤ p(k−W+Q), i.e.
    
    15 W ≤ 840h−198p+2p².

Since W≥Q, some values of p are immediately inconsistent. We may also discard p if Q²>(99−p)min(56h−p,Q+k).

It remains to consider the counts n[q,r] of low vertices of each type. They are nonnegative. The remaining necessary inequalities are exactly those encoded in verify_degrees.py: sum q n=Q; sum q² n≤min(56h−p,Q+k); 8≤sum n≤99−p; sum q r n≥14p; sum r n≤15p; and sum r(r−1)n≤2p(p−1). The last bound counts ordered pairs of high vertices with a common low neighbor. The preceding summed deficit inequalities are also included.

Split according to the largest r. Either all r ≤ min(13,floor((p+2)/2)), or a maximal r above that threshold occurs at least once. In the latter case at most one low vertex has r>p+2−rmax since two distinct low vertices share at most two high neighbors. The upper bound 13 is valid because q≥1. This covers all integer profiles.

For each resulting linear system the certificate gives nonnegative integer multipliers. The combined left-hand side is a nonnegative combination of n[q,r]; the combined right-hand side is strictly negative. The verifier enumerates every h, p and rmax, reconstructs all coefficient inequalities, and checks these contradictions by exact arithmetic. It requires only Python 3.

    python3 verify_degrees.py

This excludes degree 15 in all admissible graphs with 687 through 689 edges. It does not assert that a 687-, 688- or 689-edge example can be completed, or construct any such dense packing.
