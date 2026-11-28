"""Certify the pair-and-claw criterion on a zero-based 84-vertex edge list."""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys

def indices(v):
    while v:
        lo=v&-v
        yield lo.bit_length()-1
        v^=lo

def from_edges(n, pairs):
    rows=[0]*n
    for x,y in pairs:
        if not 0<=x<n or not 0<=y<n or x==y or rows[x]>>y&1:raise ValueError('bad edge')
        rows[x]|=1<<y;rows[y]|=1<<x
    return rows

def claw(d):
    for x,nx in enumerate(d):
        left=nx
        while left:
            i=next(indices(left));left^=1<<i
            right=left&~d[i]
            while right:
                j=next(indices(right));right^=1<<j
                k=right&~d[j]
                if k:return x,i,j,next(indices(k))
    return None

def test(h,degree):
    if any(r.bit_count()!=degree for r in h):raise ValueError('incorrect degree')
    d=[0]*len(h)
    for i,j in combinations(range(len(h)),2):
        score=(h[i]&h[j]).bit_count()+((h[i]>>j)&1)
        if score not in (1,2):return 'bad pair',i,j,score
        if score==1:d[i]|=1<<j;d[j]|=1<<i
    q=claw(d)
    return ('induced claw',*q) if q else ('passed',)

if __name__=='__main__':
    assert min(Fraction(47*s*(84-s),4*84) for s in range(23,70))==Fraction(16215,112)
    assert claw(from_edges(4,[(0,1),(0,2),(0,3)]))==(0,1,2,3)
    assert claw(from_edges(5,set(combinations(range(5),2))-{(0,1)})) is None
    for t in [7,11]:
        f=[set((x,y)) for x,y in combinations(range(2*t),2) if (x^1)!=y]
        d=from_edges(len(f),[(i,j) for i,j in combinations(range(len(f)),2) if f[i]&f[j]])
        assert claw(d) is None
    print('Exact cut bound and induced-claw controls passed.')
    if sys.argv[1:]:
        h=from_edges(84,[tuple(map(int,r.split())) for r in Path(sys.argv[1]).read_text().splitlines()])
        print(*test(h,12))
