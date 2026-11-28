"""Generate the 220-point exterior of the known 243-point ternary example."""
from itertools import combinations,product
import sys
D=set()
v=(1,0,0,0,0)
for _ in range(11):
    D.update([v,tuple((-a)%3 for a in v)])
    v=tuple(((v[i-1] if i else 0)-v[-1]*(2,0,1,2,1)[i])%3 for i in range(5))
points=[p for p in product(range(3),repeat=5) if any(p) and p not in D]
assert len(points)==220
for i,j in combinations(range(len(points)),2):
    if tuple((a-b)%3 for a,b in zip(points[i],points[j])) in D: print(i,j)
