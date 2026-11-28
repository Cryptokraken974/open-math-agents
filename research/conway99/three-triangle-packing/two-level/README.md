# No degree-three marking and at most three classes of opposite square sides

Let G be a hypothetical SRG(99,14,1,2). A marking is a union of equivalence classes of edges under opposition in induced squares. Its adjacency B, marked degrees d, full adjacency A and Laplacian L=diag(d)−B obey AL=LA, 7 divides the number b of marked edges, and

    Ad=13d+2s,

where s_x is the number of marked opposite edges in the seven triangles through x. Degrees differ by at most one along an edge and by at most two globally. If a triangle has two different marked degrees, the marked edges are precisely the edge between the two higher vertices when there are two higher vertices, or the two edges incident with the unique higher vertex otherwise. Each equal-degree triangle is monochromatic. These identities, and the impossibility of maximum marked degree at most two for a nonempty marking, are proved in the [preceding packet](https://github.com/Cryptokraken974/open-math-agents/blob/ea29b1f9d0f1004309f2ea0f0a9b62ceafcf92ac/research/conway99/unlabeled-search/square-transport/square-only.md). Write m for the maximum marked degree, U for its level set, and W for the remaining points. The preceding spectral bound gives |U|≥9(11−m) and |W|≤9m. Indeed the average internal degree of U is at most 3+|U|/9 whereas each of its vertices has at least 14−m neighbors there.

## A second trace identity

Let T₂ be the sum over all triangles of the number of pairs of marked edges in that triangle. Each edge sits in one triangle. In a triangle carrying zero or three marks the number of marks equals its contribution to T₂; in a triangle carrying one or two marks it exceeds the contribution by one. The mixed-degree triangles are exactly those with one or two marks, and they have two full edges joining different degrees. Thus

    T₂ = b − (number of full edges between different degrees)/2.

The orthogonal projector for the eigenvalue 3 of A is (A+4I−(18/99)J)/7. Its trace paired with L² is a rational algebraic integer: L² is integral and preserves the eigenspace, so its eigenvalues there are algebraic integers. Also L annihilates the all-ones vector. Expanding L² gives

    0 ≡ tr((A+4I)L²) = 2Σd_x² + 8b + 2T₂    (mod 7).

In fact tr(AB²)=2T₂ and tr(L²)=Σd_x²+2b. The divisibility holds for every marking and uses integer matrices only.

## Two successive degrees

Suppose the only degrees are m−1 on w vertices of W, and m elsewhere. Write H=99−w, f for the number of uncolored full-graph edges internal to W, k_x=|N(x)∩W|, and c=14w−2f for the full cut size. Then

    2b=99m−w,       T₂=b−7w+f,
    Σ_{x∈W} k_x=2f,          Σ_{x∉W} k_x=c,
    Σ k_x²=12w−2f+2w².

The last identity uses A²=12I−A+2J. For every external vertex x, k_x=m−2r_x where r_x counts monochromatic marked triangles through x entirely in the external set. Indeed in a mixed triangle incident with a higher point, the number of marked edges there equals its number of lower neighbors in that triangle. Thus external k_x≤m and k_x≡m modulo two. Summing r_x gives three times the number of all-external marked triangles, so mH−c is divisible by six. At an internal point k_x≡m−1 modulo two by Ad=13d+2s. The second trace gives

    f ≡ −m²H−(m−1)²w     (mod 7).

For an integer k from an odd class, k²≡1 mod 8; from an even class, k²≡2k mod 8. These evaluate the entire right-hand side of the quadratic moment modulo eight from just m,w,f. Finally 2f/w≤3+w/9 by the second eigenvalue and c≤mH.

## Maximum three is impossible

Here W has at most 27 points. If a vertex x has marked degree one, all its neighbors lie in W (they have degrees one or two). To account for its single marked edge, x must be in a triangle with another degree-one vertex y and one higher vertex. An equal-degree marked triangle uses two incident edges, and a single low point in a mixed triangle has no marks. The union of N(x) and N(y) has size 27, since x,y are adjacent. Hence |W|=27, |U|=72 and both inequalities for the internal U-edge count attain equality. The centered U-indicator lies in the 3-eigenspace, so A1_U=8·1+3·1_U. This contradicts x having no neighbors in U. Therefore all degrees are two or three. A regular marking of degree three is impossible on odd order. The divisibility 14 | 297−w gives w=3 or 17. Each of the 99−w high vertices has at least one low neighbor by odd parity, eliminating w=3.

For w=17, external k_x are one or three. From the cut count, 78−f external points see three lows and 4+f see one. The quadratic identity now reads

    Σ_{x∈W} k_x²=76+6f.

The k_x inside W are even; applying k²≡2k mod 8 gives f≡2 mod4. From the all-external marked triangles 3 | (4+f) and f≡2 mod3. The second trace gives f≡6 mod7 since Σd_x²=806. These force f≡62 mod84, whereas the spectral cap gives f≤41. Contradiction. Hence every nonempty marking has maximum degree at least four.

## Maximum four and the total number of classes

For m=4, |W|≤36. If there are four degree-two vertices, the union of their full neighborhoods has size at least 4·14−6·2=44 by the pair budgets, and is contained in W. Thus the minimum level has size at most three. A degree-two point there has red degree supplied either by an all-red triangle within the minimum level, or by two mixed triangles with distinct other minimum-level neighbors. No lower neighbor exists and a single low point in a mixed triangle receives no mark. Either possibility requires three minimum-level vertices. If the latter occurs, the other two lows must in turn see both remaining lows or belong to an all-low triangle; either makes the three lows pairwise adjacent. Their triangle then supplies the unique common neighbor of any two, contradicting those mixed pairs. In the former case the three red-triangle vertices have neighborhood union 39, exceeding |W|. Thus all degrees are three or four. The only two-level profiles admitted by the preceding integer conditions are

| Low vertices w | Full edges internal to the low set | Marked edges |
| --- | --- | --- |
| 18 | 33 | 189 |
| 32 | 96 | 182 |

For example the divisibilities yield w∈{4,18,32}, f≡5 mod7, f≡0 mod3, and f≡w/2 mod4. The spectral upper bound and the elementary parity lower bound 2f≥w leave precisely the rows shown. A constant marked degree can occur only for the empty or full marking, as follows at once from 7|b and the odd order.

For m=5 at least 54 points attain the maximum and all degrees are at least three. This gives 2b≥3·99+2·54=405. For m≥6, every degree is at least four. Thus **every nonempty square-opposition marking contains at least 182 full edges**, and the 693 edges split into **at most three opposition classes**.

## The three-class partition

Suppose there are three classes of maxima m_i. Each m_i≥4, and each is at most ten since the other two have minimum degree at least two. Their sum is at most twenty by adding the three minimum degrees at any point. For a single class, set Q={x:d_x=m−2}. All neighbors of Q lie in W. If |Q|=q then Cauchy's inequality on the |W| degrees into Q gives

    (14q)² ≤ |W|·(14q+2q(q−1)),

because two points in Q have at most two common neighbors. Hence q≤6|W|/(98−|W|). The deficit of all 99 degrees from m is |W|+q. For the three classes,

    99(Σm_i−14) = Σ_i (|W_i|+q_i),
    |W_i|+q_i ≤ 9m_i + floor(54m_i/(98−9m_i)).

Checking the displayed inequality for integer triples 4≤m₁≤m₂≤m₃≤10 and sums 16 to 20 leaves no triple. A sum of fourteen would make all markings regular. The sum is therefore fifteen. At each vertex the three nonnegative deficits sum to one, giving a partition into three sets colored by the unique deficient marking there. Every marking now has two successive degrees. In every triangle meeting more than one part the mark of each edge is the part of its opposite vertex, directly from the mixed-triangle rule. Every vertex in part i has at least m_i−1 neighbors in its own part, since its numbers of neighbors in the other two parts are bounded by their maxima.

The preceding two-level moment tests, the part sizes summing to 99, and this last minimum-degree bound leave only the following populations.

| Maximum degrees | Part sizes in corresponding order | Full edge counts within the respective parts |
| --- | --- | --- |
| 4,4,7 | 18,18,63 | 33,33,315 |
| 4,4,7 | 32,32,35 | 96,96,105 |
| 5,5,5 | 33,33,33 | 90,90,90 |

These profiles are necessary. Existence of a single marked graph or of a Conway graph is open. Run python3 verify.py for exact arithmetic replays. See the companion results for additional constraints on the profiles.

## All single-class size splits

Using the companion theorem that every proper nonempty marking has two consecutive degrees, pass to its complement so m≤7. The degree split, quadratic moment and triangle congruences for both sides leave the following table. The complementary marking has maximum 15−m, lower-level population 99−w, and f'=693−14w+f full edges within its own lower level.

| Maximum marked degree | Points of lower degree | Full edges internal to the lower level | Size of marking |
| --- | --- | --- | --- |
| 4 | 32 | 96 | 182 |
| 4 | 18 | 33 | 189 |
| 5 | 33 | 90 | 231 |
| 5 | 19 | 41 | 238 |
| 7 | 63 | 315 | 315 |
| 7 | 35 | 105 | 329 |

Consequently, if there are precisely two classes, their unordered sizes are (182,511), (189,504), (231,462), (238,455), (315,378), or (329,364). The arithmetic for this table is part of verify.py. SquareResidues.lean formalizes three scalar implications only. Lean 4.33.1 checked it with the standard axioms listed in lean-checks.txt. The marked-triangle and restricted-trace arguments leading to their premises are mathematical proofs.
