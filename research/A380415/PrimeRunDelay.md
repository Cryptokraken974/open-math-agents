# Why a fixed merger delay is a strong extra conjecture

For every positive cut b, a prime-only trajectory from horizon n down to b dominates strictly the state of every shorter horizon m with b≤m<n. At cut m the longer trajectory is positive and the shorter is zero. At a subsequent shared layer the longer trajectory uses an input prime x, attaining φ(x)=x−1. The shorter input y<x satisfies φ(y)≤y−1, since y>1. Strict ordering therefore persists. MergerDelay.lean proves this comparison for every positive b and all m,n satisfying the ordering. It does not assume monotonicity of the totient.

There is a conditional obstruction to fixed-depth approaches. Assuming Dickson's conjecture on simultaneous primes in admissible linear forms, for every fixed L there are infinitely many horizons which cannot merge with any earlier horizon within their first L layers. Here the earlier horizon must be defined at the common cut. This neither refutes the parent nor the sixteen-layer anchor reduction: that reduction fixes the shorter tail's length, and the longer tail can have unbounded length.

Indeed, on the prime-only trajectory the input k steps inward from the initial input (k=0 at the innermost layer) is

    f_k(n) = (2k+2)n − (k²+3k+1).

Successive prime steps yield this identity by summing the added offsets minus one. All finitely many f_k, 0≤k<L, are admissible simultaneously. They are always odd. For an odd prime p, the set Q of squares modulo p is a nonempty proper subset. Some square t² has t²+4 outside Q, since Q+4⊆Q would force equality and translation by 4 generates the field's additive group. Choose 2n−1=t mod p. The identity

    4 f_k(n) + (2(n−k)−3)² = (2n−1)²+4

then rules out p|f_k(n) for every k. Thus there is no fixed prime divisor of the product. Dickson's conjecture yields infinitely many n making the first L inputs all prime. Applying the unconditional comparison at each positive cut gives the claimed nonmerger. The Dickson implication here is a written mathematical argument. The comparison is kernel-checked Lean.

As an unconditional control, a sieve over 400≤n≤409600 gives a longest initial prime run of length 10, first attained at n=32592. The program verifies the next input is composite and exhausts the interval. Run python3 prime_run_control.py. For the statement of Dickson's conjecture see https://mathworld.wolfram.com/DicksonsConjecture.html .

More generally define D(b,n) as the sum of x−1−φ(x) over the arguments from n down to the positive cut b. Write E(n)=n(n−1). Unrolling gives T(b,n)+D(b,n)+E(b)=E(n). Consequently two horizons meet at b exactly when their cumulative losses differ by E(n)−E(m). Even a single composite input may leave the larger trajectory strictly ahead: matching any shorter horizon requires a loss of at least 2(n−1). MergerBudget.lean checks both directions of the identity for arbitrary positive cuts.
