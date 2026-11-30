# A380415 is equivalent to a sharp one-sided bound at the third cut

Let T(b,n) be the value after applying the inner layers of the true n-layer totient nest down to cut b, with the innermost seed zero. In particular T(3,n) starts with the offset 7 when n≥4. The registered A380415 parent, including the complete output-list assertion, is equivalent to

    for every n≥320, T(3,n)<40.

The upper bound itself remains open. No new horizon scan is needed for this equivalence.

## Unconditional gate theorems

* For every n≥14, T(3,n) is either 32 or at least 40, and a(n)=20 if and only if T(3,n)<40.
* For every n≥15, a(n)=20 if and only if T(9,n)<78.
* For every n≥18, a(n)=20 if and only if T(11,n)=120.

The onset of each equivalence is sharp. At n=13 the third state is 18 and the output is 12. At n=14 the ninth state is 36 and the output is 108. At n=17 the eleventh state is 60 and the output is 20. The cutoff 40 in the strict inequality is also sharp on the full domain n≥14: at n=36 the third state is 40 and the output is 18.

## Why the bound suffices and is necessary

Run the totient layers backward from the desired output 20. Every nonempty totient input in the reverse calculation is odd, and every true inner state at a positive cut is even. At cut 11 there are 19 arithmetically possible predecessors. Set 120 aside and propagate the other 18 inward, using all possible odd totient preimages. The numbers of remaining states at cuts 11 through 21 are 18,24,19,25,29,27,19,17,7,3,0. Thus any true horizon n≥21 ending in 20 had T(11,n)=120. Conversely that state gives 20 under the outer eleven maps and gives 32 at cut 3. Three shorter horizons are handled directly.

Starting from every integer below 40 other than 32 at cut 3, the same complete inverse procedure reaches the empty set at cut 23. Odd numerical candidates in the initial list are harmless; their preimages are checked too. Direct calculation covers the remaining short horizons. At cut 3 the outer maps send 32 to 20 via φ(37)=36, φ(39)=24, φ(25)=20. Combining this with the independently verified small-horizon range theorem proves the stated equivalence for the original two-part parent.

The formal certificate uses the completeness theorem for factoring odd totient preimages. A second implementation checked all 55 reverse transitions by a direct Euler-product sieve through 1,800,964. The existing odd-input inequality x≤φ(x)² proves that this sieve includes every relevant preimage. The code and logs distinguish Lean theorems from external checks.

## Reproduction

Use the pinned Lean 4.33.1 / Mathlib environment used for Horizon.lean, InverseStep.lean and SharedCut.lean. Set LEAN_PATH to include the current directory and these compiled dependencies, then run sh replay_gate.sh. No generated obligations require native_decide or an extra axiom.
