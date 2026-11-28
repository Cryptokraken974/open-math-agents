"""Exact rank-one Schur completion with two allowed inner products, for a supplied anchor set."""
from itertools import combinations,product
import sys

def complete_diagonal(diag, offset, determinant, allowed, fixed=None):
    """Return signs of one solution, or None. Data are integer numerators with common positive denominator."""
    n=len(diag);parent=list(range(n));relation=[1]*n
    if any(d<0 for d in diag): return None
    def root(i):
        if i==parent[i]: return i,1
        r,s=root(parent[i]);relation[i]*=s;parent[i]=r
        return r,relation[i]
    for i,j in combinations(range(n),2):
        opts=(fixed[i,j],) if fixed is not None and (i,j) in fixed else allowed
        allowed_values=[v*determinant+offset[i][j] for v in opts]
        target=diag[i]*diag[j]
        if not target:
            if 0 not in allowed_values: return None
            continue
        signs={1 if w>0 else -1 for w in allowed_values if w*w==target}
        if not signs:return None
        if len(signs)==1:
            s=signs.pop();a,p=root(i);b,q=root(j)
            if a==b:
                if p*q!=s:return None
            else:
                parent[a]=b;relation[a]=s*p*q
    return [root(i)[1] for i in range(n)]

def schur(G,anchors,u,v,fixed=None):
    """Known diagonal and all inner products touching anchors; all other off-diagonals ignored."""
    n=len(G);r=len(anchors);fixed=fixed or {}; anchor_set=set(anchors)
    if len(anchor_set)!=r or any(i not in range(n) for i in anchors): return None
    for (i,j),v0 in fixed.items():
        if not 0<=i<j<n or v0 not in (u,v): return None
        if (i in anchor_set or j in anchor_set) and G[i][j]!=v0: return None
    for i in anchor_set:
        if any(i!=j and (G[i][j] not in (u,v) or G[i][j]!=G[j][i]) for j in range(n)): return None
    perm=anchors+[i for i in range(n) if i not in anchor_set]
    a=[[G[i][j] if p<r or q<r or p==q else 0 for q,j in enumerate(perm)] for p,i in enumerate(perm)]
    last=1
    for k in range(r):
        pivot=a[k][k]
        if pivot<=0:return None
        for i in range(k+1,n):
            e=a[k][i]
            for j in range(i,n):
                num=pivot*a[i][j]-e*a[k][j]
                a[i][j]=num//last
        last=pivot
    diag=[a[i][i] for i in range(r,n)];off=[row[r:] for row in a[r:]]
    sub={(i,j):fixed[k] for i,j in combinations(range(n-r),2) if (k:=tuple(sorted((perm[r+i],perm[r+j])))) in fixed}
    return perm[r:],diag,off,last,sub

def fill_rank_one(G,ids,diag,off,last,u,v,sub):
    signs=complete_diagonal(diag,off,last,(u,v),sub)
    if signs is None:return None
    C=[list(row) for row in G]
    for i,j in combinations(range(len(ids)),2):
        target=diag[i]*diag[j];sgn=signs[i]*signs[j]
        opts=(sub[i,j],) if (i,j) in sub else (u,v)
        w=next(w for w in opts if (s:=w*last+off[i][j])*s==target and (s==0 or (s>0)==(sgn>0)))
        C[ids[i]][ids[j]]=C[ids[j]][ids[i]]=w
    return C

def complete(G,anchors,u,v,fixed=None):
    result=schur(G,anchors,u,v,fixed)
    if result is None:return None
    ids,d,h,den,f=result
    return fill_rank_one(G,ids,d,h,den,u,v,f)

def anchor_basis(G,count,prime=1009):
    # A nonzero modular principal pivot certifies exact independence in the PSD input.
    n=len(G);a=[row.copy() for row in G];order=list(range(n))
    for k in range(count):
        pivot=next(i for i in range(k,n) if a[i][i]%prime)
        order[k],order[pivot]=order[pivot],order[k]
        a[k],a[pivot]=a[pivot],a[k]
        for row in a: row[k],row[pivot]=row[pivot],row[k]
        inv=pow(a[k][k],-1,prime)
        for i in range(k+1,n):
            q=a[i][k]*inv%prime
            for j in range(k+1,n):a[i][j]=(a[i][j]-q*a[k][j])%prime
    return order[:count]

def verify(g,edge,k):
    n=len(g)
    neigh=[{j for j in range(n) if j!=i and g[i][j]==edge} for i in range(n)]
    assert all(len(s)==k for s in neigh)
    assert all(len(neigh[i]&neigh[j])==2-(j in neigh[i]) for i,j in combinations(range(n),2))

def rook():
    V=list(product(range(3),repeat=2))
    G=[[4 if a==b else -2 if a[0]==b[0] or a[1]==b[1] else 1 for b in V] for a in V]
    count=0
    for anchors in combinations(range(9),3):
        W=complete(G,list(anchors),-2,1)
        if W is None: continue
        verify(W,-2,4);count+=1
        known={(i,j):G[i][j] for i,j in combinations(range(9),2)}
        assert complete(G,list(anchors),-2,1,known)==G
    print('9-point rook graph: successful independent 3-anchor selections',count)
    return count

def berlekamp():
    # The 243-point ternary Berlekamp–van Lint–Seidel graph.
    V=list(product(range(3),repeat=5));D=set();g=(1,0,0,0,0)
    for _ in range(11):
        D.update([g,tuple((-a)%3 for a in g)])
        g=tuple(((g[i-1] if i else 0)-g[-1]*(2,0,1,2,1)[i])%3 for i in range(5))
    G=[[110 if a==b else -25 if tuple((x-y)%3 for x,y in zip(a,b)) in D else 2 for b in V] for a in V]
    verify(G,-25,22)
    anchors=anchor_basis(G,109)
    W=complete(G,anchors,-25,2)
    assert W is not None
    verify(W,-25,22)
    print('243-point graph: 109 independent anchors, 134 remaining vectors; all 29403 pair counts verified. Original recovered:',W==G)

if __name__=='__main__':
    assert complete_diagonal([1,1,1],[[0]*3 for _ in range(3)],1,(-1,0)) is None
    assert complete_diagonal([1,1,1],[[0]*3 for _ in range(3)],1,(-1,1)) is not None
    assert complete_diagonal([0,1],[[0,0],[0,0]],1,(-1,2)) is None
    assert complete_diagonal([0,1],[[0,0],[0,0]],1,(0,2)) is not None
    rook()
    if '--large' in sys.argv: berlekamp()
