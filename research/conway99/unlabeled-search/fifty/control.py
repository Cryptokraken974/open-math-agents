from itertools import combinations
from pathlib import Path
import sys
if len(sys.argv)>1 and not sys.argv[1].startswith('--'):sys.path.insert(0,sys.argv[1])
else:sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'triangle-tiling'))
from controls import ternary,verify_graph
from erasure import data,recover,hidden_options,triangle_invariants
A=ternary();k=verify_graph(A);near=A[0];rel=[]
for a in sorted(near):
    if a not in rel:rel.extend((a,next(iter(near&A[a]))))
labels={v:i for i,v in enumerate(rel)}
outer={tuple(sorted(labels[v] for v in near&A[x])):x for x in range(1,len(A)) if x not in near}
Q=rel[2:];U=[outer[0,p] for p in range(2,k)];V=[outer[1,p] for p in range(2,k)]
far_tags=sorted(e for e in outer if min(e)>=2)
far=[outer[e] for e in far_tags];Y=[y for e,y in zip(far_tags,far) if min(e)>2]
Z=[y for e,y in zip(far_tags,far) if min(e)==2]
D=[{j for j,v in enumerate(Y) if v in A[y]} for y in Y]
L=[[int(v in A[y]) for v in U+V+Z] for y in Y]
h=data(k,D)
restored=recover(h,[L[i] for i in h['I']])
assert restored==L
cuts,opts=hidden_options(D,h,restored)
for i,z in enumerate(Z):
    true=next((j for j,w in enumerate(Z) if w in A[z]),None)
    signs=(true,{j for j,v in enumerate(U) if v in A[z]},{j for j,v in enumerate(V) if v in A[z]})
    assert signs in opts[i]
assert all(len(o)==1 for o in opts)
G=[{j for j,v in enumerate(far) if v in A[y]} for y in far]
counts=triangle_invariants(k,G,far_tags)
assert counts['fixed_crossings']==sum(v in A[u] for u,v in zip(U,V))
print('Known graph',len(A),'far set',len(far),'visible far set',len(Y),'erased star',len(Z))
print('Signed-incidence residual rank',len(h['I']),'of at most',2*(k-2)-4)
print('Max domain over all rows',max(map(len,h['opts'])),'anchor domain sizes', [len(h['opts'][i]) for i in h['I']])
print('Anchored recovery agrees on every incidence; every hidden star row has one surviving option.')
print('Triangle control',counts)
if '--unseeded' in sys.argv:
    from erasure import recover_column_sets,nullspace
    dims,groups=recover_column_sets(h)
    print('dimensions of single-label support subspaces',dims, flush=True)
    for p,g in enumerate(groups):
        if g is None:continue
        known=[frozenset(i for i,y in enumerate(Y) if w in A[y]) for w in [U[p],V[p]]+([Z[p-2]] if p>=2 else [])]
        assert set(g)==set(known)
    if all(groups):
        zcols=[];a=[];b=[]
        for p,g in enumerate(groups):
            if p>=2:
                zz,=(c for c in g if len(c)==k-7)
                zcols.append(zz);g=[c for c in g if c!=zz]
            a.append(g[0]);b.append(g[1])
        signs=nullspace([[int(i in v)-int(i in w) for v,w in zip(a,b)] for i in range(len(Y))],k-2)
        assert len(signs)==1 and all(abs(x)==1 for x in signs[0])
        for i,s in enumerate(signs[0]):
            if s<0:a[i],b[i]=b[i],a[i]
        raw=[[int(i in s) for s in a+b+zcols] for i in range(len(Y))]
        cut,opts=hidden_options(D,h,raw)
        assert all(len(o)==1 for o in opts)
        assert raw==L or all(x[:k-2]==v[k-2:2*(k-2)] and x[k-2:2*(k-2)]==v[:k-2] and x[2*(k-2):]==v[2*(k-2):] for x,v in zip(raw,L))
        assert all(o[0][0]==next((j for j,w in enumerate(Z) if w in A[z]),None) for o,z in zip(opts,Z))
        print('UNSEEDED: all three incidence systems and the hidden matching recovered, up to interchanging the first two colors.')
        import sys
        sys.path.insert(0,str(Path(sys.argv[1]).resolve()/'far') if len(sys.argv)>1 and not sys.argv[1].startswith('--') else str(Path(__file__).resolve().parent.parent/'triangle-tiling'/'far'))
        from solve import solve as full_solve
        from erasure import certified_completion
        G0=certified_completion(k,D,h,raw,full_solve)
        assert G0 and verify_graph(G0)==k
        print('Unseeded hidden-star completion followed by full reconstruction: all',len(G0)*(len(G0)-1)//2,'common-neighbor checks pass.')
