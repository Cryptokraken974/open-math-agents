# Recognizing and filling seven arbitrary holes in the Conway graph

For an undirected simple graph on 92 vertices with adjacency matrix A, degree vector d, and all-ones matrix J, form the integer matrix

    b = 14·1 − d,           C = 7(12I + 2J − A² − A) − bbᵀ.

A Conway graph exists if and only if there is an input graph for which C is positive semidefinite and has rank at most six. Every input passing this single test completes to a Conway graph by adjoining seven vertices. The induced graph on the 92 old vertices is preserved. No degrees, edge count, deletion pattern, or labels for the missing vertices need to be guessed. The same statement holds for k arbitrary missing vertices, 1≤k≤7, with k in place of 7, (99−k) vertices, and rank bound k−1.

## Necessity and a real completion

Write n=99−k. If X is the cross-adjacency to k deleted vertices, then X1=b and XXᵀ=12I+2J−A²−A. Thus C=X(kI−J)Xᵀ has the required properties.

Conversely set W=27I−9A+J, T=I−J/99 (on the n retained coordinates). T is positive definite, T⁻¹=I+J/k, and direct expansion gives

    63W−WT⁻¹W = 81C/k.

Consequently S=T⁻¹ᐟ²(W/63)T⁻¹ᐟ² has S−S² positive semidefinite of rank at most k−1. All eigenvalues of S are in [0,1], and at most k−1 of them are strictly between zero and one, counted with multiplicity. S is the compression of an orthogonal projection on a space of dimension 98. Each interior eigenvalue λ uses one extra dimension via the rank-one projection with diagonal λ,1−λ and off-diagonal √(λ(1−λ)). Give unused extra directions the zero projection.

Take the centered simplex u_i=e_i−(1/99)1 for i=1,…,99 in the 98-dimensional space 1⊥. The first n have Gram matrix T and can be isometrically identified with T¹ᐟ²e_i in the compression space. Extend this isometry to dimension 98. Let W′ be 63 times the Gram matrix of the projected simplex vectors. Its old block is W, W′1=0, and (W′)²=63W′ because the simplex vectors form a Parseval frame. The real symmetric matrix

    A′ = (27I+J−W′)/9 = [ A   X ; Xᵀ   Y ]

agrees with A on the old vertices. It has row sums 14 and satisfies (A′)²+A′=12I+2J (on 1⊥ it has possible eigenvalues 3,−4; on constants it acts as 14). We next show that all missing vertices can be peeled from this real completion without making guesses.

## A private neighbor always exists

Each old cross row x_i has sum and squared norm both equal to b_i, so b_i is an integer in [0,k]. Its inner products with every old row are integral because XXᵀ=12I+2J−A²−A. Write t=Y1 and let n₁ count old rows with b_i=1. The row sums and the new-new block of the quadratic identity give

    ∑b_i = 14k−∑t_j,
    ∑b_i(b_i−1) = 2k(k−1)−∑t_j².

Indeed XᵀX=12I+2J−Y²−Y and ∑b_i²=1ᵀXᵀX1. For nonnegative integers b_i, the difference b_i−b_i(b_i−1) is at most the indicator of b_i=1. Therefore

    n₁ ≥ k(16−2k) + ∑t_j(t_j−1) ≥ k(16−2k) − k/4 > 0

for 1≤k≤7. In particular at least thirteen old vertices have degree 13 when k=7.

## Recover one vertex

Take any index p with b_p=1 and let e=x_p. This is a unit vector with 〈e,1〉=1, so an orthogonal transformation fixing 1 takes it to the first missing coordinate vector. Apply this transformation to the missing coordinates of A′. The two global matrix identities still hold. For every old row x of size a=〈x,1〉=||x||², Cauchy's inequality on the components perpendicular to 1 bounds its projection onto e:

    |〈x,e〉−a/k| ≤ √((k−1)a(k−a))/k.

Over 0≤a≤k the lower and upper bounds lie in [(1−√k)/2,(1+√k)/2], using the dot product of two length-one planar vectors after substituting a/k=(1+s)/2. For k≤7 the only possible integer values are 0 and 1. Thus the complete column from the old vertices to the new first vertex is binary. It is exactly the pth column of XXᵀ, with its diagonal value 1. This step is deterministic.

It remains to exclude a loop on the new vertex. The lattice L generated over the integers by 1 and all old rows x_i is integral. Moreover ||v||² and 〈v,1〉 agree modulo 2 for every v∈L: they agree on generators, and all cross terms in a squared norm are even. From XY=2J−AX−X the vector Ye belongs to this lattice. The first new diagonal δ=〈e,Ye〉 is integral. Since the old-to-first-new column is binary, the diagonal and the row sum equations for the first new vertex give

    ||Ye||² + δ = 〈Ye,1〉.

Thus δ is even. The same equation can be written in the first-new-coordinate basis as

    (2δ)² + ∑_{j≠1}(2Y_{1j}−1)² = k−1.

It follows that δ=0. The enlarged old graph is simple. Its residual k−1 missing coordinates still satisfy the same real identities; thus its updated C is positive semidefinite of rank at most k−2, directly from the Gram formula in the necessity direction. Repeating this step recovers all missing vertices. Any genuine completion must contain each recovered column because its pivot has only one unseen neighbor, proving uniqueness up to permutation of the added vertices.

## Certificate and scope

The theorem is a mathematical proof without an enumeration of input graphs or an appeal to an unclassified lattice. The accompanying Python program checks C by exact integer arithmetic, reconstructs every missing vertex, and verifies all 4,851 common-neighbor conditions of a returned 99-vertex graph. Its positive controls use arbitrary seven-vertex deletions of the known 243-vertex graph with common-neighbor parameters 1 and 2. The control checks that the original hidden neighborhoods are recovered. A one-edge perturbation of the retained graph is also tested. This does not assert that a qualifying 92-vertex graph has been found.
