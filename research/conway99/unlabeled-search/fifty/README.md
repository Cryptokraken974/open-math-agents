# Erasing a ten-vertex star from the Conway far graph

Choose a central triangle in a prospective strongly regular graph of parameters (99,14,1,2). The preceding 60-vertex construction labels the vertices with no central neighbor by all sixty nonmate unordered pairs on twelve root-fiber labels p, with mates p xor 1. Let D be the eight-regular graph induced on those sixty vertices. Erase the ten-vertex set S of pairs containing label 0. The fifty vertex names in Y are the pairs on the remaining eleven labels, with the five intact mate pairs excluded. Knowing the graph D₀ induced on Y is sufficient for a finite reconstruction test. It requires at most twenty choices of row profiles, at most ninety possibilities each, followed by a small matching test. These are bounds per fixed labeled D₀. Finding D₀ remains open, and unconditional uniqueness from the fifty-point input is not proved.

## Four paths, 164 or 165 edges, and at most three degree-eight vertices

Write z_q={0,q} for q=2,...,11. In a true far graph the ten vertices of S induce a matching of size s=4 or 5, as shown in the 60-vertex reduction. Consequently e(D₀)=240−80+s=164 or 165. For x∈Y, put d_x=8−deg₀(x). This equals the number of its neighbors in S. Counting common neighbors with the root-fiber point 0 gives

    d_x = 2 − [1 belongs to x] − C_full(x,0),

where C_full counts neighbors of x among u_0 and v_0, the two near-fiber partners of 0, so d_x∈{0,1,2}. At most one row can have C_full(x,0)=2: u_0 and v_0 already share the root-fiber vertex 0 and have at most two common neighbors. Among the vertices x containing 1, at most two can have C_full(x,0)=1. Indeed 1 and u_0 both see 0 and have at most one further common neighbor; the same is true for v_0. Hence n₈, the number of degree-eight vertices in D₀, is at most three. The numbers of vertices of degrees six and seven follow from the degree sum: n₆=30−2s+n₈ and n₇=20+2s−2n₈.

For every x in Y its neighbors in D₀, viewed as edges among the eleven available labels, have degree at most two everywhere and at most one at the two labels of x and their mates. This follows by the original mixed-count restriction. The number of path components, including isolates, is 11−deg₀(x); other components can be cycles.

## Residual Gram in dimension twenty

Let E be the fixed 50-by-12 endpoint incidence. Let A,B be the far-to-near incidences of Y to the two twelve-vertex near fibers of the central triangle other than the known root fiber. Let Z hold the unknown 50-by-10 incidence between Y and S. The 50-by-34 combined matrix L=[A B Z] has known Gram

    V=LLᵀ=12I+2J−D₀²−D₀−EEᵀ.

The equation holds on each pair by counting common neighbors in Y, S, and the three near fibers, including the diagonal. Write Z_x0=Z_x1=0 by convention, and use Z_xq for adjacency with z_q otherwise. Then for every x and p the combined multiplicity is known:

    C_xp=A_xp+B_xp+Z_xp
        =2−[p or p xor 1 belongs to x]−(D₀ E)_xp−[p=0]d_x.

The adjustment at 0 counts all hidden far neighbors since all lie in its star. Group totals in each row are respectively 2,2,d_x. Invalid nonbinary row realizability or a degree outside the stated ranges rules out completion. To bound the number of row realizations, distinguish temporarily each of the total 4+d_x label tokens, then assign them to ordered groups of sizes 2,2,d_x, disregarding binary and missing-label restrictions. This yields at most (4+d_x)!/(2!2!d_x!)≤90 possibilities.

Construct F of order 34-by-14. Its twelve label columns mark the two or three coordinate slots carrying each label. Its last two columns mark the A and B slots. Then H=LF=[C,2·1,2·1] is known. F has full column rank: on a Z-slot a zero linear combination gives zero coefficient at each label q≥2; the corresponding A/B slots force both group coefficients zero, and the remaining label coefficients then vanish. With the projection Π=F(FᵀF)⁻¹Fᵀ, the matrix B₀=LΠ is fully known, equal to H(FᵀF)⁻¹Fᵀ. Consequently

    G=V−B₀B₀ᵀ = L(I−Π)Lᵀ

