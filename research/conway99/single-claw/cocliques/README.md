# A 22-coclique cannot have a point-transitive incidence design

Let G be a strongly regular graph with parameters (99,14,1,2), and let C be an independent set of size 22. Each vertex v outside C determines the block B(v)=N(v)∩C. The automorphism group of this block design cannot act transitively on its 22 points. The proof allows arbitrary adjacencies among the 77 outside vertices. An automorphism of the block design need not extend to G.

## Derivation

The eigenvalues of G are 14,3,−4. Hoffman's independent set bound is 22. Alternatively, if |C|=22 the 77 outside vertices have in total 308 neighbors in C. They contribute 2·C(22,2)=462 unordered pairs of C-neighbors, giving zero variance for their C-degree. Each therefore sees four points of C. Each point lies in 14 blocks; any two points occur together in exactly two blocks. Distinct blocks meet in at most two points, by the common-neighbor bound on the corresponding outside vertices. The resulting block family is a super-simple 2-(22,4,2) design. In particular it has no repeated blocks or triples. Under the rooted labeling with a member of C as root, the other 21 elements of C are the edges of a simple cubic graph on the fourteen near labels, disjoint from the near matching: every near label already sees the root and requires three additional members of C.

Fix one design and let L be its outside adjacency. Write R_b for the set of ten neighbors of an outside block b in L.

* For each point i, the count of selected blocks in R_b containing i must be 2−[i∈b]. These are precisely the mixed common-neighbor equations, because two points of C are never adjacent.
* Each selected block intersects b in zero or one point: an adjacent pair already sharing two points of C cannot occur. Exactly four selected blocks intersect b, each in a different singleton. Any two selected blocks meet in at most one point since they already have the common outside neighbor b.
* The six selected blocks disjoint from b must admit a perfect matching of pairs with disjoint point sets. Indeed all 14 neighbors of b form a matching. The four neighbors in C are matched to the four single-intersection blocks. The other six are paired in outside triangles; two blocks matched this way already have b as their unique common neighbor.
* For b≠c write e=[c∈R_b]. Full compatibility of the rows amounts to
  ​
      [b∈R_c] = e,      |R_b∩R_c| + |b∩c| + e = 2.
  
  If every pair is compatible, these rows and the design give the entire desired graph. Symmetry is used to identify equivalent input designs and transport the list of all possible rows. The final rows are chosen independently.

## Census and verification

1. The GAP TransGrp catalogue has 59 conjugacy classes of transitive groups on 22 points. For each, group_designs.py forms the 4-subset orbits. It removes an orbit if its length exceeds 77, some pair occurs three times within it, or some triple repeats. It chooses a union of the surviving orbits in which every pair occurs twice and no triple repeats between chosen orbits. At a deficient pair it branches on each single orbit contributing its remaining requirement, or each unordered pair of orbits each contributing one when the remaining requirement is two. Every completion has exactly one such choice. Only 22T1, the cyclic action, has solutions, with exactly 360. Independent binary feasibility checks in independent.py use each of the 231 actual pairs and 1,540 triples, without projecting to orbit coordinates. Distinct constraint rows are passed to Z3. The result is SAT for 22T1 and UNSAT for all other 58 groups. Generators and outputs are included. Source for completeness: [GAP TransGrp manual](https://docs.gap-system.org/pkg/transgrp/htm/CHAP001.htm).
2. The independent cyclic generator cyclic.py uses difference multiplicities. There must be one short orbit of eleven blocks, each consisting of two antipodal pairs, and three full orbits on blocks containing no antipodal pair. Indeed the number of short orbits is odd, and each alone consumes all allowed antipodal occurrences. The five possible short and 230 surviving full building blocks give the same 360 solutions. Quotienting by multiplication by units modulo 22 leaves 36 classes. No identification beyond these explicit permutations is required.
3. For each of these 36 designs, generate every possible row satisfying the bulleted local requirements. Both implementations choose an unsatisfied point and exhaust all one- or two-block additions through that point, remove closed points and remove incompatible blocks. They transport the complete lists from one representative of each of the four cyclic block orbits. Delete a candidate row if any other block has no compatible row. This preserves every possible simultaneous completion. Every design has an empty domain under pruning, with no backtracking. The C++ code updates domains immediately, while independent.py csp recomputes all new domains from the previous round. Both ruled out all 36.
4. A general bonus restriction is independent of the census. An order-11 automorphism of such a design cannot fix exactly eleven points. Each fixed pair is contained in two blocks; an element of order 11 must fix both blocks individually, and a fixed block of size four can contain only fixed points. Thus a block with moved and fixed points has precisely one fixed point and three moved points. The 2·11·11 incidences of a fixed point and a moved point in a block would be divisible by three, a contradiction.

These results concern a conditional branch. They do not show that a Conway graph must have a 22-coclique. A 22-coclique with an intransitive design remains possible.

## Replay

Use Python 3.10+, C++17, and optionally Z3 for the independent feasibility checks. The included generators.txt is the output of GAP with the TransGrp package and export.g.

    python3 group_designs.py
    python3 cyclic.py
    c++ -std=c++17 -O3 csp.cpp -o csp
    ./csp -1 solve
    python3 independent.py
    python3 independent.py csp

points.txt contains the full 77-block sets for the 36 designs in designs.json. Generate afresh with:

    python3 -c "import json; from cyclic import trans,mask; d=json.load(open('designs.json')); f=open('points.txt','w'); [print(*(mask(trans(b,1,t)) for i,b in enumerate(row) for t in range(11 if i==0 else 22)),file=f) for row in d]"

All counts are exact finite computations. No Lean formalization is claimed.
