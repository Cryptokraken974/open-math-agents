# Infinite exclusions for the nested totient in A380415

Write T(b,n) for the result of applying the inner n-b maps to zero. The outermost map is x ↦ φ(1+x), the next x ↦ φ(3+x). At every positive cut the state is even, including the empty tail.

**Every-cut obstruction.** If 4 divides y, 3 does not divide y, and y ≥ 4, then T(b,n)+2 ≠ y² for all b,n. To see this put t=y²−2, so t≡14 mod 24. If φ(x)=t with x odd, x must be a prime power: two different odd prime factors would give 4|φ(x). The prime case fails because t+1=(y−1)(y+1). In the higher prime-power case x=p^a, the prime p divides t, so 2 is a square modulo p and p≡1 or 7 mod 8. Since p−1 divides t, p cannot be 1 mod 8 or 1 mod 3. Also p≠3, so p≡23 mod 24. But φ(p^a)≡±22 mod 24. This eliminates all odd inputs. Each nonempty tail has an odd input in its outer layer.

**Inverting two special powers of two.** Write F_i=2^(2^i)+1. An odd x with φ(x)=2^k must be squarefree, since p²|x implies p|φ(x). Each of its primes p has p−1 a power of two. Primality of p forces p=F_i for some i with 2^i≤k. If k=2^j, either F_j divides x, or x divides the product of the F_i for i<j. That product is F_j−2<φ(x), so the latter is impossible. In the former case F_j is a prime factor and any additional odd prime factor would enlarge the totient. Thus x=F_j. For k=2^j−1 all factors are among the smaller F_i, so x divides F_j−2=2φ(x)−1. As φ(x)≤x, the only possible multiple of x in this range is x itself. Thus x=F_j−2. Both statements are necessary conditions and require no assumption about future Fermat primes.

**Consequences at the output.** Fix j≥2 and y=2^(2^(j−1)). If a(n)=y², inversion of the first two layers forces T(1,n)=y² and T(2,n)=y²−2. If a(n)=y²/2, inversion of the first layer already forces T(1,n)=y²−2. Both violate the every-cut obstruction. The argument applies for n≥2 and the remaining positive horizon is a(1)=1. For instance 128 and 256 are both genuine odd totient values (at 255 and 257 respectively) but can never be outputs.

**Scope.** These exclusions apply to arbitrarily large values. They do not prove that the output list is exhaustive or that a(n)=20 for every n≥320. The fixed sixteen-layer collision condition in R2 remains sufficient and open.

**Lean replay.** Use the same pinned Mathlib environment as LowCore.lean and Horizon.lean. Compile SquareBarrier.lean, FermatBarrier.lean, FermatOutput.lean and FermatAll.lean in order with the current directory in LEAN_PATH. Run lean --run ClosureChecker.lean FermatAll A380415Square.all_horizons to check the theorem's full dependency closure in a fresh kernel.

**Diagnostic for 54.** At depth eight the inverse recursion for a putative output 54 produces 27 states from the surviving parents, and the every-cut theorem removes one. Continuing to depth 21 still leaves 435 candidates. These numbers diagnose the limitation of this method. They do not establish existence of a nest reaching 54. Reproduce with python3 barrier54.py.
