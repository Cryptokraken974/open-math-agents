# A380415: an unconditional limit on runs of prime inputs

Write x_k = 2k+1+T(k+1,n) for the input to the totient at cut k. This uses the zero-based indexing of CrossingWindow.lean. In a counterexample band [b,2b) from DyadicEscape.md we have x_k>b² throughout and T(2b,n)≤16b². For every ε>0 every consecutive stretch of prime inputs there has length O_ε(b^(1/2+ε)). In particular every such band has Ω_ε(b^(1/2−ε)) composite inputs for 0<ε<1/2. The constants here are asymptotic. There is also a uniform, explicit bound at the first outstanding scale b=3200.

## Proof

If x_k is prime, x_(k−1)=x_k+2k−2. Consequently the positive integer C=x_k+k(k−1) is constant throughout a stretch of primes. All these x_k are odd at positive cuts since true inner seeds are even. Hence D=4C+1 is 5 modulo 8. In particular D is nonsquare. Write D=d f² with d positive squarefree. Then f is odd, d is 5 modulo 8, and the real quadratic field Q(√d) has discriminant d. The prime 2 is inert.

By Paul Pollack, *The smallest prime that splits completely in an abelian number field*, Proceedings of the AMS 142 (2014), the smallest splitting prime p in this quadratic field is O_δ(d^(1/4+δ)) for every δ>0, uniformly in the field. It is odd. The integer d is a square modulo p, so D is a square modulo p even when p divides f. Thus the congruence j(j−1)=C modulo p has a root, since (2j−1)²=D modulo p. Any p consecutive indices include such a root j. The corresponding x_j is divisible by p. If every input is greater than p this contradicts the prime stretch. The constancy and finite divisibility contradiction are kernel-checked in SplitRun.lean. The quadratic-field argument and its asymptotic consequences are written proofs.

Throughout the band, the previous potential inequality gives C=T(k+1,n)+(k+1)²−k ≤T(2b,n)+(2b)²≤20b². Therefore p=O_ε(b^(1/2+ε)) by taking δ=ε/2, and p<b² for all sufficiently large b (first take 0<ε<1/2). The smaller b are absorbed in the constant. A band with h composites splits its other inputs into at most h+1 prime stretches. This proves the stated lower bound on h. Moreover each composite x_k has a prime factor at most √x_k. The lost totient mass x_k−φ(x_k) is therefore at least √x_k>b. Together these give a total loss Ω_ε(b^(3/2−ε)). The available budget is <15b², leaving a genuine exponent gap.

At the beginning of a zero-seeded horizon n, x_(n−1)=2n−1 and D=(2n−1)²+4. Thus p=O_ε(n^(1/2+ε)), and any initial prime stretch ends after O_ε(n^(1/2+ε)) prime steps. Indeed the initial prime updates only increase the inputs as one moves outward through positive cuts, so they exceed p for large n; then the same divisibility contradiction applies. This complements the earlier conditional result on unbounded fixed delays. It does not impose a constant maximum delay.

## Explicit finite certificate

For all 102,400,000 odd C between 1 and 204,800,000, the least odd prime p for which j(j−1)=C has a root modulo p is at most **107**. Equality occurs only for C=65,288,413 and 144,682,273. This maximum concerns the certificate, not the length of an attained prime run. At b=3200 all x_k>b²>107 in an escape, so every 107 consecutive inputs contain a composite. Partitioning into disjoint windows forces at least **29 composites**. No exclusion of the whole scale follows.

Two independent exact programs reproduce the full finite result. The Python program constructs the admissible residues of C by CRT and direct enumeration of j(j−1). The C++ program visits every odd C and tests the discriminant by Euler's criterion, including the zero residue. Their outputs are in split-crt.log and split-direct.log.

    python3 split_band.py
    c++ -O3 split_replay.cpp -o split_replay && ./split_replay
    lean -o SplitRun.olean SplitRun.lean
    lean -j 1 --run ClosureChecker.lean SplitRun A380415Crossing.noRoot

Use the pinned Lean/Mathlib environment and compile CrossingWindow.lean and its dependencies first.

## What is still open

The earlier sparsity result limits inputs with three or more prime factors. Two-factor inputs can interrupt prime runs and still obey the loss budget. Nothing above excludes such a sequence along a true path. The finite horizon cutoff remains 409600; the cut-3200 sufficient bound remains 40,960,000. This round proves restrictions on all possible crossings and solves neither parent conjunct.

Source: https://doi.org/10.1090/S0002-9939-2014-12199-X ; author's theorem presentation: https://www.pollack-math.net/JMM13v2.pdf .
