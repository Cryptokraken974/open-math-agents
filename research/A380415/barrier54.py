"""Diagnostic for the unresolved output 54. No exhaustive horizon claim."""
from math import isqrt

def odd_preimages(t, lower=3):
    if t==1:
        yield 1
        return
    factors={d for i in range(1,isqrt(t)+1) if t%i==0 for d in (i,t//i)}
    for d in sorted(factors):
        p=d+1
        if p<lower or any(p%i==0 for i in range(2,isqrt(p)+1)):
            continue
        r=t//d
        q=p
        while True:
            for h in odd_preimages(r,p+1):
                yield q*h
            if r%p:
                break
            r//=p
            q*=p

def forbidden(s):
    y=isqrt(s+2)
    return y>=4 and y*y==s+2 and y%4==0 and y%3!=0

states={54}
for depth in range(1,22):
    offset=2*depth-1
    candidates={x-offset for t in states for x in odd_preimages(t) if x>=offset}
    states={s for s in candidates if not forbidden(s)}
    print(depth,len(candidates),len(states),max(states,default=0))
