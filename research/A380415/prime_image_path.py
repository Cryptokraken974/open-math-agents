"""Produce an abstract trajectory where each interpolation is the totient of a prime.
For N and M the start is genuine. Each later step uses a smaller allowed seed s
congruent to the preceding output modulo M, with s+1 and 2k+1+s both prime.
"""
from residue_paths import sieve
from math import lcm
import hashlib,struct
def run(n,m,b=3):
    q=lcm(2,m)
    p0=2*n-1
    cap=3*n
    prime=sieve(cap)
    assert prime[p0]
    prev=p0
    digest=hashlib.sha256()
    for k in range(n-2,b-1,-1):
        # In this notation p is the next input prime; p-2k is the seed's prime witness.
        top=min(cap,prev+2*k)
        p=top-((top-prev-2*k)%q)
        while p>2*k and not(prime[p] and prime[p-2*k]):
            p-=q
        if p<=2*k:
            print(m,n,'greedy path stopped at cut',k)
            return
        seed=p-(2*k+1)
        assert 0<=seed<=prev-1 and seed%m==(prev-1)%m
        assert seed%2==0 and prime[seed+1] and prime[2*k+1+seed]
        digest.update(struct.pack('<I',p))
        prev=p
    print(m,n,b,prev-1,digest.hexdigest(),flush=True)
if __name__=='__main__':
    for m,n in [(2,7006),(6,21012),(30,70084),(210,315217)]:run(n,m)
