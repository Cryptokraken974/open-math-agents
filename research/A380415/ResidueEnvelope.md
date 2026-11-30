# A barrier for proofs by one-step upper bounds in fixed residue classes

Fix an outer cut b and a positive modulus M. At cut k let A(k) be a proposed set of even states. Suppose it contains the fresh seed zero at every sufficiently large horizon, is closed under the true step from k+1 to k for every k≥b, and is downward closed within each residue class: if x is admitted so is every even y≤x with y≡x mod M. Then A(b) is unbounded. In particular no scheme with one upper bound per residue class, exact single-layer propagation, and downward filling can establish the A380415 extremal bound.

This theorem concerns an approximation to reachability. Values manufactured by downward filling can be absent from all actual nests. The statement allows the bounds to depend arbitrarily on the cut. It does not cover schemes retaining holes inside a residue class, bounds that depend on the remaining horizon, or multi-layer transitions without intermediate filling.

## The elementary interval case

For any odd prime p=2m+1, the horizon m+1 genuinely supplies p−1 at cut m. At every smaller cut k the synthetic input state p−(2k+1) is even, nonnegative and ≤p−1. A single downward interval therefore supplies p−1 again. Arbitrarily large primes contradict any finite bound at b. IntervalBarrier.lean proves this part completely.

## Every fixed modulus

Put q=lcm(2,M). Downward moves within a class modulo q are permitted. For a horizon N define

    r_k = N(N−1) − (k+1)² + 3(k+1) − 1  (mod q).

These are the prime-input residues along a formal all-prime trajectory. They satisfy r_(N−1)=2N−1 and r_k=r_(k+1)+2k mod q. Choose a fixed class N=a mod q so that every r_k is a unit mod q. For each odd prime ℓ|q, let Q be the squares in the field modulo ℓ. Some t² in Q has t²+4 outside Q, since otherwise Q is invariant under translation by 4 and equals the whole field. Impose 2a−1=t mod ℓ. The identity 4r_k+(2(k+1)−3)²=(2N−1)²+4 prevents ℓ from dividing r_k. The Chinese remainder theorem combines the choices; higher prime powers impose no further unit condition. Every r_k is odd, and 2a−1 is a unit mod 2q.

Here is the analytic input. For fixed q and H=X^(1/3), all but o(X) real starting points y∈[X,2X] have a prime in every reduced class mod q in (y,y+H]. This follows from Theorem 1.2 of D. Koukoulopoulos, *Primes in short arithmetic progressions*, taking θ=1/3, ε=1/24 and Q=q. A missing class gives E(y,H;q)≥H/φ(q); integrate and use the theorem's bound. The same holds for 2q. This is an unconditional published estimate. Source: https://dms.umontreal.ca/~koukoulo/documents/publications/shortaps.pdf .

Take X large. Choose a prime p0 in [1.4X,1.5X] congruent to 2a−1 modulo 2q, and put N=(p0+1)/2. Choose a single good interval of length H inside [1.6X,1.7X]. Also choose ceil(H) disjoint good intervals of length H inside [X,1.2X]. For the latter, the available starting points have measure proportional to X, and selecting an interval removes at most 2H of possible starting points. Since H²=o(X), there are enough intervals. Fixed margins inside these subranges keep the chosen intervals away from their endpoints.

At k=N−1 use p_(N−1)=p0, obtained from the fresh seed. For k=N−2 down to ceil(H), select any prime p_k in the single upper good interval with residue r_k. At subsequent cuts down to b use successively lower, disjoint good intervals from the lower group, selecting the required residue. For X sufficiently large, at each of these transitions one has

    0 ≤ p_k−(2k+1) ≤ p_(k+1)−1.

Indeed, at the first jump the increase in primes is at most 0.3X, while 2k exceeds X. Within the upper interval an increase is at most H≤2k. In the lower intervals the primes decrease, remain above X, and k<ceil(H). Nonnegativity in the upper interval follows from p_k>p0≥2k+1.

The synthetic input p_k−(2k+1) is even and is congruent to p_(k+1)−1 mod q. Downward closure therefore admits it, and the exact totient step gives p_k−1. The value at b is at least X−1 for arbitrarily large X. This proves the assertion.

**Verification scope.** ResidueBarrier.lean formalizes the finite prime-path implication. The preceding passage from the published analytic estimate to arbitrarily large prime paths is a written proof. It has not been formalized in Lean. The finite witness generator checks every input, primality, nonnegativity, comparison and residue for moduli 2, 6, 30 and 210. For M=210, N=315217 and b=3 it reaches 721596. The actual state is 32. Run python3 residue_paths.py to regenerate the four controls.

A further control tests a necessary property lost by the residue envelope. At a nonempty positive cut the genuine state must itself be the totient of an odd input. For t=2 mod 4, two distinct odd prime factors in that input would give 4|t. Thus t must be p^(e−1)(p−1) for some prime p=3 mod 4. The verifier enumerates all such values up to the largest seed. For the modulus-210 path, 104156 interpolated seeds fail even this one necessary predicate. Keeping this predicate eliminates the displayed false trajectory. Whether it rules out all false trajectories or proves the desired upper bound is open.

## Stronger finite check with prime-image seeds

To test whether the odd-totient condition repairs the one-step bound, we rebuilt the paths with a stronger rule. At every interpolated step the seed s must satisfy that s+1 is prime, certifying s=φ(s+1). The translated input 2k+1+s must likewise be prime. The initial seed is the actual empty seed zero. False paths still exist for each tested modulus; the table gives the final state at cut 3.

| Modulus | Horizon | Interpolated | Actual |
|---:|---:|---:|---:|
| 2 | 7006 | 20878 | 32 |
| 6 | 21012 | 61656 | 32 |
| 30 | 70084 | 203226 | 32 |
| 210 | 315217 | 500886 | 32 |

prime_image_path.py emits a SHA-256 digest of each full chosen prime sequence. verify_prime_image.py searches in seed coordinates, checks the digest using an independent linear sieve, and reevaluates the true nest by factorization. These finite counterexamples exclude the method for these moduli even when every interpolated seed must be a prime's totient. The all-moduli written theorem above concerns the unfiltered downward closure.
