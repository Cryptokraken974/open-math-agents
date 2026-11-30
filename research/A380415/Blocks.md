# One multiple of three per block would suffice for A380415

Let the boundary after the first b outer maps be s. The next outer step at index i sends s to φ(s+2i−1). Put c=b+floor(b/6), starting at b=400. The computational observation is that, for all 0≤s≤4c² at the upper boundary c, at least one input to φ is divisible by three on the way down to boundary b, throughout the first ten consecutive blocks. The all-scale assertion is open.

**Theorem.** If this one-hit assertion holds for every b≥400, every finite nest reaches boundary 400 with value at most 640,000.

Indeed φ(x)≤x. When 3 divides x, φ(x)≤2x/3. The total added during a block is c²−b². One hit makes the final value at most (2/3)s + c²−b², whether the hit falls early or late. This is at most 4b² when s≤4c² because 11c²≤15b² (in fact 11·49=539<540=15·36). A nest that starts inside a block starts at zero and gains at most c²−b². Composing full blocks outward proves the bound for every horizon. The Lean induction uses every b≥400. The written induction also works with just the chain b₀=400, bⱼ₊₁=bⱼ+floor(bⱼ/6).

**Files.** Block.lean proves the contraction. Global.lean proves the all-depth implication for the actual H3 proposition in reduction PR 150451. The implication has the single-hit condition as a hypothesis. Neither the contraction proof nor ten finite windows establish that hypothesis at all scales.

**Testing.** single.cpp takes the lower index as its argument. It sieves totients and merges equal states still waiting for a hit. verify_windows.cpp factors inputs using their least prime and follows every seed independently. Its output columns are b, c, number of seeds, worst waiting time counting the successful step, and a seed attaining it. Both programs give the same exact worst waiting times for the first ten blocks. Compile with a C++17 compiler at -O3. The bounds in the supplied programs are for the reported ten blocks; arbitrary larger blocks require larger integer types and memory.

Lean 4.33.1, Mathlib 0df444a360eaa60ab8c11dca51a86af692955474. Import the module OMAReductions.R_oeis_a380415_R1 from the exact reduction in upstream PR 150451, then compile Block.lean and Global.lean. The local run used the same parent definitions and a reduced Mathlib import list.
