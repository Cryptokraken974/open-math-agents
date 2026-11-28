# A first row on the sixty outside labels

Remove one root mate-pair and its 24 incident exterior vertices. The remaining six mate-pairs have labels 0,...,11 with mates i xor 1. The 60 exterior labels are the unordered pairs joining different mate-groups. Fix one distinguished exterior point x={0,2}; this is allowed by permuting groups and their two labels. The remaining 59 labels are potential neighbors of x in the induced 8-regular graph on the 60 points.

For a candidate eight-element neighbor set, its members are edges of a simple graph on the twelve labels. Write d_i for their incidence degrees. The row-bound test requires d_i≤b_i with b_i=1 for i=0,1,2,3 and b_i=2 for i=4,...,11. The four deleted-block neighbors have one remaining label apiece, so their label counts must be C_i=b_i−d_i. Since their sum is 20−16=4, the count of coordinates with C_i=2 is 0, 1 or 2. The test imposes only the mixed incidence demands for this row. A row admitted here might fail further constraints or fail to extend to a graph.

| Number of twos in C | Labeled admissible rows | Orbits |
|---:|---:|---:|
| 0 | 7,737,519 | 10,974 |
| 1 | 4,686,984 | 6,437 |
| 2 | 211,928 | 381 |
| All | 12,636,431 | 17,792 |

The row stabilizer interchanges the two active groups together with their selected endpoints, permutes the other four groups arbitrarily and can flip each inactive group. It has order 2·4!·2⁴=768. Orbit equivalence here is by permissible relabeling. No automorphism assumption on a completed graph is made.

## Two different exact counts

1. In census.cpp a fixed graph under a group permutation is a union of its edge orbits. A dynamic program records the twelve incidence degrees with capacities (1,1,1,1,2,2,2,2,2,2,2,2). For each edge orbit add its degree vector or skip it. Total degree 16 selects exactly eight edges. Signed cycle type on the four inactive groups, together with the swap choice on the two active groups, gives 40 conjugacy classes. Fixed-row counts for one representative of each class and its multiplicity are in counts.txt. Averaging over the group gives the orbit totals.
2. independent.cpp directly generates the admissible eight-element sets, pruning only when a label degree would exceed its cap. On first encountering a new set, it calculates all 768 permuted images and marks them visited in a bitset indexed by combinatorial rank. This independently counts the sets and their orbits, without using Burnside or generating functions. independent.txt records the result.

representatives.txt contains one representative of each orbit. The first number on a line is the number of residual twos; the following eight numbers are distinct neighbor-edge indices. Edge indices are zero-based in lexicographic order (i,j) with 0≤i<j<12, excluding the six mate pairs and the distinguished pair (0,2). For example, index zero is (0,3).

## Replay

    c++ -std=c++17 -O3 census.cpp -o /tmp/conway-row-census
    /tmp/conway-row-census
    c++ -std=c++17 -O3 independent.cpp -o /tmp/conway-row-direct
    /tmp/conway-row-direct /tmp/conway-row-representatives.txt

Compare the two result tables and the generated representatives with the supplied files. All results are finite computational counts; there is no claim that any of the remaining rows gives a Conway graph.
