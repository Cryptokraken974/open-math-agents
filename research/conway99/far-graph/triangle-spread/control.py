from itertools import combinations
import json
from pathlib import Path

# Paley type I. Square cosets modulo 19 determine the 19-by-19 core.
p=19
res={i*i%p for i in range(1,p)}
H=[[1]*20]+[[1]+[1 if (j-i)%p in res else -1 for j in range(p)] for i in range(p)]
assert all(sum(x*y for x,y in zip(a,b))==0 for a,b in combinations(H,2))
assert all(len(r)==20 for r in H)
representatives=json.loads(Path(__file__).with_name('representatives.json').read_text())
for fs in representatives:
    blocks=[]
    for f in fs:
        edges=[(i,j) for i,j in enumerate(f) if i<j]
        for row in H:
            blocks.append({e[int(row[i+1]>0)] for i,e in enumerate(edges)})
    assert len(blocks)==60 and all(len(B)==6 for B in blocks)
    for i in range(12):
        assert sum(i in B for B in blocks)==30
        for j in range(i):
            m=sum(f[i]==j for f in fs)
            assert sum({i,j}<=B for B in blocks)==15-5*m
print('all',len(representatives),'projected six-subset designs verified')
