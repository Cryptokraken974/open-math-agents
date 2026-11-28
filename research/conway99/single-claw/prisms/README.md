# A six-prism triangle forces an asymmetric projected color distribution

Suppose a Conway graph has a triangle lying on six induced 3-by-3 rook grids. Its 36 near vertices form six triangular prisms, and its 60 far vertices have one near neighbor in each prism. Label the three central triangle vertices with colors 0,1,2. Each prism has two vertices in every color, distinguished by a bit. A far vertex is then a six-letter word with letters (color,bit). The six prism coordinates stay fixed in the following theorem.

**Theorem (exact finite exclusion; joint strengthening below).** The multiset of the 60 six-letter words obtained by forgetting every bit cannot be invariant under any nonidentity simultaneous permutation of the three colors. Its color stabilizer is trivial. This excludes a symmetry of the *color frequencies*. No symmetry of the signed words, the far edges or the 99-vertex graph has been assumed. It does not exclude all six-prism triangles.

## The three input conditions

1. Each row uses each color exactly twice. Indeed its two common neighbors with each central vertex are the two near vertices of that color.
2. For two different prism coordinates, any given pair of signed symbols occurs once if the colors agree and twice if they differ. The two specified near vertices are nonadjacent. Inside the near and central layers, they share just the central vertex if their colors agree and have no common neighbor otherwise. The remaining common neighbors are far.
3. Distinct far words agree in at most two signed coordinates. Each such coordinate gives a distinct common neighbor of the two vertices, whereas the common-neighbor cap is two.

The program disproves every nonidentity color symmetry using only these three conditions.

## Complete census of the projected words

The three same-color pairs in a balanced row form a perfect matching f of the six coordinates. There are 15 choices. Order the three edges of each f lexicographically. Under cyclic color relabeling there are two orbits of labeled words for f, each of length three. Their representatives give the three edges the colors i or −i in edge order (i=0,1,2). Write a_f,b_f for the multiplicity of each constituent word of the two orbits. Set t_f=a_f+b_f and d_f=a_f−b_f.

For each coordinate pair e, pooling over signs gives exactly four rows with color (0,0), so the sum of t_f over f containing e is four. All 228 nonnegative integer total vectors t are enumerated by branching over the fifteen entries. Each entry is at most four. The required counts for (0,1) and (0,2) are both eight. Taking their difference gives 15 linear homogeneous equations on d. The coefficient for f is zero if the two coordinates belong to the same f-edge, and otherwise ±1 according to their cyclic edge order. Rational elimination gives rank ten. Take the five free d-entries in [−4,4], recover the ten pivots, and impose |d_f|≤t_f and d_f≡t_f modulo two. There are 1,371 profiles. Coordinate permutations and reversing the three colors partition them into 20 orbits. Each returned orbit is checked to be wholly contained in the census. The binary-search stage below generates every row in a representative and checks the prescribed unsigned pair counts again.

## Projections invariant under a transposition

Relabel colors so that 0 is fixed and the other two colors are exchanged. Every orbit of projected words has two elements. Its type consists of a coordinate perfect matching f and a distinguished edge e of f occupied by color 0. Write m(e,f) for the multiplicity of each of those two words. For each pair e of coordinates, the (0,0) count is four, so ∑_{f containing e} m(e,f)=2. Write t_f=∑_{e in f} m(e,f). On e, the count of (1,1) equals ∑_{f containing e}(t_f−m(e,f))=4, so ∑_{f containing e}t_f=6. These equalities suffice for all projected pair counts. Each coordinate has 20 instances of color 0 by summing 2m(e,f) over the five pairs involving it. Its other colors each occur 20 times by transposition symmetry. Transposition now splits the 16 nonzero-color partners of a color-zero symbol equally between 1 and 2. Removing the same-color and color-zero cases from each other marginal leaves eight for each cross-color pair.

The 1,034 feasible integer t-vectors fall into 22 coordinate orbits. For their representatives enumerate every assignment of nonnegative m(e,f) with the indicated sums. The enumeration chooses triples summing to two (one for each e), debiting the remaining t_f budgets. As soon as no triple is available the branch ends. At any leaf all budgets have been spent since their total is 30. For each t, classify these assignments using its full coordinate stabilizer. There are 1,520,475 projected multisets for this fixed transposition, or 2,269 representatives. Every signed lift search fails. All transpositions are conjugate by color relabeling. Together with the cyclic census, this proves the assertion for every nonidentity color permutation.

## Complete lift to signs

For a fixed coordinate and color there are twenty rows. The positive sign occurs ten times. On the intersection with any of the fifteen coordinate-color groups for a different coordinate, the signs must split equally, since each possible signed pair has the same count there. Enumerate all sign choices on these twenty rows satisfying these marginals. Independent sign reversal at any coordinate/color preserves all three input conditions, so require the earliest row of each group to have sign zero.

