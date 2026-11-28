# Independent enumeration of cyclic twelve-row starters

For labels Z/12 with mates at difference six, let the twelve anchored far points have labels {i,i+1}. Rotate all twelve anchored neighborhoods by +1. The rest of the graph may have no symmetry. Write D for the eight far neighbors of the zero anchor. Every valid far label is uniquely {p,p+d} with d in 1,...,5 and p in Z/12, so encode D by five subsets S_d of Z/12. The program enumerates those subsets, separately from the direct eight-element-choice census.

Write k_d=|S_d|. For a rotation t, the far-overlap term is the sum of |S_d intersection (S_d+t)|. The adjacency term is 1 for t in S_1. Reciprocity is the condition S_1=-S_1 with 0 excluded. Translation of the two unknown signed two-element fibers A and B must give twelve distinct pairs in each fiber, so neither has difference six. Each therefore adds one overlap at its positive undirected difference, in the equations for t=1,...,6. The known initial label pair {0,1} adds one at t=1. Each sum of the far-overlap, adjacency, and the three fiber terms must be two. Summing the eleven nonzero translates gives the pruning equation

    sum_d k_d(k_d-1) + k_1 = 16.

For an outside representative {0,d}, the already fixed anchor neighbors are the translates with indices -S_d, and their label degrees cannot exceed 2 minus the indicator of membership in {0,6,d,d+6}. The corresponding quota for the zero anchor leaves the degrees of A plus B. Given those residual degrees the program tries every allocation of the four endpoints, imposing the required displacement totals, fiber injectivity and global interchange normalization A<B. Equality A=B is impossible: the same-index pair of near vertices in these two colors already has one common neighbor in the first near color, and would both occur in two far rows.

Compile and run:

    c++ -O3 -std=c++17 audit.cpp -o audit
    ./audit > independent.txt

All 1,846 normalized templates match the direct enumerator individually. The SHA-256 of the output lines sorted lexicographically by ASCII bytes, with a newline after every line, is 042e935bab5b77d1790236503b210b2c0a597903d380825d078f40a9644de1f0. Its lines have the format A-mask B-mask and the eight edges in lexicographic endpoint order. These are necessary local tests only. Further exclusion of these templates requires testing extension.
