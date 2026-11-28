"""Generate two known positive controls from scratch and verify every final pair."""
from itertools import combinations, product
from reconstruct import check, complete, endpoints

def verify_graph(A):
    k=len(A[0])
    assert all(len(row)==k for row in A)
    for x,y in combinations(range(len(A)),2):
        assert len(A[x]&A[y]) == 2-(y in A[x])
    return k

def rook():
    vs=list(product(range(3),repeat=2))
    return [{j for j,w in enumerate(vs) if j!=i and any(x==y for x,y in zip(v,w))}
            for i,v in enumerate(vs)]

def ternary():
    D=set()
    v=(1,0,0,0,0)
    for _ in range(11):
        D.update([v,tuple((-t)%3 for t in v)])
        v=tuple(((v[i-1] if i else 0)-v[-1]*(2,0,1,2,1)[i])%3 for i in range(5))
    vs=list(product(range(3),repeat=5))
    index={x:i for i,x in enumerate(vs)}
    return [{index[tuple((a+b)%3 for a,b in zip(x,d))] for d in D} for x in vs]

def run(A):
    k=verify_graph(A)
    near=A[0]
    rel=[]
    for a in sorted(near):
        if a in rel: continue
        mate,=near&A[a]
        rel.extend([a,mate])
    labs={a:i for i,a in enumerate(rel)}
    outer={tuple(sorted(labs[p] for p in near&A[x])):x for x in range(1,len(A)) if x not in near}
    assert set(outer)==set(endpoints(k))
    vs=endpoints(k)
    ids=[outer[x] for x in vs]
    tris=[]
    for i,j in combinations(range(len(vs)),2):
        if ids[j] not in A[ids[i]] or not set(vs[i]).isdisjoint(vs[j]):continue
        w,=A[ids[i]]&A[ids[j]]
        w=ids.index(w)
        if j<w: tris.append((vs[i],vs[j],vs[w]))
    result=complete(k,tris)
    edges=result.pop('edges')
    inverted=[0]+rel+ids
    recovered=[set() for p in A]
    for x,y in edges:
        v,w=inverted[x],inverted[y]
        recovered[v].add(w)
        recovered[w].add(v)
    assert recovered==A
    verify_graph(recovered)
    print(result,'full input graph recovered exactly and all pairs pass')

if __name__=='__main__':
    run(rook())
    run(ternary())
