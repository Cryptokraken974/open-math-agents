# Recovering the 18-vertex quotient from unsigned far incidences

Fix a triangle in a hypothetical strongly regular (99,14,1,2) graph. Its three vertices have disjoint near fibers A,B,C of size twelve. Each fiber is internally a perfect matching, and the crossing between any two fibers is a perfect matching. Every remaining (far) vertex sees two vertices in each near fiber. The far vertices correspond bijectively, in each fiber, to unordered pairs of its vertices other than the six internal matched pairs. Indeed two points in a fiber already share their central vertex. A matched pair can share no more neighbors and has no common near neighbor. A nonmatched pair cannot share another near neighbor by the matching rules, and therefore shares exactly one far neighbor.

Forget the choice between the two endpoints at each of the six internal pairs in each near fiber. Each far point becomes an edge of K6 in each of three colors: two different pair-blocks are touched. Every K6 edge occurs four times in each color, one occurrence for each sign choice. The following gives information from this 60-row unsigned table before looking for signs or choosing far adjacencies.

For ordered colors A,B, let t_ij count far rows touching the ith matched pair in A and the jth matched pair in B. Form the six-by-six arrays

    S_ij = 8 - t_ij,       m_ij = floor(S_ij/3),       n_ij = S_ij mod 3.

The array m counts actual near edges between these pair-blocks. The array n counts the two-edge crossings from A to B through the third color C. Both arrays have nonnegative integer entries and every row and column sums to two. This determines, from the unsigned table alone, the entire near graph after contracting the 18 internal matching edges and preserving multiplicities of crossing edges.

To prove this, restore individual near indices temporarily. Let I_A be the individual near-versus-far incidence matrix and M_A the involution exchanging mates in A. Let P_AB be the permutation adjacency from A to B and R_AB=P_AC P_CB. The strongly regular pair counts for x in A, y in B give

    L_AB = 2J - I_A I_B^t = P_AB + M_A P_AB + P_AB M_B + R_AB.

Indeed no central vertex sees x and y together. A common neighbor in A, B or C contributes respectively the second, third or fourth term on the right. Sum over one two-by-two mate block. The left side is 8-t_ij, since no far vertex can see two vertices in the same mate pair. Each of the first three terms contributes the same block count m_ij. The final term contributes n_ij in {0,1,2}. Radix three now gives the formulas above.

There is a second unsigned check costing at most 64 alternatives per ordered color pair. At each of the six C-pair blocks, m_AC gives the two A-stubs and m_CB gives the two B-stubs above it. Choose one of the two pairings between these A- and B-stubs, and sum the resulting A,B counts. The prescribed n_AB must occur in this list. This check is necessary in all three directions. It does not claim that choices made in different directions automatically glue, or that a passing table has any signed lift.

The connected components of the ordinary near graph are exactly the lifts of the components of the 18-vertex quotient, since an internal matching edge connects both points above each quotient vertex. A three-vertex component of the quotient lifts to a cubic graph having two points of each color. Normalizing two crossings to the identity shows that the remaining crossing gives either a triangular prism or K3,3. The latter is impossible, since two of its points would have three common neighbors. Conversely a triangular prism component contracts to three vertices. Such prisms correspond bijectively to the 3-by-3 rook grids containing the central triangle: in each fiber a grid selects a mate pair, and all nine near-crossing edges of its six near points are accounted for. Thus the unsigned table gives the exact grid count.

## Signed fibers

If far incidence is given with individual near indices, stronger tests hold. Subtract from each entry of the two-by-two block of L the integer m for that block. The resulting matrix K equals R_AB - M_A P_AB M_B, because the sum of the four possible mate-flips of P_AB has every entry equal to m on this block. Every row and column of K must be zero or have one +1 and one -1; nonzero rows identify both permutations in that row. For a proposed incidence, once one chooses P_AB that agrees with m, R_AB is forced. If P_BC is also chosen, then P_AC=R_AB P_BC is forced, after which all ordinary near-pair identities can be checked.

For a projected table m with d doubled cells, exactly 2^(12-d) lifts to an individual permutation have this m. In its 2-regular bipartite multigraph, every nondoubled vertex has two distinct incident edges to assign to its two individual indices. A doubled cell forms an isolated component and permits two bijections of the two individuals on its two sides. This gives 2^(12-2d) times 2^d. Thus at most 2^24 pairs of candidate permutations are needed from complete signed far incidence, often many fewer. This enumeration completes only the near-pair checks; the far adjacency and mixed identities still matter.

All K matrices vanish exactly when the near graph is a disjoint union of six triangular prisms. Relabel individual vertices so that P_AC=P_BC=I, write P_AB=Q and apply the zero equations to the three pairs. They give I=M_A Q M_B, Q=M_A M_C and Q^t=M_B M_C. Comparing the first two gives M_B=M_C, then Q=I, then M_A=M_B. This is the prism structure and gives the converse as well.

Run python3 radix.py. It verifies the integer identities in 200 arbitrary local permutation systems, then checks independently computed far-incidence data at four triangle rootings of the known 243-point analogous graph. The analogous three fibers have ten internal pairs each. These controls validate the arithmetic and permutation identities without deciding the 99-vertex existence question.
