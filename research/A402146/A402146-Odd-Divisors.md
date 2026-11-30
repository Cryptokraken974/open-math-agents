# Odd divisors count the positions of 1 in OEIS A402146 by prime-index sum

30 November 2026. Gus Wiseman's [OEIS A402146](https://oeis.org/A402146) records an apparent counting identity with [A001227](https://oeis.org/A001227). Here is a direct bijective proof, including the precise weighting.

Let p_i be the i-th prime (p₁=2). For a positive integer h with prime exponents c_i, put w(h)=Σ i c_i (OEIS A056239). A402146(h) is the number of distinct orderings of the multiset with c_i copies of i which start at 1 and in which the next letter is at most one more than the maximum already seen. The empty word is allowed for h=1.

**Theorem.** For each N≥1, the number of h with w(h)=N and A402146(h)=1 is the number of positive odd divisors of N.

**Characterization.** For a nonempty valid word the indices present must form an initial interval 1,…,k, and their first occurrences must appear in that order. Conversely these two conditions suffice. For prescribed positive multiplicities c₁,…,c_k, put t_i=c_i+⋯+c_k. Then the number of admissible words is

    ∏_{i=1}^k binom(t_i−1,c_i−1).

Indeed the first letter must be 1. Choose the other c₁−1 positions of this letter among the t₁−1 remaining positions. After deleting all the ones and subtracting one from each remaining letter, the same rule applies to the shorter word. Reconstruction is unique. Iteration gives the formula. Thus there is exactly one word precisely when c₁=⋯=c_(k−1)=1 and c_k=r≥1: for i<k the lower argument c_i−1 is strictly below t_i−1 and is positive exactly when the corresponding factor exceeds one. The last factor equals one.

**Bijection.** Such an h is uniquely (p₁⋯p_(k−1)) p_k^r. Its weight is

    N = 1+⋯+(k−1)+kr = r+(r+1)+⋯+(r+k−1).

These are exactly the decompositions of N as consecutive positive integers. In particular 2N=k(2r+k−1), with a smaller factor k and a larger factor of opposite parity. The odd factor is an odd divisor of N. Conversely, for an odd divisor d of N take k=min(d,2N/d) and b=max(d,2N/d). The two factors have opposite parity and cannot coincide. Hence r=(b−k+1)/2 is a positive integer. These constructions are inverse. The empty word contributes separately at weight zero.

For example N=6 has odd divisors 1 and 3. The consecutive sums are 6 and 1+2+3, giving h=2⁶=64 and h=2·3·5=30. Both integers have exactly one permitted word.

The consecutive-sum/odd-divisor bijection is classical. The contribution here is the explicit connection with Wiseman's November 2026 observation. This is a mathematical proof; no claim of global priority follows from a repository timestamp.
