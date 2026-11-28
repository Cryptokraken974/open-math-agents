# The 140 exterior triangles alone determine a rooted Conway graph

Fix the fourteen neighbors of a root and their seven mate pairs. The 84 exterior vertices are the edges of F=K14 minus the mate matching. Write x=ij for an exterior vertex. In a rooted solution the exterior graph H is 12-regular, and every x has exactly 2−[k∈x]−[mate(k)∈x] neighbors containing the label k. An exterior edge between two points sharing a label lies in its unique triangle with that label. Each exterior point has exactly two such edges, one for each of its two labels. Every other exterior edge is in exactly one wholly exterior triangle. Each exterior point is therefore on five such triangles, and there are 140 of them. Each exterior triangle is a matching of three edges of F. This decomposition into a 2-factor and edges of 140 triangles was known (Cesarz and Woldar, Lemma 2.4 and Prop. 5.3(a), DOI 10.5802/alco.418). The reconstruction below goes the other way.

Start with an arbitrary collection of 140 such triples on the labeled exterior points, with every point in five triples and no repeated edge. B is the 10-regular graph joining pairs in those triples. For any three labels i,j,k define

    r(ij;k) = 2 − [mate(k)∈{i,j}] − #{y adjacent to ij in B : k∈y}.

Put r(ij;k)=0 if ij is a mate pair, since that exterior point is absent. All missing neighbors of ij in a solution share i or j. The only such points containing k are ik and jk. Consequently inside this three-label support, denoting the indicators of missing edges by t,

    t(ij,ik) = (r(ij;k)+r(ik;j)−r(jk;i))/2.

Indeed the three r's must be the degrees of the three-vertex graph on ij,ik,jk, with any missing point isolated. This linear system uniquely specifies the graph. Every eligible overlapping pair occurs in exactly one three-label support, so this forces all 84 missing edges worldwide.

This gives an exact finite construction criterion using only the 140 triangles. Reject if a forced entry is not 0 or 1, touches a missing point, or the resulting H fails the mixed or exterior equations. If the tests pass, adjoin the labeled root/star scaffold; checking the blocks gives a Conway graph. Necessity follows from the decomposition. Each candidate is inspected in polynomial time. The accompanying code also works unchanged at the k=22, 243-vertex analogue, where 660 exterior triangles recover 220 omitted exterior edges; it checks the result against the independent host at four rootings.

## A linear parity filter on triangle choices

For a four-subset W of the fourteen labels let n(W) count edges of B projecting to W (the union of their disjoint endpoint labels). For each three-subset I, the sum of the three r's equals twice the number of overlap edges within I. If I contains no mates the constant terms sum to 6. If I contains mates they sum to 2. An edge of B with footprint W contributes exactly once to the sum of the subtracted counts for every I⊂W. Hence

    sum_{W containing I} n(W) = (6 or 2) − 2 · #overlap edges within I.

In particular the sum is even for each I. On the binary selection vector of all 35,560 admissible triangle types these equations have rank 273 over F2; the 84 point-incidence parity equations have rank 84, and their combined rank is 357, as exact binary elimination in triangle_scaffold.py verifies. The parities are necessary and homogeneous; the degree equations additionally have their prescribed odd right-hand side. They do not certify a solution by themselves.

## Erasure guarantee

Any 137 out of the 140 exterior triangles of a fixed labeled solution determine the remaining three, and hence the entire graph uniquely. Each missing point occurrence is known from the five-triangle quota. Enumerate at most 280 partitions of those nine occurrences into three triples. For one erased triangle completion is immediate. For two, no genuinely different pair of legal triples on the same occurrences has the same parity syndrome. To check this, fix the first matching as 01|23|45, and place the second on twelve abstract labels (their union uses at most twelve). The two triples have at most one common exterior point; erasure_two.py tests all 13,778 choices and all partitions. Allowing mate edges only enlarges this enumeration.

For three erased triangles, cancel any common triple between the two proposed completions and apply the preceding cases. Otherwise the first two original triples are a union of two edge matchings on fourteen labels. Up to simultaneous relabeling they are classified by their alternating paths and even cycles (including a doubled edge if they share one point). For a path, its size and the multiset of colors of its two end edges give its complete colored isomorphism type. There are 24 pair types. Check each possible third matching of distinct edges, requiring pairwise overlap of at most one exterior point. Check every genuine different repartition of the same nine exterior-point occurrences. The full census in erasure_three.cpp checks 1,074,710 normalized triple choices and 17,810,382 alternative occurrence partitions. Exactly seven comparisons have equal parity, six from the repeated occurrences in the same pattern. Up to renaming and ordering the exceptional trades are as follows.

1. Replace 01|23|45, 01|24|36, 01|35|46 by 01|23|46, 01|36|45, 01|24|35.
2. Replace 01|23|45, 02|14|35, 05|13|24 by 01|24|35, 05|14|23, 02|13|45.

The overlap-edge reconstruction is affine in B and its difference between the two systems is independent of all other triangles. Using the displayed formula, in both trades the difference of the two completed H matrices has nine positive and nine negative undirected edges, supported on just nine exterior vertices, with two positive and two negative entries at each changed vertex. If a mate pair occurs among the candidate exterior points, every changed edge must still have two real endpoints; the computation with formal points remains valid, because a missing point's degree difference is zero and any nonzero edge incident to it would already preclude the completion. erasure_delta.py independently verifies the claimed support.

Two Conway graphs A,A' cannot differ in this way. If S is the nine-vertex support and v is a changed column, let z=A'_{*,v}−A_{*,v}; its positive and negative supports each have size two. For w outside S, the equations A²+A=A'²+A'=12I+2J give (Az)_w=0. A neighbor outside S of any positive point must therefore see at least one of the two negative points. The positive point has at most two common neighbors with each of them, so at most four neighbors outside S. Its degree fourteen would require at least ten neighbors in the nine-point S. This contradiction eliminates both trades. The guarantee is a uniqueness statement for genuine solutions, not an existence assumption about arbitrary incomplete inputs.

The finite claims are exact enumerations and the reconstruction and uniqueness implications are mathematical proofs; no Lean formalization is claimed.