must be positive semidefinite of rank at most 34−14=20; a nonzero 21-by-21 minor immediately obstructs the given D₀. Take independent rows I of G with a nonsingular principal block, rejecting if the Gram is inconsistent. For positive semidefinite G any maximal independent set of rows gives such a block. Given the at most twenty binary full profiles L_I, all others must equal

    L=B₀+G[:,I] G[I,I]⁻¹ (L_I−B₀[I,:]).

Test all binary slots, group totals, and all pair entries of V directly. The rank-zero case simply has L=B₀. For valid L the entire 50-to-10 cut is now known. The ten hidden vertices must have residual degrees zero or one; on those of residual degree one enumerate their pairings, at most 9!!=945. This gives candidate D on all sixty fixed labels. The earlier deterministic completion checker and its final degree/common-neighbor validation settle each candidate. Conversely a true input yields one of these choices. A generic input may have several completions or none.

The implementation also tests each proposed hidden star partner using just its ordinary and near incidences with all fifty known rows. For a hidden vertex z the proposed full far row determines C_full(z,.), hence at most six choices for its two signed near pairs. Test each using the fifty far pair equations. Requiring reciprocal hidden partners gives a typically smaller list of matchings.

## Conditional recovery without anchor guesses

Each column of L lies in im V. For each label p use the known vanishing outside T_p={x:C_xp>0}, and find the space of column vectors in im V supported there. If its dimension is the number of slots of p (two or three), the individual column supports can all be recovered up to permutation within that label. Indeed any pair of these slots represents vertices with common neighbor p; their supports on Y overlap in at most one point. Each slot has at least seven points on Y: a near vertex has ten far neighbors and at most two in S, and a hidden far vertex has seven or eight outside S. Therefore each slot has private support where neither other slot occurs. The columns for label p are independent. In the indicated dimension they span the entire supported subspace. Any binary vector in that subspace has only zero-one coefficients in this basis by reading private rows, so its nonempty inclusion-minimal supports are exactly the true columns. Enumerate binary possibilities at two or three independent coordinates and verify the whole vector.

Every hidden vertex z_q of residual degree one has exactly seven cut neighbors, while near-fiber vertices have at least eight. At all but at most two of q≥2, the hidden column is therefore the uniquely identified weight-seven column. At the other labels, try each weight-eight column (at most three choices per label) and the permitted hidden matchings. Once Z is known, the deterministic sixty-vertex checker needs no A/B orientation guesses. Failure of the support-dimension condition alone does not disprove completion; use the twenty-anchor bound then.

## Exact analogous positive control

For the known graph with valency k=22, the full far graph has 180 vertices. Removing its 18-vertex star leaves 162. Replace 12I by (k−2)I, the row degree eight by k−6, and the root-fiber size by k−2 throughout. The residual dimension bound is 2(k−2)−4=36. On this non-Conway control all 36 directions occur. Providing the 36 true pivot profiles forces all 126 other visible profiles and every hidden star partner. Independently, the support-dimension test holds at every label, so the unseeded method recovers the three incidence tables, the original hidden star matching and hence the 180-point far graph up to swapping the two near fibers. The next stage reconstructs and directly checks the full 243-point example.

Run python3 control.py PATH_TO_PREVIOUS_triangle-tiling --unseeded. It uses the generator and pair verifier from the earlier packet's triangle-tiling/controls.py. If this folder has been placed next to triangle-tiling, the default path is available. These are exact computations and written proofs, without a Lean verification or a degree-fourteen witness.

Run the general fifty-vertex recognition search with:

    python3 check50.py candidate.json PATH_TO_PREVIOUS_triangle-tiling/far

Use the same zero-based lexicographic pair-label order as above, now omitting the ten index-0 pairs. The JSON file contains "valency":14 and an "edges" list of index pairs. The general anchor search can be large. The positive control demonstrates the special unseeded route and full-graph checks.
