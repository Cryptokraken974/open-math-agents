"""Compute the minimum number of existing edges to remove before any edge can be added."""
from itertools import combinations
from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys
def uv(i,j):return min(i,j)*99+max(i,j)
N=[set() for _ in range(99)]
for line in Path(sys.argv[1]).read_text().splitlines():
    i,j=map(int,line.split());N[i].add(j);N[j].add(i)
hist=Counter()
def witnesses(i,j):
    p=uv(i,j)
    pairs={uv(a,j) for a in N[i]}|{uv(a,i) for a in N[j]}|{p}
    N[i].add(j);N[j].add(i)
    obs=set()
    for k in pairs:
        a,b=divmod(k,99);M=N[a]&N[b]
        if b in N[a]:
            for c,d in combinations(M,2):
                obs.add(frozenset({uv(a,b),uv(a,c),uv(b,c),uv(a,d),uv(b,d)}-{p}))
        for s in combinations(M,3):
            obs.add(frozenset({uv(v,w) for v in (a,b) for w in s}-{p}))
    N[i].remove(j);N[j].remove(i)
    return obs
def solve(F):
    F=[f for f in F if not any(g<f for g in F)]
    h={}
    for i,f in enumerate(F):
        for e in f:h[e]=h.get(e,0)|1<<i
    @lru_cache(None)
    def dp(M):
        if not M:return 0
        # Branch on the uncovered obstruction with the fewest candidate old edges.
        j=min((j for j in range(len(F)) if M>>j&1), key=lambda j:len(F[j]))
        masks=set(M&~h[e] for e in F[j])
        return 1+min(dp(v) for v in masks if not any(v!=u and v&u==u for u in masks))
    return dp((1<<len(F))-1)
for i,j in combinations(range(99),2):
    if j not in N[i]:hist[solve(witnesses(i,j))]+=1
print(dict(sorted(hist.items())))
