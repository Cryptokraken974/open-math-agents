# Global exclusion of every unlisted output below 54

For every n≥1, if a(n)≤53, its value belongs to {1,2,6,12,18,20,22,36,42,48}. The smallest integer not excluded by this result that could violate the OEIS range conjecture is 54. No occurrence of 54 is claimed. This does not prove eventual equality to 20.

Start with S0 comprising the 44 integers in 0..53 outside the conjectured list. At step i, take all odd positive preimages x of each t in S(i−1) under Euler's totient with x≥2i−1 and place x−(2i−1) in Si. Every true inner seed is even, because its next totient argument is at least three (or its seed is the empty nest, zero). Thus an unlisted output would force the actual successive inner states into S1,S2,…. Their sizes, starting at S0, are 44,16,12,12,11,8,8,14,9,10,10,4,12,8,4,2,2,0. No positive-index layer contains zero. A shorter nest cannot terminate, and no nest of length at least 17 can reach the empty last set.

For odd x one has x≤phi(x)². Each odd prime power p^e contributes phi(p^e)²≥p^e; multiply. The maximal intermediate target is 652, so a sieve through 425104 suffices. Independently generate preimages by enumerating prime powers p^e with phi(p^e) dividing t and increasing prime factors. Run python3 low_image.py for both checks and the full sets in low53.json.

The Lean certificate proves completeness of a third enumeration without relying on Python. If n=p*m is odd with p its least prime, then phi(n)=d*phi(m), where d=p if p divides m, and d=p−1 otherwise. Both possibilities divide the target, both are at least two, and p≤phi(n)+1. Recursion on the smaller target therefore covers every preimage. Filtering candidates by their actual totient cannot discard a genuine preimage. Low53.lean checks the 17 finite set inclusions and applies them to the actual OEIS definition. For n<17 it reuses the existing finite theorem.

Compile OddBound, LowCore, InverseList, InverseStep and Low53 in dependency order, with the H1, Block, Global and Horizon prerequisites. To independently replay: lean --run ClosureChecker.lean Low53 A380415Low.classification.

LowExact.lean certifies the converse as well. Witness horizons for the values in the displayed order are 1,2,3,4,5,10,6,20,7,11. The exact set of realized outputs below 54 is therefore known.
