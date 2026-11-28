# Three mutually anticomplete triangles and an exact weighted packing criterion

**Theorem.** A Conway (99,14,1,2) graph exists if and only if one of the 9,300 templates described below admits a simple graph H on 90 vertices obeying the pair caps and having edge weight 14,832. No degrees are prescribed to the optimizer. The sum of the individual pair deficits and squared degree errors is exactly twice the shortfall. Every Conway graph is represented, and the omitted nine vertices can also be recovered in polynomial time from the successful unlabeled H alone.

## 1. Every triangle extends to an induced union of three triangles

Write D for the graph on the 60 vertices adjacent to none of the points of a fixed triangle T (and distinct from T). D is 8-regular. Indeed a far vertex has exactly two neighbors in each of the three disjoint near fibers, giving six near and eight far neighbors. Every full neighborhood induces seven independent edges since each edge lies in precisely one triangle. Among eight far neighbors at least two are mated, so every far vertex is in a triangle of D. Hence D has at least twenty triangles. The second eigenvalue of D is at most three by interlacing with the full graph (the latter has eigenvalues 14,3,−4).

Take any t distinct triangles in D and let n_x count those containing x. Let I=Σ_x binom(n_x,2). This is their number of intersecting unordered pairs since at most one point is shared. A pair of intersecting triangles with their common vertex deleted has no further edge between its two remaining pairs, because the full neighborhood at that vertex is a matching. Thus Σ_{xy∈E(D)} n_x n_y counts three per selected triangle, four per intersecting pair, and the number of joining edges for each disjoint pair. If P counts the disjoint pairs with no joining edge, then

    P ≥ binom(t,2) + 3t + 3I − nᵀ D n/2.

Decompose n along the all-ones direction and its perpendicular. Since Σn_x=3t and Σn_x²=3t+2I, half the Rayleigh form is at most (3/2)(3t+2I)+(8−3)(3t)²/(2·60). This gives P≥t(t−16)/8. For all triangles of D we get at least ten choices of the pair. Thus every central triangle can be augmented by two further triangles to form an induced 3K3.

## 2. A 27-bit template determines the incidence of all 90 vertices

Call the nine fixed points centers, ordered in three groups of three. Every other vertex sees at most one point of each group because adjacent centers have already used their common neighbor. Points from two different groups have exactly two common neighbors, both outside the centers. Each center has twelve outside neighbors. These facts determine all multiplicities of outside labels once the three-center labels are known.

Use a 3×3×3 binary array. An occupied cell (i,j,k) means an outside point sees those three centers. There is at most one such point per cell, since two would have three common neighbors. Each coordinate line has at most two occupied cells. Write u for the number of occupied cells. For a specified pair of centers in different triangles, the multiplicity of its exact two-label is two minus the corresponding line sum. For a given center p, its singleton multiplicity equals the number of triple labels through p: the twelve incidences with centers of the other two groups count each triple neighbor twice. The empty label has multiplicity 36−u. The numbers with respectively zero, one, two and three labels are therefore (36−u, 3u, 54−3u, u); in particular 0≤u≤18. Conversely every binary array with these line caps gives such a multiset of ninety tags with the claimed one- and two-center counts. This establishes incidence feasibility only.

Distinct vertices with the same tag can have different exterior neighbors. All such copies remain separate vertices. Independent permutations within each triangle and permutations of the three triangles act by a group of order 1,296. Exact enumeration gives 10,323,979 raw arrays and 9,300 orbits. There are two orbits for u=17 and one for u=18. counts.txt gives all weights. templates.cpp enumerates the unions directly under the group; burnside.py independently computes the complete table by its 22 conjugacy classes and an exact forbidden-line polynomial recursion. reps.hex lists one representative per orbit: the bit at position i+3j+9k represents (i,j,k), with coordinates in {0,1,2}.

## 3. The objective and its exact deficit identity

For a template make the 90-by-9 binary matrix U of endpoints. Write r_x for the number of centers adjacent to x and write H for exterior adjacency. For each distinct x,y impose only this upper bound:

    H_xy + (H²)_xy + (UUᵀ)_xy ≤ 2.

Weight a chosen exterior edge xy by 28−r_x−r_y. For any graph obeying the caps write W for the total weight and d_x for its ordinary degree. The column sums of U are twelve, Σr_x=108, Σr_x²=216. Summing the off-diagonal ordered pair deficits gives 14,832−Σd_x². This follows from Σ_{x≠y}(H_xy+(H²)_xy)=Σd_x² and Σ_{x≠y}(UUᵀ)_xy=9·12·11. Adding the squared degree errors gives

    2(14,832−W) = Σ_x (d_x+r_x−14)²
                + Σ_{x≠y} [2−H_xy−(H²)_xy−(UUᵀ)_xy].

Thus 14,832 is an upper bound. Equality forces every exterior degree target and every exterior pair equation. The remaining substantive point is why all 810 mixed pairs, one outside point and one center, also have the correct common-neighbor counts automatically.

## 4. Why equality forces the mixed pairs

In the following calculation I and J have the dimensions implied by the product, and e is the 90-vector of ones. Let S=diag(J₃,J₃,J₃). At equality

    H²+H = 12I+2J−UUᵀ = B,     He=14e−r,
    UᵀU=12I+2(J−S),             Hr=18e−3r.

