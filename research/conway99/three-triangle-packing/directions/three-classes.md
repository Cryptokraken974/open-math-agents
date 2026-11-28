# Three square-opposition classes would have maximum degrees 4, 4, 7

This section assumes the degree-range result in README.md. The two other ingredients used here are the SRG identity and the divisibility of the number of rainbow triangles by seven, proved by the skew-commutator argument in the [rainbow-triangle trace proof](../rainbow/README.md).

Let there be three classes with maxima m_i and Laplacians L_i. Every class has marks of degrees m_i and m_i−1, and each m_i≥4. Let W_i be the set of smaller-degree vertices and w_i its cardinality. At each vertex exactly h=Σm_i−14 classes have a deficit. The previous mixing bound gives w_i≤9m_i. Hence 99h≤9(14+h), so h=1 and the W_i partition the vertices. The possible triples of maxima are (4,4,7),(4,5,6),(5,5,5). The triangle identities imply every triangle of mixed vertex types has edge classes equal to the types of the opposite vertices. Indeed the three unit indicator vectors for the edge classes minus the unit vectors for the opposite vertex types must be identical. A nonzero common difference determines both of the unit vectors, forcing all types identical. A homogeneous triangle has its three edges in one class.

## Second moments and triangle transfers

Let T_ij for i distinct from j be the number of homogeneous type-i triangles with edge class j. Write T_i=Σ_{j≠i}T_ij and T'_i=Σ_{j≠i}T_ji. For any point x write k_i(x) for its number of full neighbors in W_i. At x in W_i use a_x for the number of the T_i triangles through x. At x outside W_i use b_x for the number of the T'_i triangles through x. Then k_i(x)=m_i−1+2a_x within W_i and k_i(x)=m_i−2b_x outside, by counting within each triangle through x. In particular 9(m_i−4)≤w_i≤9m_i from mixing on W_i and its complement, and w_i≡m_i mod 14 by counting marked edge ends. The number E_i of induced edges of W_i equals w_i(m_i−1)/2+3T_i. Counting cross edges gives 6(T'_i−T_i)=99m_i−15w_i. The common-neighbor condition gives

    Σ_x k_i(x)(k_i(x)−1) = 2w_i(w_i−1)−2E_i.

For a family of T triangles, incidence multiplicities c_x obey Σc_x=3T and Σ binom(c_x,2)≤binom(T,2), because distinct triangles share at most one point. The companion finite calculation enumerates all feasible first and second moments using these inequalities and maximum degree fourteen. For readers wishing to reproduce it independently, start a set of pairs at {(0,0)}. At each of w_i positions append (a,binom(a,2)), for integers a≥0 with m_i−1+2a≤min(14,w_i−1). At each of 99−w_i positions use the analogous values for b with 0≤m_i−2b. Retain sums and test the displayed equations, both intersection bounds and the mixing bound 18E_i≤w_i(27+w_i).

For distinct i,j write E_ij for the number of cross edges. At a type-i point, b for class j counts exactly the homogeneous type-i triangles colored j there. Hence

    E_ij=w_i m_j−6T_ij=w_j m_i−6T_ji.

An additional congruence controls the transfers. The projector onto the 3-eigenspace of the full adjacency matrix is (A+4I−2J/11)/7. The integral operator L_iL_j commutes with A and kills constants, so its trace on that rational eigenspace is a rational algebraic integer. Thus tr((A+4I)L_iL_j) is divisible by seven. Direct expansion gives tr(L_iL_j)=Σd_i d_j and tr(AL_iL_j)=−2Σd_i d_j+E_ij. In the latter expression the positive term counts closed three-step walks using an i-edge followed by a j-edge, each such triangle corner once. Within a mixed triangle these pairs correspond to pairs of types i,j, while a homogeneous triangle contributes none. Thus T_ij≡m_i m_j mod 7 using w_i≡m_i mod 14. Applying this to both other classes shows T_i≡m_i(1−m_i) mod 7.

The finite integer calculation leaves exactly the following transfer matrices and size triples, up to simultaneous relabeling. Their entries are listed by rows, with zeros on the diagonal.

| m | w | Transfers |
| --- | --- | --- |
| 4,4,7 | 18,18,63 | (0,2,0), (2,0,0), (21,21,0) |
| 4,4,7 | 32,32,35 | (0,2,14), (2,0,14), (0,0,0) |
| 5,5,5 | 33,33,33 | (0,4,4), (4,0,4), (4,4,0) |

## Removing the equal-valency case

Suppose m_i=5 for all three. Fix a class, m=5, t=33, T=T'=8. Let F be the number of wholly low triangles marked in this class, where low means in W_i. Write S_j=t(m−1)^j+(99−t)m^j, K=t(m−1)/2−3F for triangles with exactly two lows, C=K+3(F+T') for the number of triangle corners having two marked sides, and R=F+T' for wholly marked triangles. For the class Laplacian L, the trace of (A+4I)L³ is

    2S_3 − P + 9S_2 + 2S_1 + 2C + V − 24R,
    P=m²S_1−2m(m−1)t+6F,
    V=2[K(3m−2)+9(m−1)F+9mT'].

To derive it, tr L³=S_3+3S_2−6R. Unlike a simple marked-degree moment, tr(AL³) involves the full adjacency A. The terms with two diagonal degree factors sum to −2S_3−P, since P sums d_x d_y over oriented marked edges, and a marked low-low edge lies in one of the F triangles. The terms with one diagonal degree factor sum to V, weighting each triangle corner with two marked edges by twice the sum of its three degrees. The other term is −tr(AB³) with B the marked adjacency. Every simple four-cycle in this graph is induced, and opposite edges have the same class. Three marked steps closing into a four-cycle therefore imply all four are marked. The backtracking cases have the same property, so tr(AB³)=tr(B⁴). A two-edge marked wedge either belongs to a triangle corner or to a unique wholly marked square, giving 4Q=Σbinom(d_x,2)−C for the number Q of these squares. The fourth trace is then 2S_2−S_1+8Q=3S_2−2S_1−2C as used above. The integer restriction to the 3-eigenspace therefore makes the displayed expression divisible by seven. Substitution gives F≡5 modulo seven for every class.

The total rainbow triangles are 231−Σ(T_i+F_i)−Σ[w_i(m_i−1)/2−3F_i], since each two-type triangle has one repeated type. Here this is 9+2ΣF_i≡4 modulo seven. The companion skew-commutator theorem requires divisibility by seven. This excludes (5,5,5).

Thus three classes require exactly one of the first two rows of the table. Neither of those cases is excluded by the moment argument. The proof is written mathematics with a finite integer enumeration. No formal Lean verification is claimed.

The [eighteen-vertex census](case18/README.md) excludes the first row by testing its cubic induced skeleton and all compatible outside neighborhoods. Therefore, if three square-opposition classes exist, only the 32,32,35 row survives. The general case of one or two classes is still open.
