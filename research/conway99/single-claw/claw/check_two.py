"""Elementary controls for the two-pattern proof. Python 3.10+."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb


def edges(n, pairs):
    rows=[0]*n
    for x,y in pairs:
        assert x!=y
        rows[x]|=1<<y
        rows[y]|=1<<x
    return rows


def indices(m):
    while m:
        b=m&-m
        yield b.bit_length()-1
        m^=b


def triangle(rows, vertices, complement=False):
    def adjacent(x):
        return (~rows[x]&~(1<<x)) if complement else rows[x]
    for u in indices(vertices):
        neighbors=vertices&adjacent(u)
        for v in indices(neighbors):
            third=neighbors&adjacent(v)
            if third:
                return u,v,next(indices(third))


def obstruction(rows):
    for x,neighbors in enumerate(rows):
        leaves=triangle(rows,neighbors,True)
        if leaves: return 'claw',(x,*leaves)
    for i,j in combinations(range(len(rows)),2):
        if not(rows[i]>>j&1):
            shared=triangle(rows,rows[i]&rows[j])
            if shared: return 'K5-e',(i,j,*shared)
    return None


def possibilities():
    out=[]
    for a in range(16):
        for b in range(15):
            for c in range(13):
                if 11*a+12*b+13*c!=168: continue
                if a and c<11: continue
                if c and a+2*b<13: continue
                if (13*c-11*a)%2: continue
                if not a and c: continue  # every 13-degree vertex would have an even degree
                out.append((a,b,c))
    return out


assert Fraction(3780,289)<14
assert possibilities()==[(0,14,0)]
assert obstruction(edges(4,[(0,1),(0,2),(0,3)]))[0]=='claw'
assert obstruction(edges(5,set(combinations(range(5),2))-{(0,1)}))[0]=='K5-e'
g3=edges(6,[(0,1),(1,2),(1,3),*combinations([2,3,4,5],2)])
assert obstruction(g3) is None   # The previous third pattern, on its own, passes the reduced test.
for t in (7,11):
    root=[frozenset((i,j)) for i,j in combinations(range(2*t),2) if j!=(i^1)]
    line=edges(len(root),[(i,j) for i,j in combinations(range(len(root)),2) if root[i]&root[j]])
    assert obstruction(line) is None
    assert len(root)==(2*t)*(t-1) and all(r.bit_count()==4*t-6 for r in line)
    print(f'{len(root)} vertices, {4*t-6}-regular: no forbidden pattern.')
print('Claw and K5-e both detected; standalone old G3 passes; unique degree profile (0,14,0).')
