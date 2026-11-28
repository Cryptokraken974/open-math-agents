"""Verify signed prism incidence for all 15 four-grid branch models."""
from itertools import combinations,product
from pathlib import Path
from collections import Counter
import sys
root=Path(__file__).parent
pfile=Path(sys.argv[1]) if len(sys.argv)>1 else root/'4-two.txt'
types=[tuple(tuple(map(int,k)) for k in row.split()) for row in (root/'4-types.txt').read_text().splitlines()]
rows=pfile.read_text().splitlines()
verified=0
for line in rows:
    ix,status,*cols=line.split()
    if status!='sat':continue
    t=types[int(ix)];a,b,c,q=t
    H={i:set() for i in range(12)}
    def add(i,j):H[i].add(j);H[j].add(i)
    for i in range(4):
        add(i,a[i]);add(4+i,4+b[i]);add(8+i,8+c[i]);add(i,4+q[i]);add(i,8+i);add(4+i,8+i)
    E=[]
    for i,j in combinations(range(12),2):
        E.extend([(i,j)]*(2-(i//4==j//4)-(j in H[i])-len(H[i]&H[j])))
    cols=[list(map(int,c)) for c in cols]
    for C in cols:
        assert len(C)==len(E)==60 and set(C)==set(range(6))
        for u in H:
            seen=Counter(s for f,s in zip(E,C) if u in f)
            assert all(seen[v]==2-(u//4==v//2) for v in range(6))
    for C,D in combinations(cols,2):
        cnt=Counter(zip(C,D))
        assert all(cnt[v,w]==2-(v//2==w//2) for v,w in product(range(6),repeat=2))
    for i,F in enumerate(E):
        cc=Counter(u//4 for u in F);cc.update(C[i]//2 for C in cols)
        assert max(cc.values())<=2
        if len(cols)==4:assert sorted(cc.values())==[2,2,2]
    for i,j in combinations(range(60),2):
        assert len(set(E[i])&set(E[j]))+sum(C[i]==C[j] for C in cols)<=2
    verified+=1
print('independently checked',verified,'signed incidence tables from',pfile.name)
