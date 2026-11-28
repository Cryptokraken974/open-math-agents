# Excluding every element of prime order at least eleven in the 22-point design

**Theorem.** If a Conway 99-graph has an independent set of size 22, no prime at least eleven divides the order of the automorphism group of its 22-point neighborhood design. The statement concerns the design itself and includes permutations that need not extend to the original graph. In particular the design cannot be point-transitive.

By Cauchy's theorem it suffices to exclude an automorphism of prime order p. Only p≤22 can occur for a permutation of 22 points. For p=13,17,19 there is a single p-cycle, with f=9,5,3 fixed points respectively. A fixed pair occurs in exactly two blocks. Each is fixed setwise and therefore pointwise, so the fixed points themselves support a 2-(f,4,2) design. The replication 2(f−1)/3 is nonintegral in all three cases. For p=11 and eleven fixed points, every mixed block has precisely one fixed point and three moved points. Counting fixed–moved pair occurrences yields 242, which is not divisible by three. Only two simultaneous 11-cycles remain.

Label these cycles as two copies of Z/11Z with the same unit translation. Every 4-subset orbit has size eleven, so the 77 blocks comprise exactly seven orbits. The enumeration in group_designs.py checks all choices of seven 4-subset orbits obeying the exact twofold pair counts and the prohibition of repeated triples, by the deficit algorithm proved in README.md. There are 655 individually eligible orbits and **1,295,470** designated invariant designs. The normalizer relabelings multiply coordinates by the same nonzero scalar on both copies, shift the copies separately, and optionally exchange them. Simultaneous shifts act trivially on a design. Modulo these 220 explicit transformations there are **5,908** orbits. Exact equality of orbits under all graph isomorphisms is unnecessary. The independent check11.py verifies all block counts, absence of repeated triples, distinct normalizer classes, and that their orbit sizes sum to 1,295,470.

Apply the arbitrary-row tests of README.md to all 5,908 cases, transporting the entire list of options in each of the seven block orbits before requiring pairwise reciprocity and the common-neighbor equation. There are no completions. Shifts only transport lists of possibilities, not a selected adjacency, so a completion with no automorphisms at all would also be accepted. The sorted representatives are supplied in order11-reps.txt and have SHA-256 38de807a14da1fb3e44ebd19e73fc9dd380b466f380bd0f3adbe24c7611b079f.

A useful alternate interpretation of the row generator: the center block and its ten neighbors are eleven blocks covering every point twice, with any two of the eleven meeting in at most one point. Within such a cover, the 22 points are precisely the edges of a simple 4-regular graph on the eleven blocks. The local test also requires the six blocks disjoint from the center to admit paired disjoint blocks, as required by the triangles at the center.

## Reproduction

From this directory, group_designs.py already contains the arbitrary permutation-group enumeration. The following also generates the intermediate trans100.txt (roughly 650 MiB). The supplied 5,908 representatives suffice for the independent orbit audit and the full neighborhood test.

    python3 -c "from group_designs import run; run(100,11,[tuple(11*(j//11)+(j+1)%11 for j in range(22))])"
    c++ -std=c++17 -O3 normal11.cpp -o normal11
    ./normal11
    python3 check11.py
    c++ -std=c++17 -O3 seven.cpp -o seven
    ./seven

The inputs, finite rejection, and number of surviving cases use integer arithmetic. This is a conditional result about a 22-coclique and supplies no lower bound of 22 on the independence number.
