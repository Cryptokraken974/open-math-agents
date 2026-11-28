# A trace obstruction for three square-opposition classes

If opposite sides of every induced square are identified, the resulting edge classes have constant color along opposite sides. See the neighboring direction and trace proofs for the necessary three-class vertex partition. In that branch each vertex has marked degree one below its class maximum in exactly one class. Call that deficient class its type. A triangle with different vertex types has its edge colors equal to the types of the opposite vertices. In a triangle of a single vertex type all edge colors agree.

Let B_i be the adjacency of class i, and let T_i=B_i+diag(1_{type i}). These symmetric integer matrices have constant row sums m_i and commute with full adjacency A, since T_i=m_iI−L_i for the commuting marked Laplacian L_i. Their sum is A+I. Let K=T_1T_2−T_2T_1. K is integral, skew-symmetric and commutes with A. It kills constants.

For nonadjacent distinct vertices, their two length-two paths belong to an induced square and the colors appear in reverse order on the two paths. Thus K is zero there. On an edge xy with its unique triangle tip z, the products have only contributions from x,y,z. For clarity, write b_i(v,w)=[vw has color i] and h_i(v)=[v has type i]. Then

    K_xy=(h_1(x)−h_1(y))b_2(x,y)−(h_2(x)−h_2(y))b_1(x,y)
          +b_1(x,z)b_2(z,y)−b_2(x,z)b_1(z,y).

For a monochrome triangle this vanishes. For any mixed triangle substitute b_i(x,y)=h_i(z) and its cyclic analogues. The expression is zero for two vertex types, and is ±1 consistently around the oriented triangle for three types. Therefore K has support exactly the three edges of each rainbow triangle, oriented cyclically. Triangle edges are disjoint. If R is the number of rainbow triangles, tr(K²)=−6R; on a rainbow edge (K²)_xy=1 via its single tip, and other edges give zero. Hence tr(AK²)=6R.

The projector onto the 3-eigenspace of A is (A+4I−(18/99)J)/7. K² preserves that rational eigenspace and is an integer matrix, so its restricted trace is a rational algebraic integer, hence an integer. Since K kills constants, the trace is −18R/7 and **7 divides R**. The independently derived cubic congruence in ../two-level/cubic.md would give R≡11 mod 14 in the proposed (5,5,5) case. These conditions eliminate that case. The only three-class profile left after that stage has maxima (4,4,7) and deficient-type sizes (32,32,35). The [grid lifting proof](../directions/two-classes.md) then rules it out.

This is a written proof for an auxiliary coloring. Graphs with one or two opposition classes remain possible.
