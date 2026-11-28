"""Standard library controls for the binary exterior and incidence-code proofs."""
from collections import Counter
from itertools import combinations, product
from math import comb
from fractions import Fraction

def indices(r):
    while r:
        b = r & -r
        yield b.bit_length()-1
        r ^= b

def mask(s):
    return sum(1 << j for j in s)

def mm(A,B):
    def row(r):
        x = 0
        for i in indices(r):
            x ^= B[i]
        return x
    return [row(r) for r in A]

def rank(a):
    piv={}
    for v in a:
        while v:
            i=v.bit_length()-1
            if i not in piv:
                piv[i]=v
                break
            v^=piv[i]
    return len(piv)

def controls():
    rook=[mask(j for j in range(9) if i!=j and (i//3==j//3 or i%3==j%3)) for i in range(9)]
    pts=list(product(range(3),repeat=5))
    loc={p:i for i,p in enumerate(pts)}
    steps=[]
    v=(1,0,0,0,0); f=(2,0,1,2,1)
    for _ in range(11):
        steps.extend([v,tuple(-x%3 for x in v)])
        v=tuple(((v[i-1] if i else 0)-v[-1]*f[i])%3 for i in range(5))
    golay=[mask(loc[tuple((a+b)%3 for a,b in zip(x,v))] for v in steps) for x in pts]
    return rook,golay

def check(adj):
    n=len(adj); d=adj[0].bit_count()
    assert all(r.bit_count()==d for r in adj)
    assert all((adj[x]&adj[y]).bit_count() == 2-((adj[x]>>y)&1) for x,y in combinations(range(n),2))
    root=0; near=list(indices(adj[root])); outer=[i for i in range(1,n) if i not in near]
    S=[adj[x]&adj[root] for x in outer]; mate=[mask(indices((adj[root]&adj[v]))) for v in range(n)]
    H=[mask(i for i,y in enumerate(outer) if adj[x] & (1<<y)) for x in outer]
    K=[mask(j for j,T in enumerate(S) if sum((mate[v]&T).bit_count() for v in indices(s))%2) for s in S]
    R=[mask(j for j,T in enumerate(S) if (T&s).bit_count()%2) for s in S]
    H2=mm(H,H); P=mm(H2,H)
    assert all(a^b==p for a,b,p in zip(H,K,P))
    assert mm(P,P)==P and not any(mm(P,K)) and not any(mm(P,S))
    assert all(row.bit_count()%2==0 for row in P)
    assert all(row>>i&1==0 for i,row in enumerate(P))
    assert all(a^b==c for a,b,c in zip(H2,H,R))
    assert all(row.bit_count()<=d-2 for row in H)
    assert all((H[x]&(1<<y)) or H[x]&H[y] or (S[x]&S[y]) for x,y in combinations(range(len(outer)),2))
    print(f'{n}-vertex control, binary ranks of H, H², H³:',tuple(map(rank,(H,H2,P))))
    if n==243: assert [rank(H),rank(H2),rank(P)]==[108,98,88]
    triangles=[(1<<x)|(1<<y)|(1<<z) for x in range(n) for y in indices(adj[x]) if x<y for z in indices(adj[x]&adj[y]) if y<z]
    T=[[t for t in triangles if t & 1<<x] for x in range(n)]
    five=Counter()
    for t in triangles:
        for x,y in combinations(indices(t),2):
            for u in T[x]:
                if u==t:continue
                for v in T[y]:
                    if v!=t:five[t^u^v]+=1
    assert all(s.bit_count()==5 for s in five)
    assert max(five.values())<=2
    # Both positive controls are Cayley graphs on F3^d. Each pair of
    # distinct directions spans an induced rook grid. No other grids can
    # occur, since each root's choice of two directions forces the grid.
    grids=n*comb(d//2,2)//9
    assert sum(v==2 for v in five.values())==9*grids
    print(f'{n}-vertex incidence: rank {rank(triangles)}, descriptor counts {dict(Counter(five.values()))}, grids {grids}.')

def kr(i,w):
    return sum((-1)**j*comb(w,j)*comb(99-w,i-j) for j in range(max(0,i+w-99),min(i,w)+1))

if __name__=='__main__':
    for G in controls():check(G)
    for g,rk in [(231,87),(143,88)]:
        q=lambda w:6432*kr(1,w)+13*(kr(4,w)-2079)+17*(kr(5,w)-24948+9*g)
        mx=max(q(w) for w in range(36,61,4))
        assert mx<0
        upper=1+Fraction(q(0),-mx)
        assert upper<2**(99-rk+1)
        print('grid ceiling, exact code size bound, incidence rank floor:',g,upper,rk)
