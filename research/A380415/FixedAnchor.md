# One sixteen-layer comparison suffices for A380415

Let T(b,n) be the true residual value after peeling layers n through b+1, starting at zero. Define the reference value at cut b by T(b,b+16). It is an explicit sixteen-layer totient expression irrespective of n.

It suffices to prove that for each n≥400 there is a cut b with 320≤b+16<n, n≤2b, and T(b,n)=T(b,b+16). The outer b maps are shared, so a(n)=a(b+16); iterate to one of the already verified horizons 320..399. FixedAnchor.lean formalizes the implication. Its universal hypothesis remains open.

The certified earlier-horizon forest gives a procedure for finding the new witnesses. Follow smaller representatives outward until their horizon m lies at most sixteen layers above a common cut. Equality is preserved by all subsequent outer maps. Thus moving the cut to b=m−16 preserves equality. Check the halfway condition and the strict descent for each concrete witness. For all 99,601 horizons 400..100000 this succeeds. Independently reevaluating the two complete tails from zero also succeeds. With the fixed length, the maximum observed delay is 6299 layers at n=96677, and the smallest cut ratio is 311/454.

Sixteen is sharp for this precise hypothesis with its starting index and cutoff. The finite control n=406 exhausts all 320≤m<406 and b≥203 with 1≤m−b≤16. There is just one match, at b=350, m=366, and common value 2000. This gives no lower bound for other possible induction schemes.

Regenerate collision100k.csv using HorizonCollision.md. Run python3 single_anchor.py, then ./replay_collision fixed16.csv 100000 and python3 sharp16.py. The generator checks m=b+16 for every n≥400, and the independent replayer checks every numerical equality, range and strict descent.
