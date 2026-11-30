"""Check the product formula against the OEIS b-file and the odd-divisor bijection."""
from math import comb, isqrt, prod
import sys

def weight_table(limit):
    smallest = list(range(limit+1))
    for p in range(2, isqrt(limit)+1):
        if smallest[p] == p:
            for j in range(p*p, limit+1, p):
                if smallest[j] == j:
                    smallest[j] = p
    prime_index = {p:i for i,p in enumerate((p for p in range(2,limit+1) if smallest[p]==p),1)}
    for h in range(1,limit+1):
        c = {}
        n = h
        while n>1:
            p=smallest[n]
            i=prime_index[p]
            c[i]=c.get(i,0)+1
            n//=p
        if max(c,default=0)!=len(c):
            yield 0
            continue
        count=1
        total=0
        for i in range(len(c),0,-1):
            total+=c[i]
            count*=comb(total-1,c[i]-1)
        yield count

if __name__=='__main__':
    rows=dict(tuple(map(int,line.split())) for line in open(sys.argv[1]) if line.strip() and not line.startswith('#'))
    for n,v in enumerate(weight_table(max(rows)),1):
        if n in rows: assert v==rows[n],n
    for N in range(1,1001):
        pairs={(k,r) for k in range(1,isqrt(2*N)+1) if N%k==0 or 2*N%k==0
               for b in [2*N//k] if k*b==2*N and b>k and (b-k)%2==1 for r in [(b-k+1)//2]}
        odds={i for i in range(1,N+1,2) if N%i==0}
        assert {(k if k%2 else 2*r+k-1) for k,r in pairs}==odds
        assert len(pairs)==len(odds)
    print(f'All {len(rows)} supplied OEIS terms match. Every weight from 1 through 1000 passes the bijection check.')
