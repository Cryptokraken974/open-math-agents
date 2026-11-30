# A380415: first common cut of an entire interval of horizons

Let T(b,n) be the actual state at cut b in the n-layer nest. Horizons sharing a state there have identical outputs. This checkpoint examines whole intervals of horizons. It establishes a finite stabilization result and a sufficient all-scale criterion. The infinite criterion is unproved.

For N=400·2^j consider all horizons N,...,2N simultaneously. Adjacent bands share their endpoint. If each band shares a state at some cut less than N, its outputs all equal a(N). Starting at a(400)=20 gives the parent via induction, with the existing finite H1 below 400. SharedCut.lean pins a stronger, experimentally testable criterion: the cut must be at least 31 and, for N≥3200, at least N/2. The fractional lower bound is a separate hypothesis. Even shared cuts of depth 31 in all these bands would suffice.

## Exact first band

For every 400≤n≤800, T(31,n)=200. The possible T(32,n) are exactly 312 and 240, both attained. At the next layer φ(312+63)=φ(375)=200 and φ(240+63)=φ(303)=200. A shared state propagates outward, so cut 31 is the deepest common cut of this band. These statements and a(n)=20 for every 320≤n≤800 are certified in Lean. ExactBand.lean proves the reachable-state computation in both directions for arbitrary finite bands. The generated kernel obligations are deliberately short to bound memory; generate_shared.py reconstructs the tables.

The endpoints alone would give an incorrect conclusion about the entire interval: at cut 252 the horizons 400 and 800 both have state 1440, whereas horizon 401 has state 1124.

## Finite scale controls

The rows show N, the deepest common cut of [N,2N], and the common state. The two algorithms use independent totient computations and different ways to combine horizons.

| N | Cut | State |
|---:|---:|---:|
| 400 | 31 | 200 |
| 800 | 185 | 1080 |
| 1600 | 185 | 1080 |
| 3200 | 2080 | 12960 |
| 6400 | 4093 | 27720 |
| 12800 | 8303 | 54432 |
| 25600 | 18242 | 112320 |
| 51200 | 36362 | 250800 |
| 102400 | 73804 | 465696 |
| 204800 | 179240 | 2515968 |

The overlapping intervals certify a(n)=20 throughout 400..409600 by finite computation. The all-horizon gap starts beyond these computations. They provide no induction from scale j to scale j+1.

The Python program inserts zero once per new horizon, advances every distinct state by exact factorization, and stops when only one remains after all insertions. Independent C++ recursively combines disjoint subintervals, aligns the two representatives at the shallower child cut, then follows both until equality using a sieve. This yields the deepest common cut by induction on the interval tree. Run python3 dyadic_merge.py 10 and compile replay_shared.cpp with a C++17 compiler at -O3. The last Python column is the count at the halfway cut if reached before the routine stops; None means it stopped earlier.

## Local arithmetic and its limits

RatioMerge.lean proves that for u,v,g>0, setting h=gcd(g,uv) preserves the truth of φ(gu)=φ(gv) when replacing g by h. This follows from the totient product formula with the gcd correction, and provides a way to normalize actual collisions. The last merger of the first band is the coprime cofactor identity φ(101)=φ(125)=100 scaled by g=3. The merger at cut 350 of horizons 366 and 406 uses the same identity scaled by g=33.

Exhausting all allowable sixteen-layer anchors for 400≤n≤2500 shows why small lists of templates are insufficient. Already n=403 has no first-merger cofactor pair with both cofactors ≤1000. The restrictions are 320≤m<n, b=m−16, and 2b≥n, with a first merger defined as the first equality while descending from m towards b. The calculation is specific to this choice of anchors. Run python3 ratio_cover.py 2500 to reproduce.

## Formal replay

Use Lean 4.33.1, mathlib 0df444a360eaa60ab8c11dca51a86af692955474 and the dependencies of Horizon.lean. Run sh replay_shared.sh. The generated files are reproducible from the generator. The 409600 bound is a finite computational certificate, and the finite_stable Lean theorem covers 320..800.
