# A380415: a verified sufficient bound at cut 3200 and the arithmetic of an escape

Write T(b,n) for the true seed at cut b. For every n≥3200, T(3200,n)≤40,960,000 implies a(n)=20. This extends the usable finite seed basin from cut 400 to cut 3200 and applies regardless of how much farther inward the horizon lies. Earlier work checks every horizon through 409600. No counterexample or full proof was found.

## Low inputs suffice across an entire dyadic band

At a cut k the totient input is x_k=2k+1+T(k+1,n), so T(k,n)=φ(x_k). The quantity T(k,n)+k² cannot increase as k moves outward. If b≤k<2b and x_k≤b², then T(b,n)+b²≤T(k,n)+k²≤b²+k². Consequently T(b,n)≤4b².

For each of the following bands, we started from **every even seed** between zero and 4(2b)² at cut 2b and evaluated successive exact totients toward b. The fourth column counts high inputs strictly before the first input at most b². Each starting seed had a low input before the end of the band.

| Outer cut b | Inner cut 2b | Seeds checked | Longest high prefix | First seed attaining maximum |
|---:|---:|---:|---:|---:|
| 400 | 800 | 1,280,001 | 34 | 2,154,364 |
| 800 | 1600 | 5,120,001 | 34 | 7,503,348 |
| 1600 | 3200 | 20,480,001 | 32 | 20,906,392 |

The set-based checker computes totients by an Euler-product sieve and merges equal survivors. A separate checker follows each seed independently, factoring each argument using a linear least-prime-factor sieve. A third program checks both reports, including the extrema, by trial division. The upper limit on each sieve is 5(2b)²−b² by summing the added odd offsets. All true seeds at positive cuts are even. Iterating the three band implications delivers T(400,n)≤640000, and the earlier exhaustive H2 certificate covers all seeds up to 2000000 there. Both earlier H2 programs were also replayed.

The finite seed populations are verified by external exact computation. The implication from those finite properties to the bound at cut 3200 was independently replayed in Lean. The Lean code does not assert that the external certificates themselves have been checked by its kernel.

## A necessary signature for a counterexample

Start from a wrong output beyond the established finite range. The cut-400 synchronization forces T(400,n)>4·400². Along scales 400,800,1600,... there must be a last consecutive violating scale b before the first scale that is back inside: T(b,n)>4b² and T(2b,n)≤16b². The horizon is strictly greater than 2b because a nest starting closer would gain at most 3b² by cut b. The three checked bands force b≥3200. Every input x_k for b≤k<2b is strictly greater than b².

The amount lost at one layer is x_k−φ(x_k). Summing over the block telescopes, and the sum is strictly less than 15b². Call an input marked when its least prime factor p satisfies p³≤x_k. For a marked x=p·m, at least m of the integers counted before taking the totient are multiples of p, so x−φ(x)≥m. Also p²≤m, implying m³≥x²>b⁴. Thus for every positive integer R with R³≤b, each mark costs at least bR. If H inputs are marked, **RH<15b**. In particular H=O(b^(2/3)) as b increases. Every unmarked input is prime or a product of two primes, counted with multiplicity. Some semiprimes are marked too. This is a statement about one actual trajectory. The estimate can be numerically weak at small b.

There is also a finer result at the largest violating integer cut, allowing all cuts rather than only dyadic ones. In every adjoining inner window of length L≤b/5, fewer than L/3 inputs have a prime divisor p with 11p≤b. If 216L³≤b, every input in that initial window is prime or semiprime. These follow from the tighter budget 11bL and the lower input bound 3b².

## A control against a false shortcut

An uninterrupted prime run can cross the parabola locally. At b=110660 and c=b+8, the starting seed 48981453672 at c gives eight successive prime inputs and finishes at 48983224288, above 4b². All preceding cut states in the window satisfied their respective bounds. The initial seed is itself the totient of a prime. No true zero-seeded horizon producing that initial value is claimed. The witnesses for lengths 2,4,6,8 and all primality checks can be replayed by trial division. These controls show why the short-window prime classification alone cannot settle the parent.

## Remaining proof obligation and replay

It would suffice to show that at every remaining dyadic scale, whenever a true seed enters at or below 16b², some input before leaving the band is at most b². This sufficient condition is stronger than the OEIS claim. The sparsity estimate constrains a possible escape but does not contradict it. No all-scale estimate on the genuine paths has been proved here.

Use the branch's pinned Lean 4.33.1 and Mathlib environment. Compile the existing dependencies SharedCut.lean, LowCore.lean and ExtremalGate.lean first, then run sh replay_escape.sh. The witness finder uses SymPy; its independent verifier uses the Python standard library.
