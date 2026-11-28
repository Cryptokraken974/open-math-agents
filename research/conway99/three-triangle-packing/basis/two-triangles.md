# A singular 39-point Gram matrix between two triangles

Every Conway graph has two induced triangles T,U with no edges between them. Fix T: each of its sixty far points has fourteen neighbors paired into seven triangles, of which only six neighbors are near T. At least one of its seven pairs consists of two far neighbors, so there is a triangle U entirely far from T. The following statements hold for every such pair.

The 93 remaining vertices split according to which triangles they see. A vertex meets at most one point of a triangle since any pair already has its common neighbor. Each center point of T has exactly two common neighbors with each point of U. Each of the nine pairs therefore contributes two vertices seeing both triangles and these 18 are distinct. Write M for this set, X,Y for the two sets of vertices seeing just T and just U, and Z for the joint far set. Each triangle has 36 near points, so the four sizes are 18,18,18,39.

Let q=e(M) and h(v)=|N(v)∩M|. Every vertex near a given triangle sees exactly one other near vertex in each of its three colors. To see this, use the unique common neighbor with its own triangle point and, at each of the other two triangle points, subtract the center common neighbor from the two prescribed ones. A vertex far from a triangle sees exactly two near points in each color. Subtracting intersections gives the following exact neighbor table ordered as M,X,Y,Z,centers. The last entry combines both triangles.

| Type of v | M | X | Y | Z | Centers |
| --- | ---: | ---: | ---: | ---: | ---: |
| M | h | 3−h | 3−h | 6+h | 2 |
| X | h | 3−h | 6−h | 4+h | 1 |
| Y | h | 6−h | 3−h | 4+h | 1 |
| Z | h | 6−h | 6−h | 2+h | 0 |

Counting from M gives sums of h over M,X,Y,Z equal to 2q,54−2q,54−2q,108+2q. In particular e(Z)=93+q. The central h values are all six. Using A²=12I−A+2J on the indicator of M now gives

    Σ_{v in M,X,Y,Z} h(v)² = 648−2q.

Fixing a class of size n, h-sum s, and writing s=an+b with 0≤b<n, its squares sum to at least (n−b)a²+b(a+1)². The bound follows by transferring one unit from any larger value to another at least two smaller. The four minima sum to 624 at q=15, already greater than 618. The integer values q=15 through 27 all fail the same test; 27 is the trivial maximum since M has degree at most three. The included scalar replay lists every case. Hence **q≤14 and 93≤e(Z)≤107**. At q=14 there are only 24 class-degree histograms up to interchanging T,U. They all satisfy aggregate integer constraints on edge counts between degree types, so this extra relaxation gives no further exclusion. No conclusion that q=14 occurs follows.

In the 44-dimensional full representation L=27I−9A+J, the six centers have two principal triangle blocks 36I−8J and an all-ones crossing block. This Gram is positive definite: the within-triangle difference eigenvalues are 36, and on the two constants the matrix is [[12,3],[3,12]]. All vectors of Z have cross column 1 on the six centers. Orthogonally eliminating the centers subtracts 6/15=2/5 from all Z–Z products. Multiplication by 5/3 gives the necessary condition

    45I−15 A[Z]+J is positive semidefinite of rank at most 38.

In particular it is a singular, explicitly specified integer matrix on the 39 vertices of Z. Its rank is at least 26: its trace is 39·46, and its trace square is 39·46²+39·38+390e(Z), so the trace-rank inequality and e(Z)≤107 suffice. If the rank is 38, those 39 points together with the fixed centers already span the full space. Otherwise at most twelve additional independent projected points are required to span it. This does not assert universal reconstruction from the 39-point input alone without residual choices.

In the ternary control, two anticomplete triangles have analogous class orders 18,42,42,135. The coefficients 6,4,2 in the Z-neighbor column increase by eight, and A²=20I−A+2J. The code tested all 300 anticomplete partners of one fixed triangle against the exact neighbor and square-sum identities. Their q values were zero in 240 cases and eighteen in 60. The bound q≤14 is specific to the 99-point parameters.
