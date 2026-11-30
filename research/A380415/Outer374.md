# A machine-checked outer certificate for A380415 H2

The remaining implication has a specific input and output. Start from any v≤2,000,000, apply layers 400 down to 375, and prove the result belongs to the explicit 872-member set s374. If this holds, A380415Image.reduce374 yields the exact H2 of upstream reduction PR 150451. The remaining 374 maps already have kernel-checked inclusion certificates. The 872-member set is generated from the finite interval with an Euler-product sieve. At each subsequent layer the Lean checker recomputes each exact totient and checks membership in the next set. An erroneous proposed inclusion fails verification. After reaching s31={200} all later sets are singletons and s0={20}.

The two previous independent computations already checked the entire finite interval. The outstanding formal H2 obligation is the initial inclusion after 26 maps. No claim about arbitrarily long horizons follows from H2 alone.

Run sh replay_outer.sh after compiling H1 and its dependencies in Lean 4.33.1 with pinned mathlib. For the compact certificate the Python scripts generate all literal Lean tables from scratch. Stages 372 through 374 use balanced lookup trees and 16-element chunks to bound checker memory; the certificate proves the tree entries match the target list exactly.
