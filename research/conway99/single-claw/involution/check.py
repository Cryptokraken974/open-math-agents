from itertools import product,combinations
from collections import Counter

def check(d,directions):
    pts=list(product(range(3),repeat=d));inv=lambda p:tuple(-x%3 for x in p)
    origin=pts[0]; alpha=lambda p,q:tuple((b-a)%3 for a,b in zip(p,q))
    def edge(p,q):return alpha(p,q) in directions
    near=sorted(p for p in directions if p<inv(p))
    outer=sorted(p for p in pts if p!=origin and p not in directions and p<inv(p))
    k=2*len(near); e=k-2;n=len(outer)
    assert all(sum(edge(x,z)*edge(y,z) for z in pts)==2-edge(x,y) for x,y in combinations(pts,2))
    assert sum(edge(x,inv(x)) for x in pts if x<inv(x))==k//2
    L=[[int(edge(x,y))+int(edge(x,inv(y))) for y in outer] for x in outer]
    B=[[int(edge(x,y))-int(edge(x,inv(y))) for y in outer] for x in outer]
    V=[[int(edge(x,y))+int(edge(x,inv(y))) for y in near] for x in outer]
    W=[[int(edge(x,y))-int(edge(x,inv(y))) for y in near] for x in outer]
    M=[[int(t==2) for t in row] for row in L];S=[[abs(t) for t in row] for row in B]
    dot=lambda r,s:sum(a*b for a,b in zip(r,s))
    for i in range(n):
        kpartner=M[i].index(1)
        for h in range(len(near)):
            assert 2*V[kpartner][h] == 4 - 2*V[i][h] - sum(S[i][r]*V[r][h] for r in range(n))
    for i in range(n):
        assert sum(M[i])==1 and sum(S[i])==e-2
        for j in range(n):
            vi,wi=dot(V[i],V[j]),dot(W[i],W[j])
            assert dot(L[i],L[j])+L[i][j]==e*(i==j)+4-vi
            assert dot(B[i],B[j])+B[i][j]==e*(i==j)-wi
            rhs=(e-4)*(i==j)+4-vi-dot(S[i],S[j])-S[i][j]
            assert rhs==2*(dot(S[i],M[j])+dot(M[i],S[j])+M[i][j])
            if i==j:continue
            terms=[B[i][z]*B[j][z] for z in range(n) if S[i][z] and S[j][z]]
            if S[i][j]:terms.append(B[i][j])
            m=len(terms);assert 0<=m<=4 and 2*terms.count(-1)==m+wi
            if m>=3:assert len(set(terms))==2
    print(len(pts),"vertices,",n,"exterior orbits,",sum(map(sum,M))//2,
          "double partners;",n*n,"signed, unsigned and matching equations each verified.")
v=(1,0,0,0,0);ds=set()
for _ in range(11):
    ds.update([v,tuple(-i%3 for i in v)])
    v=tuple(((v[i-1] if i else 0)-v[-1]*(2,0,1,2,1)[i])%3 for i in range(5))
check(2,{(0,1),(0,2),(1,0),(2,0)})
check(5,ds)
