# A gap for edge changes between Conway graphs on the same labels

Suppose A,A' are distinct adjacency matrices of strongly regular (99,14,1,2) graphs on the same 99 labeled vertices. Let m be the number of edges removed to pass from A to A'; regularity makes the number added equal to m. If m≤30, the graphs differ exactly by transposing two vertex labels, and m=24. Thus the minimum possible edge distance, conditional on a graph existing, is exactly 24 deletions and 24 insertions, with a gap at 25 through 30. This is an assertion about arbitrary solutions, including isomorphic labeled solutions.

Consequently any graph with at least 670 edges has at most one Conway completion on its own labeled vertex set. Any graph with at least 663 edges has at most two; two completions must differ by a transposition. Existence is a separate question.

## Neighborhood bounds

Put D=A'−A. The signed neighbors of v are the nonzero entries in its column: r_v of each sign. Let S be the set with r_v>0, s=|S|, with Σ r_v=2m. At every w outside S, (AD)_wv=0: this follows by subtracting the Conway equations, giving AD+DA'=−D. In particular w sees equal numbers of the positive and negative signed neighbors of any v.

Suppose r_v=j. Write C⁺ and C⁻ for its signed sets. Each u∈C⁺∪C⁻ has internal degree at least 14−2j: an external neighbor of u must see at least one of the opposite j points, each allowing at most two common neighbors. A sharper bound is

    s ≥ 6j(5−j).

Indeed the sum of the external degrees of the 2j points is at most twice the sum of the external codegrees of opposite-sign pairs (at an outside vertex seeing l of each sign, 2l≤2l²). Their internal degree sum is thus at least 28j−4j²+2Σ cross internal codegrees. The union of the internal neighborhoods has size at least their degree sum minus every internal pair intersection. The remaining same-sign internal intersections total at most 4 binom(j,2). Dropping the nonnegative remaining cross intersections gives the display. In particular a point with r_v=2 or 3 forces s≥36, and one with r_v=4 forces s≥24.

The support of D has at least 14 vertices. A short independent proof of this support estimate appears in support_rigidity.md: the image of D is invariant, carries eigenvalues 3 and −4, and −4 eigenfunctions require at least fourteen vertices. If every r_v on S is at least two, these conclusions already give m>30. A minimum of two or three needs s≥36. A minimum of four needs s≥24. A minimum of at least five needs s≥14.

## The case of a point losing only one neighbor

Write L for the k points with r=1 and let T be the union of their signed-neighbor pairs, of size t. For any such pair {a,b}, outside S the columns of A at a,b are identical. The two points have precisely 12 exclusive neighbors each after excluding a and b: their adjacency is δ and they have 2−δ common neighbors. Consequently s≥26.

Each point of T has at least 12 neighbors in S. If h_i counts neighbors in T for i∈S, then Σh_i≥12t and Σh_i(h_i−1)≤2t(t−1). Cauchy's inequality gives (12t)^2/s−12t≤2t(t−1) provided 12t≥s/2. For complete rigor if 12t<s/2 and s≤60, then t<s/24 implies t≤5s/(72−s) directly. In both cases this yields

    t ≤ 5s/(72−s),  whenever s≤60.

Let l=|T∩L|. The signed vertices adjacent in D to L all lie in T. Counting the 2k directed incidences from L yields Σ_{u∈T}r_u≥k. All but k−l outside T have r≥2, giving m≥s−t. If m≤30 then s≤60, since every changed point has r≥1. For 36≤s≤60 the concave function s−5s/(72−s) is bounded below by the smaller endpoint value, 31. Thus s≤35. Any three points of T have at least 36−6=30 distinct internal neighbors; four have at least 48−12=36. It follows that t=2 if s≤29 and otherwise t≤3 (always t≥2).

Let W=S minus (L union T), of size w. Since s≤35, all r on W are ≥4. None of their signed neighbors belongs to L outside T, so if W is nonempty its vertices need at least eight signed neighbors within T union W. Thus w≥9−t. Counting Σr on T, L outside T, and W separately gives

    2m ≥ k+(k−l)+4w = 2s−2t+2w+l.

If t=2 and w>0, then m≥26−2+7=31. If t=3 and w>0, then m≥30−3+6=33. Therefore W is empty and every changed edge touches T, which has at most three vertices.

## Small vertex covers and completion multiplicities

If all changes touch at most three centers, add arbitrary fixed centers to obtain a size-three set. For vertices outside these centers, their three-vector of center adjacencies has the same number of ones in A and A' by regularity. For every two exterior rows their scalar product is also the same, since their adjacency as well as the contributions of all common exterior neighbors agree. The rows of weights zero and three are fixed. Each row of weight one or two specifies an individual center (the singleton or the omitted center). The weights and the scalar product of any two rows say exactly whether the two specified centers are the same. Hence some permutation of the three centers sends all rows for A to their counterparts in A'. After this permutation, the degree of each center in the induced three-point graph is also fixed. A labeled graph on three points is uniquely determined by its degree vector. Thus A' is just A with the centers permuted.

A transposition deletes 24 edges by the exclusive-neighbor count above. A three-cycle deletes 36. To see the latter, let the three centers induce e edges and let a of them be nonisolated. Twice the number of vertices seeing a nonconstant triple of center adjacency bits is the sum of the pairwise column symmetric differences, 72+2e. Of these mixed vertices a are centers. Every mixed outside vertex loses exactly one adjacency to the centers. If e=1 or 2, exactly one internal edge is removed; otherwise none is. For e=0,1,2,3 the resulting totals are all 36. This excludes a three-cycle when m≤30.

Any graph contained in both solutions has at most 693−m edges, proving uniqueness at 670. If three distinct completions of a ≥663-edge graph existed, they would differ pairwise by single transpositions. Composing these three permutations gives an odd automorphism of a Conway graph supported on at most six vertices. No automorphism of such small support can move a vertex to another: those two vertices would have identical neighborhoods outside the support, giving more than two common neighbors. This proves the upper bound of two. The bound can be attained conditionally at 669 edges by intersecting a graph and one of its transpositions.
