"""All first mergers for fixed 16-layer anchors, not a sample of witnesses."""
import sys
from array import array
from collections import Counter
from functools import lru_cache
from math import gcd
@lru_cache(None)
def phi(x):
    n=x
    p=2
    while p*p<=n:
        if n%p==0:
            x-=x//p
            while n%p==0:n//=p
        p=3 if p==2 else p+2
    return x-x//n if n>1 else x

def profile(limit):
    anchors={}
    for m in range(320,limit):
        s=0
        arr=[]
        for k in range(m,m-16,-1):
            x=2*k-1+s
            s=phi(x)
            arr.append((x,s))
        anchors[m]=arr
    excluded={}
    bests=[]
    template_misses=[]
    shared_misses=[]
    for n in range(400,limit+1):
        b0=(n+1)//2
        states={n:0}
        for k in range(n,b0,-1):
            states[k-1]=phi(2*k-1+states[k])
        choices=set()
        clean=False
        shared=False
        for m in range(max(320,b0+16),n):
            if states[m-16]!=anchors[m][-1][1]:continue
            for d,(y,t) in enumerate(anchors[m]):
                k=m-d
                if states[k-1]==t:
                    x=2*k-1+states[k]
                    g=gcd(x,y)
                    u,v=sorted([x//g,y//g])
                    assert u<v and phi(x)==phi(y)
                    choices.add((u,v))
                    clean |= gcd(g,u*v)==1
                    shared |= g>1
                    break
        if not clean:template_misses.append(n)
        if not shared:shared_misses.append(n)
        if not choices:raise AssertionError(n)
        best=min(choices,key=lambda z:(z[1],z[0]))
        bests.append((best[1],n,best[0],len(choices)))
        for bound in [9,25,100,1000,10000]:
            if best[1]>bound and bound not in excluded:excluded[bound]=(n,best,len(choices))
    print('all horizons',400,limit,'largest necessary cofactor and horizon',max(bests))
    print('first failures for each proposed cofactor bound',excluded)
    print('no coprime multiplier',len(template_misses),template_misses[:10])
    print('no nontrivial common factor',len(shared_misses),shared_misses[:10])
    print('first horizon',bests[0], 'case 406',bests[6])
if __name__=='__main__':profile(int(sys.argv[1]))
