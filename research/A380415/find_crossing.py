"""Find prime-only local crossings of the quadratic bound. Seed is unrestricted."""
from math import isqrt
from sympy import primerange,isprime
def search(d,b):
    c=b+d
    E=lambda t:t*(t-1)
    low=4*b*b+E(b)+2
    if low%2==0:low+=1
    upper=4*(b+1)**2+E(b+1)+1
    offsets=[E(k) for k in range(b,c)]+[E(c)] # extra condition seed+1 prime
    count=(upper-low)//2+1
    sieve=bytearray([1])*count
    for p in primerange(3,600):
        inv=(p+1)//2
        for o in {o%p for o in offsets}:
            start=((o-low)*inv)%p
            if start<count:sieve[start::p]=bytes((count-1-start)//p+1)
    for j,yes in enumerate(sieve):
        if not yes:continue
        C=low+2*j
        if all(isprime(C-o) for o in offsets):
            seed=C-1-E(c)
            return b,c,seed,[C-E(k) for k in range(c-1,b-1,-1)],C-1-E(b)
if __name__=='__main__':
    for d in (2,4,6,8):
        for b in range(216*d**3,216*d**3+250):
            ans=search(d,b)
            if ans:
                print(d,*ans,flush=True)
                break
