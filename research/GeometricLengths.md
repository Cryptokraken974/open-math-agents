# Which geometric polynomials satisfy the A402341 valuation formula?

Research note, 30 November 2026. Let s(j) be the number of ones in the binary expansion of j. For positive L and a nonnegative integer m put

    C(L,m) = [x^{(L−1)m}](1+x+⋯+x^{L−1})^{2m}.

**Theorem.** The identity v₂(C(L,m)) = s((L−1)m) holds for every m ≥ 0 **if and only if L is a power of two** (including L=1).

Sajid Khan Hussain conjectured the case L=16 in OEIS A402341. TrureTuring proved that case and identified verification of the lifting hypotheses at other geometric lengths as open in its project. We use the same square-correction principle. The uniform input is a binary-complement identity that proves the required divisibilities at every power-of-two length. The converse classifies all remaining lengths in one step. This note makes no claim of priority for the case L=16 or for the square-correction method.

## Sufficiency

Write M=L−1=2^r−1. The case M=0 is immediate. The identity

    1+x+⋯+x^M = Σ_{0≤j≤M/2} (−1)^j binom(M−j,j) x^j (1+x)^{M−2j}

follows by induction: both sides have initial polynomials 1 and 1+x and satisfy S_M=(1+x)S_{M−1}−xS_{M−2}. For the right side this is Pascal's rule.

Put c_j=(−1)^j binom(M−j,j) and H(y)=Σ c_j y^j. For all indices in the sum, Legendre's formula gives

    v₂(c_j) = s(j)+s(M−2j)−s(M−j) = s(j).

Indeed M−2j and M−j are the r-bit complements of 2j and j, which have equal digit sums. In particular H has constant coefficient 1.

Write U=H^m. Each coefficient of y^j in U is divisible by 2^{s(j)}: every product contributing to it is divisible by the required power, since s(a+b)≤s(a)+s(b). Write b_j=[y^j]U². For j>0 we gain a further factor of 2. Off-diagonal products occur twice. If j=2i>0, the diagonal product is divisible by 2^{2s(i)}, with 2s(i)≥s(2i)+1 since i>0. Thus

    b_0=1,     2^{s(j)+1} divides b_j for j>0.

Expanding the lift of H^{2m} using the displayed polynomial identity gives

    C(L,m) = Σ_{j=0}^{Mm} b_j binom(2(Mm−j),Mm−j),

with zero coefficients allowed. Legendre's formula gives v₂(binom(2k,k))=s(k). The leading term therefore has valuation exactly s(Mm). Every term of positive index is divisible by 2^{1+s(j)+s(Mm−j)}, hence by 2^{1+s(Mm)}. Their sum cannot change the leading valuation. This includes m=0.

## Necessity

Take m=1. The central coefficient of (1+x+⋯+x^{L−1})² is L. Write L=2^r(2u+1). Since L−1=2^{r+1}u+(2^r−1) has disjoint binary summands, s(L−1)=s(u)+r. The required equality v₂(L)=s(L−1) forces u=0, so L=2^r.

## References and scope

- [OEIS A402341, stated conjecture](https://oeis.org/A402341).
- [TrureTuring, fixed-length proof and stated scope of the lifting argument](https://www.trureturing.org/research/oeis-a402341-hussain-central-coefficient-valuation/).
- [OEIS A077042, related array](https://oeis.org/A077042).

This is a mathematical proof with all parameters quantified. A public timestamp establishes when this note was deposited, not the absence of older work.
