# A cubic trace and the number of triangles through three different parts

Use the notation of README.md. Let R count all-marked triangles in the full graph and Q all-marked induced squares. Every two marked edges from a point that do not close in a full triangle lie in a uniquely determined square of the full graph. Both opposite edges have to be marked. Consequently, writing b₂(T) for the number of pairs of marked edges in the triangle T,

    4Q = Σ_x binom(d_x,2) − Σ_T b₂(T).

There is a second way to impose integrality of the restricted traces from the previous proof. In general put S_j=Σ d_x^j, W_d=Σ_{xy marked}d_xd_y, and D₂=Σ_T b₂(T)(Σ_{x∈T}d_x). Expanding L=D−B with D=diag(d) gives

    tr((A+4I)L³) = 2S₃+10S₂+2b−2W_d+2D₂−8Q−24R.

Indeed tr L³=S₃+3S₂−6R. In tr(AL³), the three expressions with a single B are −2S₃−2W_d (A has zero diagonal). The three expressions with two Bs give 2D₂, by choosing the center of a marked two-edge walk in a triangle. The last term is −tr(AB³)=−(2S₂−2b+8Q): the two possible repeated-vertex classes each contribute S₂ walks, with 2b counted twice. The remaining 4-cycles have all four sides marked, and each has eight orientations/basepoints. The cubic trace is divisible by seven, since it is seven times the trace of L³ on the 3-eigenspace and L kills constants.

For two consecutive marked degrees m−1 and m, let r count monochromatic marked triangles within the low set, h those within the high set, and M triangles with two lows and one high. In terms of the w low vertices, their internal full-graph edge count f, and their cut c=14w−2f,

    M=((m−1)w−6r)/2,       h=(m(99−w)−c)/6,
    W_d=b m²−m(m−1)w+3r,
    D₂=M(3m−2)+9(m−1)r+9mh,   R=r+h.

The first equality counts marks at low points: the mixed triangles with two lows contribute two such incidences; the all-low marked triangles contribute six. For W_d, the only marked low-low edges are the 3r sides of the latter triangles. The formula for D₂ follows by inspection of each triangle type.

| m | w | f | Admissible r from the cubic trace | h | Q |
| --- | --- | --- | --- | --- | --- |
| 4 | 18 | 33 | 4 | 23 | 111 |
| 4 | 32 | 96 | 4 | 2 | 111 |
| 5 | 33 | 90 | 5, 12, 19 | 8 | 192 |
| 7 | 35 | 105 | 0 mod 7 | 28 | 420 |
| 7 | 63 | 315 | 0 mod 7 | 0 | 378 |

In the three-class partition let r_i denote these all-low own-color triangles for class i. Every triangle with two vertices in part i and one outside contributes two marked incidences at the low vertices of that marking. There are M_i=((m_i−1)w_i−6r_i)/2 such triangles. Let T be the number of triangles meeting all three parts. Counting cross-part edges in all triangles gives

    3T = 693 − Σ f_i − 2Σ M_i.

The three profiles in README.md thus give T≡0 mod14 for the two (4,4,7) options, and T≡11 mod14 for (5,5,5). A separate commutator obstruction 7|T eliminates the last option when combined with this identity. cubic.py checks the scalar cubic expansion against ordinary matrix multiplication for all 64 square-closed markings of the nine-point rook graph, using integer arithmetic, then replays the 99-parameter table.
