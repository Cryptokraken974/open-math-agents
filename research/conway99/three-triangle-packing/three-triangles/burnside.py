"""Independent orbit census. Count fixed arrays by deletion/contraction of forbidden lines."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
coords=list(product(range(3),repeat=3));ID=tuple(range(27))
def compose(a,b):return tuple(a[t] for t in b)
def inverse(a):return tuple(a.index(t) for t in ID)
def permute_axes(p):return tuple(coords.index(tuple(x[i] for i in p)) for x in coords)
def permute_first(p):return tuple(coords.index((p[x[0]],x[1],x[2])) for x in coords)
generators=[fn(p) for fn in (permute_axes,permute_first) for p in ((1,0,2),(1,2,0))]
def closure(first,neighbors):
    seen={first};todo=[first]
    while todo:
        for q in neighbors(todo.pop()):
            if q not in seen:seen.add(q);todo.append(q)
    return seen
group=closure(ID,lambda a:(compose(g,a) for g in generators));assert len(group)==1296
conj=[(g,inverse(g)) for g in generators]
lines=set()
for x in coords:
    for d in range(3):lines.add(tuple(i for i,y in enumerate(coords) if all(x[k]==y[k] for k in range(3) if k!=d)))
def fixed(p):
    unseen=set(ID);cycles=[]
    while unseen:
        i=min(unseen);c=set()
        while i not in c:c.add(i);unseen.remove(i);i=p[i]
        cycles.append(c)
    idx={x:i for i,c in enumerate(cycles) for x in c};weights=[len(c) for c in cycles]
    constraints={sum(1<<i for i in {idx[x] for x in line}) for line in lines}
    def minimal(edges):
        edges=sorted(set(edges),key=lambda e:(e.bit_count(),e));out=[]
        for e in edges:
            if not any((f&e)==f for f in out):out.append(e)
        return tuple(out)
    @lru_cache(None)
    def count(available,edges):
        if edges and edges[0]==0:return (0,)*28
        if not available:return (1,)+(0,)*27
        ids=[i for i in range(len(cycles)) if available>>i&1]
        k=max(ids,key=lambda t:sum(1 for e in edges if e>>t&1))
        bit=1<<k; remain=available^bit
        no=count(remain,tuple(e for e in edges if not(e&bit)))
        yes=count(remain,minimal(e&~bit for e in edges))
        w=weights[k];return tuple(no[i]+(yes[i-w] if i>=w else 0) for i in range(28))
    result=count((1<<len(cycles))-1,minimal(constraints)); return result
orbits=[0]*28; raw=None;remaining=set(group);nclass=0
while remaining:
    p=min(remaining);c=closure(p,lambda a:(compose(g,compose(a,h)) for g,h in conj))
    remaining-=c;nclass+=1;contribution=fixed(p)
    if p==ID:raw=contribution
    for i,a in enumerate(contribution):orbits[i]+=a*len(c)
assert all(a%1296==0 for a in orbits);orbits=[a//1296 for a in orbits]
base=Path(__file__).resolve().parent
rows=[list(map(int,s.split())) for s in (base/'counts.txt').read_text().splitlines() if not s.startswith('total')]
assert all(raw[i]==a and orbits[i]==b for i,a,b in rows)
print('Burnside check',nclass,'conjugacy classes;',sum(raw),'raw templates;',sum(orbits),'orbits.')