Two sign choices in different groups are compatible if both are positive on precisely one fourth of their common rows. With both binary marginals balanced, this checks all four signed pair counts. Groups with disjoint row sets have no compatibility restriction. To enforce the row-agreement cap incrementally, each candidate records every row pair which would agree in the assigned signed coordinate. Maintain two bitsets of pairs having at least one and at least two agreements and reject any third.

Identical projected rows can be permuted independently. As each group is assigned, sort still-indistinguishable rows within each repeated projection so that sign zero precedes one. A column sign reversal can always normalize the earliest row before this sorting; after sorting its sign remains zero. Previously assigned signs are unchanged by these permutations. Thus symmetry pruning retains a representative of every possible lift. The choice of next group is computed only from compatible-option counts and past choices. At a fixed node every valid extension can be normalized as described before the next recursive step.

All 20 cyclic and 2,269 transposition searches finished without a lift. A separate Python solver without row-sorting symmetry returned the same exclusions for two fully color-symmetric profiles. A mathematical parity argument independently excludes the third fully symmetric profile. For a positive control, balanced-control.json meets *all* prescribed signed symbol-pair counts for a fully symmetric color profile. Its only failures are 36 pairs of words with three matching coordinates. Consequently pair balance alone would give the wrong conclusion.

## Replay

Run `python3 replay.py` with Python 3.10+ and a C++17 compiler. It regenerates the 1,371 integer profiles, takes the 20 representatives, and checks each with exact bit operations. It then checks the positive control. Run python3 transposition.py to regenerate and check every transposition case; this longer replay requires no additional dependencies. The output is in checks.txt. The two independent checks for fully symmetric profiles are in the optional symmetric subdirectory. This is a computational proof of the stated projection exclusion. There is no Lean proof and no conclusion about a general Conway graph's existence from this calculation alone.

## Every simultaneous order-three symmetry is excluded

The projected word multiset also breaks every order-three element of S6 × S3 acting jointly on the six prism positions and the three colors. Up to relabeling the position action is trivial, a single 3-cycle, or two disjoint 3-cycles. The color action is trivial or a 3-cycle. The pure color case is above. For the other four cases the table gives projected multisets and signed searches, respectively. All signed searches are exhaustive.

| Position cycle type | Colors fixed | Colors rotated |
|---|---:|---:|
| A single 3-cycle | 0 / 0 | 4,086 / 126 |
| Two 3-cycles | 3,741 / 110 | 69,018 / 2,149 |

When only a position 3-cycle acts, no color word can itself be fixed because each color appears only twice. All contributions to counts for pairs of fixed positions would be multiples of three, contrary to the required four or eight.

In the general enumeration a profile assigns a nonnegative integer to each orbit of the 90 possible color words. This integer is at most four. In a set of five copies of the same color word, their six sign bits are binary words of pairwise Hamming distance at least four. Their ten pair distances have sum at least forty. A single coordinate contributes at most six separations among five binary entries, so their six coordinates contribute at most thirty-six. This proves the bound even without symmetry.

For each pair of positions and ordered pair of colors, the unsigned frequency is four for equal colors and eight otherwise. Assemble these 135 equations exactly on the word-orbit variables. Gaussian elimination over the rationals writes each pivot in terms of the free entries. The bounded integer enumerator branches over every free entry from zero to four and requires every pivot to be integral in [0,4]. At every stage it compares the partial numerator to the minimum and maximum possible contribution of the remaining variables. Orbit size times multiplicity cannot sum above sixty. Thus every admissible multiset is covered. Only coordinate and color permutations preserving the partition into word orbits are used to identify equivalent results. Each full signed lift is then checked by the same exact solver as above. The same procedure excludes a pure position 5-cycle, a 6-cycle, a single 4-cycle, and three simultaneous position transpositions with colors fixed. These auxiliary cases are included in the replay.

**Corollary.** No order-three automorphism of a Conway graph could stabilize a six-prism triangle setwise. Any such automorphism acts on the prism positions and central colors. If its image is nontrivial, the word multiset would have one of the excluded symmetries. If the image is trivial, the automorphism fixes every near vertex because there are only two near vertices at a given position and color, and an order-three permutation cannot exchange a pair. The far vertices are then individually fixed since no two signed neighbor words are equal. This contradicts the assumed order. In particular the number of saturated triangles must be divisible by three in a graph with an order-three automorphism.

Use python3 joint.py for the independent word-orbit generator, rational elimination, exact bounded census and all joint signed searches. The joint generator does not require a computer algebra package.

