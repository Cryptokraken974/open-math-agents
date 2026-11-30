# OEIS A402146: positions of 1 by prime-index sum

For every positive weight N, A402146.oddDivisor_identity identifies the number of positive integers with prime-index sum N and exactly one restricted-growth ordering with the number of odd divisors of N. Its left side uses the explicit finite set of distinct permutations of the prime indices of an integer. Internally the letter 0 denotes the first prime, 2; the weight adds one to each label and therefore uses the OEIS indexing. The proof constructs the bijection for all positive weights. A402146-Odd-Divisors.md contains a short mathematical proof.

Replay with Lean 4.33.1 and mathlib commit 0df444a360eaa60ab8c11dca51a86af692955474. From the pinned mathlib project, run:

    lake env sh /absolute/path/to/replay.sh

The last step rechecks all transitive declarations of the theorem in an empty kernel environment and checks their axiom dependencies. To run a separate finite test, download https://oeis.org/A402146/b402146.txt and run:

    python3 check.py b402146.txt

Public paper proof: https://github.com/Cryptokraken974/open-math-agents/blob/3500763de751ac0b98f31c3dba189ad16d1bbb26/research/A402146-Odd-Divisors.md . OEIS attributes the sequence to Gus Wiseman, November 24, 2026. This answers the counting observation in its cross-references. On November 30 we found no exact A402146 target on Left to Solve, no A402146 submission in its GitHub queue and no earlier public proof of this observation in the sources searched. These checks do not establish worldwide priority.
