# A380415: cumulative totient loss

The conjecture remains open. The finite H2 assertion has a reproducible exhaustive proof in two independent programs. Retention.lean gives a conditional all-depth theorem for H3. The existing files Block.lean, Global.lean and Residue.lean on this branch are prerequisites.

## All-depth implication

Write c=b+floor(b/6), b≥400. Starting from an inner value s≤4c², let x_i be the argument to the totient at each layer c,c−1,…,b+1. Set q_i=φ(x_i)/x_i and R=∏q_i. Every argument is positive. Unrolling the recurrence gives a contribution R·s from the starting value. Each added odd number contributes at most its face value because every later factor is at most one. The outer value therefore satisfies

    s_b ≤ R·s + c²−b².

If s+c²≤5b² there is no further condition. Otherwise R≤131/196 suffices: c²≤49b²/36, and (4·131/196+1)49/36=5. The existing strong-induction argument then bounds the inner value at depth 400 by 640000 for every starting horizon. ProductCriterion is sufficient. Its truth at every scale is open.

A single input divisible by 3 costs a factor at most 2/3. Two inputs divisible by 5 cost at most (4/5)²; three divisible by 7 cost at most (6/7)³. A factor 5 once and 7 twice costs at most (4/5)(6/7)². These are all below 131/196. Euler's product allows both 5 and 7 to count when they divide the same input. The same prime counts once per layer in which it appears.

small_factors.cpp ignores 3 entirely and tests exactly the 5/7 alternatives for every starting value needing a condition in the first ten blocks of the chain starting at 400. Its output columns give b, c, number tested, failures, longest wait counting the successful step, and a seed attaining that wait. Across the ten blocks all 16460820 pairs passed. The worst delay was 61. This is finite evidence for an all-scale hypothesis.

## Independent exhaustive H2 calculation

Start with the set S={0,…,2000000}. At stage i replace S by {φ(s+2i−1) : s∈S}. By induction this is exactly the image of all the original seeds. Removing duplicate values preserves the image under every later map. The argument at every stage is ≤2000000+400². exact_image.py uses a smallest-prime-factor sieve over that interval, followed by exact integer factorization. After the map with i=32 the entire image is {200}. The last 31 maps take it to {20}. all.cpp computes in the opposite direction, tabulating the outer map first. Both computations give zero exceptions. H2 still lacks an all-seed Lean kernel certificate.

## What fixed small primes can prove

If every totient update is provisionally replaced by its prime value x−1, the input at layer i in the nest starting at n is f(n,i)=n(n−1)−i²+3i−1. Thus

    4f(n,i)+(2i−3)²=(2n−1)²+4.

For every finite set of odd primes P, infinitely many n make f(n,i) coprime to every p in P for every i. To prove this, in the field of p elements let Q be its set of squares. Q is a proper subset since nonzero squares have two roots. Translation by 4 cannot map Q into itself: repeated translation generates the entire additive group and 0 is in Q. Choose a square t² with t²+4 outside Q. Impose 2n−1=t mod p and combine these conditions by the Chinese remainder theorem. The displayed identity now rules out p dividing any f(n,i).

For example n≡9 mod 15015 works for 3,5,7,11,13. Drift.lean verifies this infinite class. This does not supply a counterexample to A380415: a composite input changes the trajectory. Writing D_i=4x_i+(2i−3)², the exact change is D_(i−1)=D_i−4(x_i−1−φ(x_i)). A proof using these primes must account for the actual composite updates or otherwise rule out a sufficiently long prime run.

## Replay

Use the Lean 4.33.1 and mathlib environment documented in Blocks.md. Compile Retention.lean and Drift.lean. The replay logs record independent checks in fresh kernel environments. Run python3 exact_image.py and compare its output with exact_image.log. Compile all.cpp and small_factors.cpp using a C++17 compiler with -O3; run the resulting executables. The supplied C++ integer sizes cover the stated finite tests.
