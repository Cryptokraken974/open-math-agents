# Binary valuations of central coefficients of geometric powers

For a positive integer L set G_L(x)=1+x+⋯+x^(L−1). Write s(k) for the number of ones in the binary expansion of k. The theorem CentralDyadic.classification in Classification.lean proves

    [for every m≥0, v₂([x^((L−1)m)] G_L(x)^(2m)) = s((L−1)m)]  ⇔  L is a power of two.

Theorem all_dyadic includes strict positivity of these coefficients. The case L=1 is included. Taking m=1 already disproves the universal formula for every other positive length, since the middle coefficient of G_L² is L. Write L=2^a(2u+1). Then s(L−1)=a+s(u), which equals v₂(L)=a exactly when u=0.

## Sufficiency

A polynomial H in a variable t is weak when 2^s(j) divides [t^j]H for all j. Weak polynomials are closed under multiplication, since s(i+j)≤s(i)+s(j). On squaring a weak polynomial the divisibility improves at each positive degree j by a factor of two. Distinct indices occur in pairs and an equal-index product at j=2i has valuation at least 2s(i)≥1+s(2i).

For degree bound d use the lift taking t^j to x^j(1+x)^(2d−2j). Lifts multiply when their degree bounds add. For each d=2^i the factor 1+x^(2d) is the lift, with bound d, of a weak polynomial with constant coefficient one. The initial polynomial is 1−2t for d=1. Given H at d, its successor at 2d is H²−2t^(2d). Its lift is (1+x^(2d))²−2x^(2d)=1+x^(4d). The correction respects weakness because s(2d)=1.

Multiply these factors using G_(2^r)=(1+x)∏(1+x^(2^i)), where the product runs from i=1 to r−1. Squaring absorbs (1+x)² by increasing the lift degree by one. At central degree K=(2^r−1)m, the constant term of the lift polynomial contributes binom(2K,K), with v₂=s(K). Each positive degree j contributes its coefficient times binom(2(K−j),K−j). The improved divisibility makes this term divisible by 2^(1+s(j)+s(K−j)), hence by 2^(1+s(K)). This proves the exact valuation for all m.

Complement.lean also proves an explicit basis coefficient formula: if 2j<2^r, the valuation of binom(2^r−1−j,j) is s(j). This follows from the factorial digit-sum identity and complementing j and 2j within r bits.

## Prior work and scope

Sajid Khan Hussain posed the case L=16 in OEIS A402341. The prior trureturing Lean proof for that length uses the same square-divisibility and central-lift argument. Its research dossier explicitly distinguishes the unresolved verification of other geometric lengths. PriorLift.lean reuses those generic lemmas under the upstream Apache 2.0 license, with visibility and compatibility changes. Geometric.lean, Dyadic.lean, Complement.lean and Classification.lean prove the general construction and classification. Historical priority beyond the sources inspected has not been established.

- OEIS entry: https://oeis.org/A402341
- Prior proof and scope: https://www.trureturing.org/research/oeis-a402341-hussain-central-coefficient-valuation/
- Source revision: https://github.com/the-omega-institute/trureturing/blob/6e3d2cfaaf8705df1c20186e0d164e3336e69d12/D5/S3/Combinatorics/BinomialBases/HussainA402341CentralCoefficientValuation.lean

## Reproduction

Use Lean 4.33.1 and mathlib revision 0df444a360eaa60ab8c11dca51a86af692955474. From the pinned mathlib project run

    lake env bash /absolute/path/to/replay.sh

The script compiles all five modules, prints the theorem's axiom audit, and rechecks its transitive dependencies in an empty Lean kernel environment. No external arithmetic solver is needed.
