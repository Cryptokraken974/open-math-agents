"""Replay on the independent 243-point ternary graph, with only rank-many rows specified."""
from pathlib import Path
from collections import Counter
import sys
from forty import use_far, layouts, mask, data, restore, staropts, complete
tiling=Path(sys.argv[1]).resolve();sys.path.insert(0,str(tiling))
from controls import ternary,verify_graph
A=ternary();k=verify_graph(A);M=A[0];labels=[]
for p in sorted(M):
    if p not in labels:labels.extend([p,next(iter(M&A[p]))])
ix={p:i for i,p in enumerate(labels)}
U={tuple(sorted(ix[p] for p in A[x]&M)):x for x in range(1,len(A)) if x not in M}
linear=use_far(tiling/'far');Y,Z=layouts(k);yp=[U[y] for y in Y];zp=[U[z] for z in Z]
H=[{j for j,v in enumerate(yp) if v in A[x]} for x in yp]
W=[mask(j for j,v in enumerate(zp) if v in A[x]) for x in yp]
h=data(k,H,linear)
print('Retained points',len(H),'edges',sum(map(len,H))//2,'omitted cell edges',h['edges'],flush=True)
print('Cell incidence histogram',dict(sorted(Counter(h['b']).items())),flush=True)
print('Centered residual rank',len(h['I']),'bound',len(Z)-k,flush=True)
print('Profile domain histogram',dict(sorted(Counter(map(len,h['opts'])).items())),flush=True)
rest=restore(h,[W[i] for i in h['I']]);assert rest==W
print('Recovered every interface entry from the supplied independent rows.',flush=True)
S,cut,dom=staropts(h,H,rest)
assert all(any(P==frozenset(j for j,z in enumerate(S) if U[z] in A[U[s]]) for P,a,b in vv) for s,vv in zip(S,dom))
print('Signed hidden-row domain histogram',dict(sorted(Counter(map(len,dom)).items())),flush=True)
G=complete(h,H,rest,linear);assert G and verify_graph(G)==k
print('Reconstructed order',len(G),'all',len(G)*(len(G)-1)//2,'pairs passed.',flush=True)
if '--unseeded' in sys.argv:
    from unsplit import support_groups
    dims,groups,gg=support_groups(h,H,linear)
    print('Restricted column span dimensions',dict(sorted(Counter(dims).items())),flush=True)
    print('Minimal binary column counts',dict(sorted(Counter(map(len,groups)).items())),flush=True)
    for i,group in enumerate(groups):
        zz=[j for j,z in enumerate(Z) if i in z] if i<h['q'] else [j for j,z in enumerate(Z) if min(z)>=h['q']]
        actual=[frozenset(x for x,w in enumerate(W) if (w>>j)&1) for j in zz]
        print('Group',i,'coverage',len(set(actual)&set(group)),'of',len(actual),'in',len(group),flush=True)
if '--orient' in sys.argv:
    from unsplit import unsigned
    out=unsigned(h,H,linear);print('Unordered complete group systems',len(out),flush=True)
    from unsplit import color
    for sets,cells in out:
        for proposal in color(h,sets,cells):
            assert restore(h,[proposal[i] for i in h['I']])==proposal
            graph=complete(h,H,proposal,linear)
            if graph:
                assert verify_graph(graph)==k
                print('UNSEEDED success: independent input consisted only of the 144 labeled pairs and their 900 internal edges. All 29,403 pairs verified.',flush=True)
                raise SystemExit(0)
    print('No unseeded completion found by this conditional decoder.',flush=True)
from project import projected
vg=projected(k,H,rest,linear)
if vg:print('All missing-to-missing adjacencies recovered directly from the 55-point analogue Gram, with every pair checked.',flush=True)
