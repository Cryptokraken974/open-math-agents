from collections import Counter
from itertools import combinations
from pathlib import Path
root=Path(__file__).parent
data=[tuple(tuple(map(int,s)) for s in l.split()) for l in (root/'6-types.txt').read_text().splitlines()]
rows=(root/'6-triples.txt').read_text().splitlines()
assert len(data)==len(rows)==563
for ix,(t,line) in enumerate(zip(data,rows)):
    a,b,c,q=t
    H={x:set() for x in range(18)}
    def add(x,y): H[x].add(y);H[y].add(x)
    for i in range(6):
        add(i,a[i]);add(6+i,6+b[i]);add(12+i,12+c[i])
        add(i,6+q[i]);add(i,12+i);add(6+i,12+i)
    assert all(len(v)==3 for v in H.values())
    l=line.split();assert int(l[0])==ix
    ts=[tuple(map(int,s.split(','))) for s in l[1:]]
    assert len(ts)==len(set(ts))==60
    pairs=Counter(p for T in ts for p in combinations(T,2))
    for T in ts:
        assert T[0]//6!=T[-1]//6 and list(T)==sorted(set(T)) and all(0<=v<18 for v in T)
        assert all((v in T)+len(set(T)&H[v])<=2 for v in H)
    for i,j in combinations(range(18),2):
        assert pairs[i,j]==2-int(i//6==j//6)-int(j in H[i])-len(H[i]&H[j])
    assert all(sum(v in T for T in ts)==10 for v in H)
print('563 models, each with 60 distinct verified triangles on 18 vertices.')
