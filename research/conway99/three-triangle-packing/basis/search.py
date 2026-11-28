"""Record the ternary control adjacency for a separate narrowed valency-14 patch search."""
from itertools import product
v=(1,0,0,0,0);moves=[]
for _ in range(11):
    moves.extend([v,tuple(-z%3 for z in v)]);v=tuple(((v[i-1] if i else 0)-v[-1]*(2,0,1,2,1)[i])%3 for i in range(5))
pts=list(product(range(3),repeat=5));ix={p:i for i,p in enumerate(pts)}
for i,p in enumerate(pts):
    print(*sorted(ix[tuple((a+b)%3 for a,b in zip(p,m))] for m in moves))
