# Independently split colors on a cyclic far neighborhood

Keep the assumptions and notation of AUDIT.md for the cyclic far neighborhoods. The two near pairs of each anchored row may now be chosen independently; their colors need not respect this rotation. All remaining rows and the near graph need only satisfy the listed necessary constraints.

For each label p the twelve combined near-pair degrees sum to four, since the row mixes four symbols and translates cyclically. If h_p of its occurrences are in the A fiber, the B fiber has 4-h_p. Its contribution to the 66 unordered row-pair overlaps is binom(h_p,2)+binom(4-h_p,2) = 2+(h_p-2)^2. The E fiber contributes twelve overlaps. Every required total pair score is two. Summing the 66 pair equations gives

    6 [sum_d |S_d|(|S_d|-1) + |S_1|] + sum_p(h_p-2)^2 = 96.

Thus sum k_d(k_d-1)+k_1 <= 16. Equality is no longer compulsory. Enumerate the five subset masks S_d exactly as in the independent fixed-fiber census. Prune excessive cyclic pair overlaps, negative mixed budgets at the zero point, and over-budget reciprocal occurrences forced at points outside the twelve anchors. There are 801,816 unsigned starts surviving these preliminary tests. The residual degree entries in {0,1,2} prescribe which labels occur in both near fibers or in exactly one. Every row contains two points in each fiber, so there are at most six ways to split its required degrees. When all residuals are even, both near pairs would coincide in every row, which would give two far common neighbors to same-index symbols in different near fibers that already share an E-vertex. Otherwise all rows have distinct A and B as unordered pairs in that row, so use one global swap to fix A_0<B_0 (integer binary masks).

The complete backtracking tries each permitted ordered split for each of the twelve rows. Every pair of anchored rows must meet its exact residual common-neighbor count. Within each of the three near fibers each unordered pair occurs at most once. For different fibers, occurrences of a pair of signed labels must be at most two, with the following exceptions (at most one). A_p and B_p already share E_p. E_p and A_p/B_p are adjacent; E_p and A_(p+6)/B_(p+6) already share E_(p+6).

Compile and run:

    c++ -O3 -std=c++17 every.cpp -o every
    ./every | gzip -1 > every.txt.gz

Exactly 6,290 unsigned starter neighborhoods survive. Together they have 23,668 distinct signed lifts modulo the one global color swap. Of these, 1,844 rotate both signed fibers at every step, 5,018 interchange both colors at each step, and 16,806 do neither. The complete output, or a replay, is material for testing extension to another vertex without assuming anything about the symmetry of its neighborhood.

Each line lists D's eight edges followed by twelve A-mask,B-mask pairs in cyclic order. The t-th D neighborhood rotates the list by t. All 12 A/B pairs must be read verbatim. This experiment only covers starters with a chosen cyclic twelve-row far neighborhood. It does not imply that a general Conway exterior would have such a configuration.

Relabelings preserving the anchor cycle give a further quotient. A rotation by t takes signed row i-t to row i with all its label indices increased by t. It fixes the zero D starter as an edge list because the D rows are cyclic already. The reflection p -> 1-p fixes the zero anchor, reflects D_0 and interchanges row i with row -i. After each transformation choose the global color order giving A_0<B_0. dihedral.py enumerates all images, checks that they occur in the original list, and partitions all 23,668 distinct starters into 5,482 orbits. The orbit counts at sizes 2,4,6,8,12,24 are respectively 3,431,514,829,160,388,160. No symmetry of a possible full graph is needed to identify relabeled starters.
