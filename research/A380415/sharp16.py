"""Exhaustively test all shorter anchor lengths at n=406."""
from math import gcd
from functools import cache
# Compute totients by trial division, independently of the collision certificates.
@cache
def tot(n):
    x=n;result=n;p=2
    while p*p<=x:
        if x%p==0:
            result-=result//p
            while x%p==0:x//=p
        p+=1
    return result-result//x if x>1 else result
def states(n):
    curr=0;cut={n:0}
    for k in range(n,0,-1):
        curr=tot(2*k-1+curr);cut[k-1]=curr
    return cut
actual=states(406)
hits=[]
for m in range(320,406):
    candidate=states(m)
    for b in range(max(203,m-16),m):
        if actual[b]==candidate[b]:hits.append((m-b,b,m,actual[b]))
print('matches with anchor length at most 16:',hits)
assert hits and min(t[0] for t in hits)==16
