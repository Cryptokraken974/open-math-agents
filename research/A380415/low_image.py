"""Complete low-output obstruction for A380415, by two inverse computations."""
from array import array
from functools import cache
from math import isqrt
from pathlib import Path
import json

listed={1,2,6,12,18,20,22,36,42,48,72,96,108}
def divisors(t):
    return sorted({v for i in range(1,isqrt(t)+1) if t%i==0 for v in (i,t//i)})
def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
@cache
def inverses(t,minimum=3):
    if t==1:return (1,)
    if t<=0:return ()
    result=[]
    for d in divisors(t):
        p=d+1
        if p<minimum or not prime(p):continue
        rem=t//d; pp=p
        while True:
            result.extend(pp*tail for tail in inverses(rem,p+1))
            if rem%p:break
            rem//=p;pp*=p
    return result

def walk(cap):
    S=[sorted(set(range(cap+1))-listed)]
    while S[-1]:
        k=len(S)
        vals={x-2*k+1 for t in S[-1] for x in inverses(t) if x>=2*k-1}
        S.append(sorted(vals))
        if k>30:raise ValueError('sequence did not terminate')
    return S

def check(S):
    # Every odd x satisfies x <= phi(x)^2 (OddBound.lean).
    bound=max(max(layer,default=0) for layer in S)**2
    phi=array('I',range(bound+1))
    for p in range(2,bound+1):
        if phi[p]==p:
            for x in range(p,bound+1,p):phi[x]-=phi[x]//p
    for k,prev in enumerate(S[:-1],1):
        want=set(prev)
        actual={x-(2*k-1) for x in range(2*k-1,max(prev)**2+1,2) if phi[x] in want}
        assert actual==set(S[k])
    assert all(0 not in r for r in S[1:]) and S[-1]==[]
    return bound
for cap in (35,53):
    layers=walk(cap)
    print(cap,len(layers)-1,[len(row) for row in layers],check(layers))
    Path(f'low{cap}.json').write_text(json.dumps(layers)+'\n')
