"""Eliminate via the exact projected Gram on the grid and 40-point graph."""
from pathlib import Path
from itertools import combinations,product
from collections import Counter
from colors import graph
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent));from unsplit import eliminate
def patch(H,C):
    # Relabel the 4 visible grid centers to 4,5,7,8 using their opposite relation.
    cls=[{j for j in range(40) if c>>j&1} for c in C]
    opp=next(j for j in range(1,4) if len(H[next(iter(cls[0]))]&cls[j])==2)
    side=[j for j in range(1,4) if j!=opp];cls=[cls[0],cls[side[0]],cls[side[1]],cls[opp]]
    G=[{j for j in range(9) if i!=j and (i//3==j//3 or i%3==j%3)} for i in range(9)]
    G+=[{9+y for y in r} for r in H]
    for z,c in zip((4,5,7,8),cls):
        for y in c:G[z].add(9+y);G[9+y].add(z)
    K=[[27*(i==j)-9*(j in r)+1 for j in range(49)] for i,r in enumerate(G)]
    return cls,K
def allsets(H,cls):
    ok=[[int(j in H[i])+len(H[i]&H[j]) for j in range(40)] for i in range(40)]
    def go(i,chosen):
        if i==4:
            S=set(chosen)
            if all(len(S&r)+int(j in S)<=2 for j,r in enumerate(H)):yield S
            return
        for x,y in combinations(cls[i],2):
            if ok[x][y] or any(ok[x][j]>1 or ok[y][j]>1 for j in chosen):continue
            yield from go(i+1,chosen+[x,y])
    yield from go(0,[])
def gcheck():
    from unsplit import kernel
    out=[];ct=Counter()
    for nn,row in enumerate(Path('colored.txt').read_text().splitlines()):
        g,*z=map(int,row.split());S=z[:5];C=z[5:];H=graph(g,S);cls,K=patch(H,C)
        ker=kernel(K,49,101);rk=49-len(ker)
        if rk>44:ct['rank cap']+=1;continue
        # A tight rank mod 101 is ensured by an independently checked upper bound before rejecting candidate columns.
        Kr=[a[:] for a in K]
        from fractions import Fraction
        def rank_int(A):
            from functools import reduce
            from math import gcd
            rows={}
            for rr in A:
                a=list(rr)
                for j,u in rows.items():
                    if not a[j]:continue
                    av,uv=a[j],u[j];a=[uv*x-av*y for x,y in zip(a,u)];d=reduce(gcd,a,0)
                    if d>1:a=[v//d for v in a]
                j=next((j for j,v in enumerate(a) if v),None)
                if j is not None:rows[j]=a
            return len(rows)
        assert rank_int(K)==rk
        cols=[]
        for st in allsets(H,cls):
            if any((sum(f)-9*f[0]-9*sum(f[9+i] for i in st))%101 for f in ker):continue
            cols.append(sum(1<<i for i in st))
        print('patch',nn,'rank',rk,'eligible stars',len(cols),flush=True)
        if len(cols)<10:ct['fewer than 10 stars']+=1;continue
        out.append([nn,*cols]);ct['remaining']+=1
    Path('columns.txt').write_text(''.join(' '.join(map(str,line))+'\n' for line in out))
    print('counts',ct)
if __name__=='__main__':gcheck()
