# Counting the shared-label edges, far triangles and two-label near quotas

For a full sixty-vertex candidate D let t count its undirected triangles, s its shared-label edges and f the number of indices fixed by the permutation giving the last near crossing. Its near graph has exactly f triangles. Indeed its three color-to-color matches consist, in the chosen indexing, of two identities and that last permutation. A triangle can only use all three colors. A same-color near edge already has the central vertex as its unique common neighbor.

The ten-vertex star of each label p has five edges when the crossing fixes p and four otherwise, so s=48+f. For a far point x let j_x be the number of edges among its six near neighbors. Since the entire fourteen-vertex neighborhood of x is a matching, 6−2j_x near neighbors of x must pair with a far neighbor of x. This leaves 2+2j_x far neighbors paired together. Hence x lies on 1+j_x far triangles. The 36 cross-color near edges each have a unique common neighbor. Exactly 3f of these use a near vertex; each of the other 36−3f uses a far vertex. This counts Σ_x j_x, since same-color near edges already use their center. Thus

    t=32−f,  s+t=80.

In particular t is twenty or an integer from twenty-two through thirty-two. Eleven fixed indices are impossible for a permutation of twelve. Every far triangle uses three disjoint-label pairs because any shared label of adjacent far points is already their sole common neighbor. The edge count of the subgraph obtained by removing all shared-label edges is 160+t, and it contains precisely the same triangles.

For an independent early filter let P=EᵀDE+6(I+M)−14J, where E and M are endpoint incidence and the mate involution. In a completion P is the sum of the two other near matchings and of the last crossing and its transpose. Let l_p=P_pp/2∈{0,1}. Then f=Σ_p l_p. Every off-diagonal entry is at most three. If P_pq were four, both near matchings on the last two fibers would contain pq and the crossing would interchange p and q. The two near vertices u_p,v_p would have three common neighbors p,u_q,v_q.

The central triangle with the six near points indexed by p,q induces precisely 13+[p'=q]+P_pq+l_p+l_q edges. To see this, count the three central edges, six attachments, four edges from the root fiber to the other fibers, the root mate edge when present, and all remaining near edges on the six points. The latter contribute the last three terms involving P and l. The earlier nine-vertex edge count theorem excludes seventeen edges for any nine points of a Conway graph. Consequently

    [p'=q]+P_pq+l_p+l_q ≠ 4.

At a mate pair this forces P_pq≤2. If exactly one of p,q is fixed, crossing entries at both off-diagonal positions vanish, so the raw upper bound is two; the nine-vertex exclusion improves it to one. If both mate indices are fixed, P_pq is zero or two. For nonmates both of which are fixed, P_pq≤1. This strengthens simple nonnegativity and the prescribed row sums. The nine-point restriction uses the previously proved degree-fourteen result; only the counting identities are asserted at other valencies.

For valency k the shared-label edge count is (k−2)(k−6)/2+f. The far triangle count is (|D|(k−12)/2+3(k−2))/3−f, by the same matching and near-edge count with k−2 near vertices per color. In the positive valency-22 control, the counted 180 shared edges and 300 far triangles give the correct f=20. See the replay control.py.