The last relation follows by applying H²+H to e. On the span of e,r the matrix of B has columns (192,−12),(216,−12), trace 180 and determinant 288, and does not have eigenvalue 0, 6 or 12. The two vectors are independent since r is nonconstant. The following mutually orthogonal spaces complete the 90 dimensions: the six within-triangle contrasts mapped by U (B=0), the two between-triangle contrasts mapped by U (B=6), and the 80-dimensional space perpendicular to e and all columns of U (B=12). This follows directly from UᵀU above and the column sums. H commutes with B, hence preserves all three spaces.

Write R for the 90-by-3 matrix recording which triangles each vertex touches. On its two-dimensional contrast space H has eigenvalues drawn from {−3,2}. The induced symmetric operator there has the form −3I+5P with P an orthogonal projector on the three-coordinate space annihilating constants: R preserves the metric up to a scalar on contrasts, since RᵀR=18(I+J). Including Hr gives

    HR = 6J−3R+5RP.

All entries of 5P are integers. When u>0 each of the three singleton triangle patterns occurs. When u=0 all three patterns with two triangle hits occur, and the sum of two rows of P is minus the third. In either case, integrality follows from the displayed equality. A symmetric integer matrix with zero row sums has even trace. Rank one would give tr(5P)=5. Rank two would give 5P=5(I−J/3), which has nonintegral entries. Thus P=0.

On the six within-triangle contrasts H has eigenvalues in {0,−1}; let h be the multiplicity of −1. On the 80 remaining dimensions the eigenvalues belong to {3,−4}; let f be the multiplicity of 3 there. The trace on e,r is 11 and on the between-triangle contrasts it is −6. Hence 0=tr H=11−6−h+3f−4(80−f), so h≡0 modulo seven. Since 0≤h≤6, h=0. Combining the three actions on the nine column directions yields

    HU = 2J−US.

With central adjacency S−I the mixed block of the full strongly regular equation is now correct. UᵀU gives the center block, and the exterior block already holds. Conversely every genuine solution attains the stated weight. The recognition and optimization claims are equivalences, with no assumption on automorphisms or incidence labels beyond the explicit template.

## 5. Reconstructing from an unlabeled exterior

Given H form Q=12I+2J−H²−H. In a valid input Q=UUᵀ. A diagonal-one row gives one full column of U by taking its inner products with all rows. Remove its rank-one contribution and repeat. When u>0 the first wave finds a visible center in every triangle, and all centers incident with triple labels. Any missing center p meets a visible center q of another triangle in exactly two pure double rows (p has no triples). Removing q makes these rows singletons for p. When u=0 the nonzero residual rows form 27 distinct duplicated pairs; their line graph is the line graph of the complete tripartite graph K₃,₃,₃. Its maximal six-cliques are its nine stars, since any four distinct pairwise intersecting two-sets have a common point. Thus both cases reconstruct the columns up to permutation. Group centers together when their supports are disjoint and check the complete 99 graph directly. All operations are bounded by polynomial time in the input order; the enumeration of candidate exterior graphs remains open.

## Replay

    c++ -O3 -std=c++17 templates.cpp -o /tmp/conway-triple-templates
    /tmp/conway-triple-templates /tmp/conway-triples.hex > /tmp/conway-triple-counts
    cmp /tmp/conway-triples.hex reps.hex
    cmp /tmp/conway-triple-counts counts.txt
    python3 burnside.py
    python3 control.py
    python3 decode.py
    python3 verify.py candidate.txt

control.py directly checks the triangle intersection/cross-edge identity and the weighted degree identity on the known 243-vertex analogue. decode.py reconstructs all its 243 vertices from the shuffled unlabeled 234-vertex exterior and validates all 29,403 pairs. Three synthetic incidence systems exercise zero, partial, and full singleton coverage at the Conway parameters. For a real 90-vertex adjacency file (edges i j, zero-based, one ordered i<j pair per line) use python3 decode.py 14 filename. verify.py accepts an assigned packing with a first line of 90 decimal center bit masks followed by exterior edges. It checks every upper bound and prints the degree and pair terms of the exact deficit. The numerical candidate is a lower bound for the optimum. Its score does not settle the target. See search-replay.txt for its deterministic search commands.

An exact SAT/SMT model for a selected template is included. Use python3 model.py HEXMASK /tmp/conway.smt2 then z3 /tmp/conway.smt2. The model sets the degree targets and imposes the pair caps, an equivalent attainment problem by the proof above. A 15-second Z3 run on the sole eighteen-triple template timed out, leaving that template open. The candidate.txt packing has 454 edges and weight 11,748. It attains every pair upper bound as an inequality; 2,197 of the 4,005 unordered exterior pairs have positive slack. Its total squared degree error is 720, and its ordered-pair deficit is 5,448. These are independently checkable lower-bound data for the objective.

Lean 4.33.1 checked the three arithmetic implications in PackingArithmetic.lean from their explicit hypotheses: vanishing of the two spectral defects and the equality case of the deficit formula. The graph realization and spectral decompositions above are written proofs.
