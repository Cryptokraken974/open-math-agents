# Binary and integer invariants for the 84-vertex exterior

See binary_smith.md for the binary cycle-code criterion and full Smith normal form. The endpoint degree condition in the positive direction can be weakened to *maximum* degree at most 12. Under the diameter and parity requirements all pair totals are at least two, and their sum is half the sum of squared degrees plus 924. The maximum degree forces equality and 12-regularity.

## The vertex-transitive binary relaxation

Let D denote the adjacency matrix of the line graph of the cocktail-party graph F on 14 vertices. Consider all simple graphs H on its 84 edges satisfying H²+H=D over F₂. Their automorphisms permute labels of F because D is a polynomial in H, and the 14 star-cliques of size 12 recover F. The full group is the order-645120 wreath product C2 wr S7. This observation applies before imposing any real eigenvalue or common-neighbor condition.

If H is vertex-transitive, a minimal subgroup of its automorphism group still acts transitively on the 84 labels. Recursively enumerating maximal subgroups of the wreath product, discarding intransitive subgroups and duplicates up to conjugacy, produces 20 transitive conjugacy classes and two minimal conjugacy classes. Each of the two has order 168. Their permutation generators on the fourteen input labels are in minimal-groups.txt. For example, run GAP 4 with group_census.g to regenerate the file. Conjugacy is taken in the full wreath product; since the action is fixed, conjugate groups give equivalent tests.

An invariant simple graph is a union of orbits on unordered pairs. There are 25 such orbits for the first action and 27 for the second. The first action has no H of degree below 20. The second has no H below 18 and exactly four at degree 18. Thus 18 is the sharp lower bound in this vertex-transitive parity relaxation. No vertex-transitive H of any degree simultaneously satisfies the parity equation, EU=0 and rank(E)=40. The nonnegative ranks realized once EU=0 is imposed are 0, 8, 16, 24 and 32.

The standard-library Python checker enumerates all orbit unions of degree at most 18, recursing on the set of selected orbits. It updates the single-row polynomial via the bilinear cross-terms and, at a match, checks all 84 rows of the whole graph directly. The C++ checker uses Gray code instead and tests every orbit union without a degree bound. Both use the fact that testing one row of a group-equivariant matrix suffices in a transitive action. All commands below are from this directory.

    python3 smith.py
    python3 check_degree18.py minimal-groups.txt
    python3 check_binary.py degree18.json rank40-control.txt
    python3 write_orbits.py
    c++ -O3 -std=c++17 all_degrees.cpp -o all_degrees
    ./all_degrees orbit0.dat optional-rank40-0.txt
    ./all_degrees orbit1.dat optional-rank40-1.txt

The 18-regular example has diameter two. Its E has rank 48 and EU has rank 13, so it solves only the stated parity relaxation. The asymmetric control was obtained by successively adjoining nondegenerate two-dimensional cycle subspaces, then conjugating the projector by transvections from four-edge cycles. It satisfies diameter two, E²=E, EU=0 and rank(E)=40. Its maximum degree is too high for a Conway exterior. Neither file is a solution of the 504-edge target.
