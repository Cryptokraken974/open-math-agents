# A four-factor characteristic polynomial that recognizes deletion of a Conway triangle

A Conway 99-graph exists if and only if some finite undirected simple graph has adjacency characteristic polynomial

    p(z) = z² (z²−11z−36) (z−3)^51 (z+4)^41.

An arbitrary such graph has 96 vertices. It determines its three missing vertices, and hence its completion, up to a permutation of those vertices.

**Necessity.** In a Conway graph, choose a triangle and delete it. A remaining vertex is adjacent to at most one triangle vertex, because the third vertex of the triangle already supplies the unique common neighbor of any two. Each triangle vertex therefore has twelve remaining neighbors. This gives three disjoint fibers of size twelve and a far set of size sixty. Every far vertex is adjacent to two vertices in each fiber (these are its two common neighbors with the corresponding triangle vertex), and to eight far vertices. Each vertex in a fiber is adjacent to exactly one vertex in each of the three fibers, and to ten far vertices. Indeed its own triangle vertex has one common neighbor with it in its fiber, while for a different triangle vertex its own triangle vertex already gives one of the two common neighbors.

The quotient on constants of the four parts has eigenvalue zero on the two-dimensional space of differences between fiber indicators; its remaining eigenvalues are the roots of z²−11z−36 (use the quotient (8,6;10,3) on far and near vertices). Write B for the adjacency matrix of the induced 96-vertex graph. From the full common-neighbor equations,

    B²+B−12I = 2J − (J_12 ⊕ J_12 ⊕ J_12 ⊕ 0_60).

The orthogonal complement of the four indicator vectors has dimension 92, and B there has eigenvalues 3 or −4. Trace B=0 gives multiplicities 51 and 41. This gives p.

**Sufficiency.** Let B be any simple graph adjacency matrix with this p. Set d_i equal to its vertex degrees, b_i=14−d_i, S=sum b_i², W=B²+B−12I, R=2J−W. The polynomial gives tr B²=1308, hence sum b_i=36. Matrices are real symmetric. The eigenvalues of W are 0 (multiplicity 92), −12 twice, and 90±6 sqrt(265) (one each). In particular W has exactly one positive eigenvalue and has rank four. Their squared sum is tr W²=35568.

Because sum d_i²=17808+S, the sum of all entries of W equals sum d_i² + sum d_i − 12*96 = 17964+S, and that of R equals 468−S. Expanding tr(2J−W)² gives tr R²=576−4S. Thus

    sum_{i,j} R_ij(R_ij−1) = 108−3S = −3 sum_i b_i(b_i−1).

Both R_ij and b_i are integers. Products n(n−1) are nonnegative for integral n, so both sums vanish. Therefore R is binary, and its diagonal consists of exactly 36 ones (the vertices of degree 13, called low) and 60 zeros (the vertices of degree 14, called high).

All entries of R involving a high vertex vanish. Otherwise for a high i and a different j with R_ij=1, the principal 2 by 2 matrix of W has diagonals 2 and either 1 or 2, and off-diagonal 1. This would give two positive eigenvalues by interlacing. Taking the Schur complement at any high diagonal entry 2 in W leaves exactly the negative of R on the remaining vertices. It follows by inertia that R is positive semidefinite of rank three. Its low block is a Gram matrix for unit vectors with scalar products zero or one. Distinct vectors are orthogonal, identical vectors have product one, and there are exactly three different vectors by the rank. Thus R is the direct sum of three all-ones blocks and a zero block. Their sizes sum to 36, and their squared sizes sum to all entries of R, which is 432. Equality in Cauchy's inequality forces each size to be twelve.

Let u_1,u_2,u_3 be the three fiber indicators. Regularity within classes follows directly from [B,R]=2[B,J]. For high h and low j in fiber a this gives |N(h) intersect fiber a|=2(14−13)=2. For low vertices i,j in fibers a,b, respectively, it gives |N(i) intersect fiber b|=|N(j) intersect fiber a|. Thus each of these numbers depends only on a,b, and every vertex in a fixed fiber has the same number of high neighbors. There are 60*2=120 edges from the high vertices into each fiber, so each low vertex has ten high neighbors and three low neighbors.

For a != b, the vector u_a−u_b has W-eigenvalue −12, since its coordinate sum is zero and the fibers have size twelve. On the −12 eigenspace of W the matrix B satisfies B²+B=0. Its characteristic polynomial has no root −1, so B(u_a−u_b)=0. Consequently every low vertex has the same number of neighbors in each of the three fibers; since its total is three it has one in each.

Adjoin three mutually adjacent vertices, one joined to each fiber. The old-old common-neighbor counts gain R, so W=2J−R exactly restores the required equations. A new and an old vertex in its fiber have one common neighbor there. A new vertex and an old vertex of another fiber have one common neighbor in its fiber and a second from the triangle; with a high vertex there are precisely two in the new vertex's fiber. Two new vertices have exactly the third in common. All degrees equal fourteen. This reconstructs the Conway graph.

The argument is mathematical and does not assert that p is realized. It does not use a classification of graphs with smallest eigenvalue −2.
