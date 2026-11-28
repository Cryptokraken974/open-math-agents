"""Independent exact control for the nonnormal Cayley cases, no modular filters."""
from itertools import combinations,product
from collections import Counter
from functools import cache
import sys
def ordered_group(n,m):
    id=(tuple(range(n)),0)
    def perm(cycle):
        perm=list(range(n))
        for a,b in zip(cycle,cycle[1:]+cycle[:1]):perm[a]=b
        return tuple(perm),0
    # The adjacent 3-cycles generate Alt(n).
    gens=[perm([i,i+1,i+2]) for i in range(n-2)]+[(id[0],1%m)]
    def multiply(x,y):
        return tuple(x[0][j] for j in y[0]),(x[1]+y[1])%m
    el=[id];index={id:0}
    for x in el:
        for y in gens:
           p=multiply(x,y)
           if p not in index:index[p]=len(el);el.append(p)
    assert len(el)==60
    return [[index[multiply(x,y)] for y in el] for x in el]
def run(n,m):
    table=ordered_group(n,m)
    hi=range(60);inv=[row.index(0) for row in table]
    g=next(v for v in range(1,60) if inv[v]==table[v][v])
    H={g,inv[g]}
    O=[[v] if v==inv[v] else [v,inv[v]] for v in range(1,60) if v not in H and v<=inv[v]]
    O.sort(key=len)
    def extend(i,k,s):
        if k==0:yield s;return
        for j in range(i,len(O)):
            o=O[j]
            if len(o)>k:break
            yield from extend(j+1,k-len(o),s+o)
    hist=Counter()
    for S in extend(0,6,list(H)):
        S=frozenset(S);mask=sum(1<<s for s in S);firstrows=[]
        cap=True
        for v in range(1,60):
            count=sum(bool(mask & (1<<table[v][s])) for s in S)
            if not ((count==int(v in H)) if v in S else count<=2):
                cap=False;break
        if not cap:continue
        L=[[row[s] for s in S] for row in table]
        tr=[0];coef=[1];v=[1]+[0]*59
        for degree in range(1,61):
            v=[sum(v[j] for j in row) for row in L]
            tr.append(60*v[0]);z=-sum(x*y for x,y in zip(coef,reversed(tr)))
            c,r=divmod(z,degree);assert r==0;coef.append(c)
        def mult(u):
            w=coef;m=0
            while True:
                d=[1]
                for a in w[1:]:d.append(u*d[-1]+a)
                if d[-1]:return m
                w=d[:-1];m+=1
        hist[mult(3),mult(-4)]+=1
    assert not any(mu==18 and nu>=8 for mu,nu in hist)
    print(n,m,sum(hist.values()),'mu3=18 cases',[(v,t) for (u,v),t in sorted(hist.items()) if u==18], 'max3',max(x for x,y in hist),'#(19,0)',hist[19,0],flush=True)
run(5,1);run(4,5)
