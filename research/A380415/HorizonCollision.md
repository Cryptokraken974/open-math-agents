# A380415 by merging shorter horizons

For b≤n let T(b,n) be the state after applying the totient layers n through b+1 to zero. The layer k sends v to phi(2k-1+v). If T(b,n)=T(b,m), the first b layers are identical and a(n)=a(m). Horizon.lean proves this statement for the registered decimal-free totient nest and proves the parent conjecture from the following single open hypothesis, using the existing kernel-checked finite H1.

For each n≥400 there exist m,b with 320≤m<n, ceil(n/2)≤b≤m, and T(b,n)=T(b,m). Strong induction transports the result to some m in 320..399, all of which yield 20. The inner-half restriction ensures that the premise can be checked locally without knowing the output. Neither the 2,000,000 tail bound H3 nor the synchronization assumption H2 is needed for this implication.

Two independent computations cover every n in 400..100000. The producer descends through cuts, keeps the least horizon for each current state, and records a witness when two representatives meet. The checker evaluates both tails from zero for every reported pair with an Euler-product sieve; it never uses the producer's state-merging logic or trial-division totient routine. There are 99,601 verified witnesses. Maximum depth traversed is 948 (n=91686, m=90746, b=90738). Smallest b/n is 325/450 (m=335). A producer run also found that n=336 does not meet a shorter horizon at or above its halfway point; the proved small cases are important. The witnesses certify a finite range. No growth law or infinite collision theorem is inferred from the observed delays.

Use Lean 4.33.1 and the pinned mathlib environment for H1.lean and Global.lean. Compile Horizon.lean after those dependencies, then run lean --run ClosureChecker.lean Horizon HorizonCollision.reduction. To regenerate the finite certificate:

    c++ -O3 -std=c++17 collision.cpp -o collision
    c++ -O3 -std=c++17 replay_collision.cpp -o replay_collision
    ./collision 100000 > collision100k.csv 2> collision100k.log
    ./replay_collision collision100k.csv 100000

CSV fields are n,m,b in horizon order, starting at n=321. The checker validates the local hypothesis for n≥400. Expected CSV SHA256: 5ff90a576774e2374a9cc926acd644ce5d997693819d69b35cae009c6bb25ce6.

The remaining mathematical task is to force a collision of the actual trajectory with some earlier horizon at a common inner cut. Agreement at different cuts does not suffice. A uniform cap on the number of states at a cut alone does not prove that a particular horizon meets an earlier one.