## A saturated triangle has trivial setwise stabilizer

Let T be such a triangle and consider any automorphism preserving T. Its action permutes its three colors and its six near prisms. Within a prism the two disjoint triangular faces are intrinsic, so the side sign is either preserved or reversed as a whole.

First the map from the stabilizer to S6 × S3 is injective. A kernel element only reverses sides in a subset of k prisms. For k>0 it pairs all 60 far words. Members of a pair agree in 6−k positions, so k≥4. At two distinct positions a specified pair of binary side signs occurs exactly 15 times, summing the three same-color counts of one and six cross-color counts of two. For two flipped positions there are exactly 30 rows of unequal signs, forming 15 entire row pairs. On a system of 30 representatives the two binary columns therefore have opposite parity. The presence of at least three flipped columns is impossible, because among three parities some two coincide. Thus k=0. Each remaining far vertex is fixed since its signed neighbor word identifies it.

For an involution we use Makhnev and Minakova's fixed-point theorem: an involution of a Conway graph fixes precisely one vertex. See their 2004 paper, *On automorphisms of strongly regular graphs with the parameters λ=1 and μ=2* (https://www.mathnet.ru/eng/dm144) and Makhnev's Theorem 1 (https://www.math.uni-bielefeld.de/~baumeist/sommerschule/makhnev.pdf). An involution preserving T fixes a vertex of T, so cannot fix a far vertex. If it transposes prism positions i and j then on their sign bits it acts as (a,b)↦(b+ε,a+ε) modulo two, with the same ε both ways since it squares to the identity. The 15 rows with signs (0,ε) in these positions form an invariant odd set, forcing a fixed far row. Hence all six positions are fixed. The central action swaps two colors. In each prism the sign must flip: otherwise the two near vertices in the fixed color are both fixed. All six flipped signs give the preceding three-column parity contradiction on representatives of the 30 far orbits. This rules out involutions without enumerating any sign profiles.

Order three was excluded by the joint census. An order-five element must have a 5-cycle on the positions and no color action, which is excluded by the 67-case census. Larger prime orders cannot inject into S6 × S3. By Cauchy's theorem the stabilizer of T is trivial. Thus, if any automorphisms exist, the number of saturated triangles is a multiple of the full automorphism-group order. Combining with the prior 13-grid bound gives a local consequence: no fixed vertex of an order-three automorphism can lie on exactly thirteen grids. Such a vertex would lie on one or two saturated triangles, forcing that automorphism to preserve one.

## The full projected multiset has a trivial stabilizer

All remaining order-two actions in S6 × S3 have now been tested by the same bounded integer and signed lift enumeration. Each entry records the number of projected multisets satisfying the pair equations with multiplicities at most four, followed by the number of inequivalent signed searches. All signed searches finished without a lift.

| Position cycle type | Central colors fixed | Two central colors exchanged |
|---|---:|---:|
| One transposition | 14,679 / 134 | 190,227 / 4,162 |
| Two transpositions | 669,879 / 14,933 | 105,271 / 6,856 |
| Three transpositions | 72,283 / 615 | 1,250,311 / 26,889 |

The case of fixed positions was settled by the earlier transposition census. The joint cases are part of joint.py and their exact output is in joint-checks.txt. The exhaustive calculations account for all possible elements of orders two, three and five. Every nontrivial subgroup of S6 × S3 contains such an element. Therefore the unsigned frequency table of the 60 words must have trivial stabilizer in S6 × S3. Discarding all 360 sign entries still leaves every nonidentity relabeling of the positions and colors detectable. This rules out symmetry assumptions at the level of the projected table alone. Combining this with injectivity of the action proved above yields the trivial actual triangle stabilizer without any assumption concerning fixed points of involutions.

## A sharp distance for cyclic-color projections

For signed words obeying all symbol-pair frequencies, no pair of distinct rows can agree in two positions of the same color, since that signed pair occurs only once. Hence at most three equal symbols are possible. For a cyclic-color-invariant projection, the minimum number of distinct row pairs with three equal symbols is exactly 36. To verify the lower bound, the search counts one unit upon introducing the third agreement for a row pair and prunes any branch reaching 36 violations. The same twenty profiles are used. There is no lift with fewer than 36 violations. The signed-frequency control in balanced-control.json has exactly 36, giving equality. Run python3 gap.py to check the lower bound and python3 replay.py for the attaining example. This is an optimality result within this projection class.

A second signed-frequency control, control-15.json, has only 15 triple-agreement pairs among 1,770 pairs of rows. All 540 signed pair counts pass. Its projected multiset has a transposition symmetry. No optimality is claimed for 15 in that family. It is a failed candidate for the far incidence array, not a Conway graph.
