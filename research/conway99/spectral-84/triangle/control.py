"""Exact control of triangle deletion/reconstruction in the degree-22 ternary graph.

For these data ker(B^T) is exactly W. We certify the rational ranks by
inversion modulo a prime, and validate each recovered row over the integers.
Python standard library only.
"""
from itertools import combinations, product

def ternary_graph():
    reduction = (2, 0, 1, 2, 1)
    pts = list(product(range(3),repeat=5))
    lookup = {p:i for i,p in enumerate(pts)}
    v = (1,0,0,0,0)
    steps = []
    for _ in range(11):
        steps.extend([v,tuple(-x % 3 for x in v)])
        v = tuple(((v[j-1] if j else 0)-v[-1]*reduction[j])%3 for j in range(5))
    return [sum(1 << lookup[tuple((x+y)%3 for x,y in zip(p,s))] for s in steps) for p in pts]

def inverse_mod(M,p):
    n = len(M)
    R = [[x % p for x in row] + [int(i==j) for j in range(n)] for i,row in enumerate(M)]
    for j in range(n):
        k = next(k for k in range(j,n) if R[k][j])
        R[k],R[j] = R[j],R[k]
        f = pow(R[j][j],-1,p)
        R[j] = [(v*f)%p for v in R[j]]
        for i in range(n):
            if i!=j and R[i][j]:
                f = R[i][j]
                R[i] = [(a-f*b)%p for a,b in zip(R[i],R[j])]
    return [a[n:] for a in R]

def reconstruct(G,triple):
    center = set(triple)
    groups = [[j for j in range(len(G)) if j not in center and (G[i]>>j)&1] for i in triple]
    N = sum(groups,[])
    assert len(N)==len(set(N))==60
    F = sorted(set(range(len(G)))-center-set(N))
    assert len(F)==180
    D = [sum(((G[i]>>j)&1)<<a for a,j in enumerate(F)) for i in F]
    B = [sum(((G[i]>>j)&1)<<a for a,j in enumerate(F)) for i in N]
    Bcols = [sum(((row>>a)&1)<<i for i,row in enumerate(B)) for a in range(len(F))]
    assert all(row.bit_count()==16 for row in D)
    assert all(row.bit_count()==18 for row in B)
    assert all(all(((v>>(20*c)) & ((1<<20)-1)).bit_count()==2 for c in range(3)) for v in Bcols)
    for i,j in combinations(range(len(F)),2):
        assert (Bcols[i]&Bcols[j]).bit_count()+(D[i]&D[j]).bit_count()==2-((D[i]>>j)&1)
    # 60 P_W has diagonal-color blocks equal to 2 and off-color blocks equal to -1.
    gram = [[(a&b).bit_count()+3*int(i//20==j//20)-1 for j,b in enumerate(B)] for i,a in enumerate(B)]
    p = 1000003
    inv = inverse_mod(gram,p)
    # The inverse exists mod p, hence over Q. The two known color relations
    # now imply rank B=58 and ker(B^T)=W, so H=(2J-B-BD)B^T gram^{-1}.
    C = [[2-((row>>j)&1)-(row & mask).bit_count() for j,mask in enumerate(D)] for row in B]
    assert all(all(x>=0 for x in row) for row in C)
    rhs = [[sum(row[a] for a in range(len(F)) if mask>>a&1) for mask in B] for row in C]
    recovered = [[sum(r*s for r,s in zip(row,col))%p for col in zip(*inv)] for row in rhs]
    assert all(sum(x*gram[k][j] for k,x in enumerate(row))==rhs[i][j]
               for i,row in enumerate(recovered) for j in range(len(gram)))
    assert all(x==((G[N[i]]>>N[j])&1)
               for i,row in enumerate(recovered) for j,x in enumerate(row))
    print('center',triple, 'rankB',58,'near edges recovered',sum(map(sum,recovered))//2,'pairs',len(N)*(len(N)-1)//2)

if __name__=='__main__':
    data = ternary_graph()
    assert all(row.bit_count()==22 for row in data)
    assert all((data[i]&data[j]).bit_count()==2-((data[i]>>j)&1) for i,j in combinations(range(243),2))
    for root in (0,17,200):
        j = next(x for x in range(243) if data[root]>>x&1)
        l = next(x for x in range(243) if ((data[root]&data[j])>>x)&1)
        reconstruct(data,(root,j,l))
