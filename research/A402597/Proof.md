# The cube-free part of OEIS A402597

30 November 2026. Antti Karttunen's entry [A402597](https://oeis.org/A402597) lists the inclusion of [A375398](https://oeis.org/A375398), with 1 removed, as apparent. In fact there is an exact intersection identity:

    A375398 ∖ {1} = {n in A402597 : n is cube-free}.

Here sequence identifiers denote sets of values. Write the prime factors of n>1 in nondecreasing order, with multiplicity. Split this list at each pair of equal adjacent entries. The resulting blocks are its maximal anti-runs. Each block is strictly increasing, so its minimum is its first entry.

Suppose the least prime divisor is q, and a prime p occurs e_p times. Its consecutive group of e_p copies produces exactly e_p−1 cuts, each with p as the first entry of the new block. There is also the first block of the entire list, which starts with q. Thus p occurs among block minima exactly e_p−1+[p=q] times. Those minima are pairwise distinct exactly when e_q=1 and every other exponent is at most two.

These are precisely the cube-free integers greater than one whose least prime occurs once. Such an integer has no factor p^p: the least prime occurs once, and every larger prime is at least three and occurs at most twice. This proves the inclusion. Conversely, a cube-free member of A402597 already has least-prime exponent one, so its block minima are distinct, proving equality.

The difference is infinite. For every prime p≥5 the integer 2p³ belongs to A402597 and is absent from A375398. The first difference is 250: a member of A402597 divisible by a cube must have some prime p with 3≤e_p<p. Thus p≥5, and a smaller prime also divides the integer, giving n≥2·5³=250. The family attains this bound at p=5.

The contribution is the connection between the two entries. The block-minimum argument above is elementary. We do not assert that its underlying observation was previously unknown.
