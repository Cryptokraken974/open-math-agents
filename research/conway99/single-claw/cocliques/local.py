from cyclic import orbit, mask
from itertools import combinations
from pathlib import Path
import json

def solve(L,p,limit=1):
    b=L[p];V=[i for i,x in enumerate(L) if i!=p and (x&b).bit_count()<=1]
    starters=sum(1<<i for i in V); rows=[sum(1<<j for j in V if j!=i and (x&L[j]).bit_count()<=1) for i,x in enumerate(L)]
    pts=[sum(1<<i for i in V if L[i]>>v&1) for v in range(22)]
    goal=[1 if b>>j&1 else 2 for j in range(22)]
    sols=[];nodes=0
    def bitindices(a):
        while a:
            s=a&-a;yield s.bit_length()-1;a^=s
    def rec(av,chosen,g):
        nonlocal nodes
        nodes+=1
        if len(chosen)==10:
            if any(g):return
            # Three triangle mates among the six disjoint blocks.
            def match(rest):
                if not rest:return True
                a,*l=rest
                return any(not (L[a]&L[b]) and match([q for q in l if q!=b]) for b in l)
            if match([j for j in chosen if not L[j]&b]):sols.append(chosen)
            return
        if av.bit_count()<10-len(chosen):return
        best=None;mn=10**9
        for j,d in enumerate(g):
            if d:
                avail=av&pts[j];cnt=avail.bit_count()
                if cnt<d:return
                ways=cnt if d==1 else cnt*(cnt-1)//2
                if ways<mn:best=j;mn=ways
        if best is None:return
        d=g[best]
        poss=av&pts[best]
        for sel in combinations(bitindices(poss),d):
            if d==2 and not (rows[sel[0]]>>sel[1]&1):continue
            h=g[:];allowed=av&~pts[best]
            for idx in sel:
                allowed&=rows[idx]
                for j in bitindices(L[idx]):
                    h[j]-=1
                    if h[j]==0:allowed&=~pts[j]
            if min(h)>=0:rec(allowed,chosen+list(sel),h)
            if len(sols)>=limit:return
    rec(starters,[],goal)
    return sols,nodes

if __name__=='__main__':
    ds=json.loads(Path('designs.json').read_text())
    for i,d in enumerate(ds):
        L=[mask(b) for row in d for b in orbit(row)]
        ans=[solve(L,p) for p in (0,11,33,55)]
        print(i,[(bool(s),k) for s,k in ans],flush=True)
