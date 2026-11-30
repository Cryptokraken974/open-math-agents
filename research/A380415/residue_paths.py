"""Construct and replay false paths admitted by downward closure in each residue."""
from math import gcd,isqrt,lcm
from bisect import bisect_right
def sieve(limit):
    tab=bytearray(b'\x01')*(limit+1)
    tab[:2]=b'\0\0'
    for p in range(2,isqrt(limit)+1):
        if tab[p]:
            tab[p*p::p]=b'\0'*((limit-p*p)//p+1)
    return tab
def run(m,X,b=3):
    q=lcm(m,2)
    tab=sieve(2*X)
    # a is the horizon residue, j indexes the outgoing layer.
    a=next(a for a in range(q) if all(gcd(a*(a-1)-(j+1)**2+3*(j+1)-1,q)==1 for j in range(q)))
    first=next(p for p in range(14*X//10,15*X//10) if tab[p] and (p-(2*a-1))%(2*q)==0)
    n=(first+1)//2
    classes={r:[] for r in range(q) if gcd(r,q)==1}
    for p in range(X//2,17*X//10):
        if tab[p]:classes[p%q].append(p)
    start=16*X//10
    reps={r:ls[bisect_right(ls,start)] for r,ls in classes.items()}
    width=max(reps.values())-min(reps.values())
    latest={}
    for p in range(start,17*X//10):
        if tab[p]:
            latest[p%q]=p
            if len(latest)==len(reps) and p-min(latest.values())<width:
                width=p-min(latest.values())
                reps=latest.copy()
    # Odd preimages of t=2 mod 4 must be powers of one odd prime.
    possible=bytearray(len(tab))
    for p in range(3,len(tab),4):
        if not tab[p]:continue
        t=p-1
        while t<len(possible):
            possible[t]=1
            t*=p
    rejected=0
    old=first
    for k in range(n-2,b-1,-1):
        r=(old+2*k)%q
        if k>=width: prime=reps[r]
        else:
            ls=classes[r]
            idx=bisect_right(ls,min(old+2*k,max(reps.values())))-1
            assert idx>=0
            prime=ls[idx]
        seed=prime-2*k-1
        assert 0<=seed<=old-1 and seed%2==0 and seed%m==(old-1)%m and tab[prime]
        if seed%4==2 and not possible[seed]:
            rejected+=1
        old=prime
    print('modulus',m,'horizon',n,'cut',b,'false path value',old-1,'prime cluster width',width,'impossible odd-totient seeds',rejected,flush=True)
if __name__=='__main__':
    for m,X in [(2,10000),(6,30000),(30,100000),(210,450000)]:run(m,X)
