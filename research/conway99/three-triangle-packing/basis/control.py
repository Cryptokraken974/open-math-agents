"""Independent withheld-edge and double-triangle controls in the ternary 243-vertex graph."""
from itertools import product,combinations
from collections import Counter
from random import Random
from pathlib import Path
from basis import decoder,params,basis_ix
import json,sys
def graph():
    move=(1,0,0,0,0);moves=[]
    for _ in range(11):
        moves.extend((move,tuple(-b%3 for b in move)))
        move=tuple(((move[i-1] if i else 0)-move[-1]*(2,0,1,2,1)[i])%3 for i in range(5))
    points=list(product(range(3),repeat=5));ix={p:i for i,p in enumerate(points)}
    return [{ix[tuple((a+b)%3 for a,b in zip(p,d))] for d in moves} for p in points]
A=graph();assert all(len(x)==22 for x in A)
assert all(len(A[i]&A[j])==2-int(j in A[i]) for i,j in combinations(range(243),2))
T={0,min(A[0])};T|=set.intersection(*(A[i] for i in T))
N=set.union(*(A[i] for i in T))-T; F=sorted(set(range(243))-N-T);k=22
g=[set(F[j] for j in range(len(F)) if F[j] in A[i]) for i in F]
order=[0]+[i for i,y in enumerate(F) if y in g[0]]
tail=[j for j in range(len(F)) if j not in order]
rng=Random(442);rng.shuffle(tail)
f,m,c,u,s,ff,mm=params(k)
K=[[ff if i==j else f-s*(F[j] in g[i]) for j in range(len(F))] for i in range(len(F))]
sel=basis_ix(K,order+tail);assert len(sel)==107 and set(order)<=set(sel)
anchors=[F[i] for i in sel]; other=sorted(set(range(243))-T-set(anchors));rng.shuffle(other)
B=[{j for j,y in enumerate(anchors) if y in A[x]} for x in anchors]
profiles=[(x in N,{j for j,y in enumerate(anchors) if y in A[x]}) for x in other]
if '--save' in sys.argv:
    Path(__file__).with_name('control-input.json').write_text(json.dumps(dict(k=k,n=len(B),basis_edges=[(i,j) for i in range(len(B)) for j in B[i] if j<i],profiles=[(t,sorted(v)) for t,v in profiles]),separators=(',',':')))
G,colors=decoder(k,B,profiles)
triorder=[next(t for t in T if other[col[0]] in A[t]) for col in colors]
old=anchors+other+triorder
assert all((old[j] in A[old[i]])==(j in G[i]) for i,j in combinations(range(len(G)),2))
print('Rebuilt all 29,403 pairs including all 8,778 pairs among the 133 withheld-profile vertices; decoded all three center colors.')
assert len(other)==133 and len(old)==243
triangles={tuple(sorted((i,j,x))) for i in F for j in (A[i]&set(F)) for x in A[i]&A[j]&set(F)}
tally=Counter()
for U in map(set,triangles):
    N2=set.union(*(A[i] for i in U))-U
    M=N&N2; X=N-N2;Y=N2-N;D=set(range(243))-T-U-M-X-Y
    assert [len(v) for v in (M,X,Y,D)]==[18,42,42,135]
    h=[len(row&M) for row in A]
    q=sum(h[i] for i in M)//2
    assert sum(h[i]**2 for i in range(243))==20*18-2*q+2*18**2
    for i in D: assert len(A[i]&D)==10+h[i]
    for i in M: assert len(A[i]&D)==14+h[i]
    for S in [X,Y]:
        for i in S: assert len(A[i]&D)==12+h[i]
    tally[q]+=1
print('All',len(triangles),'anticomplete partners of one control triangle, double-near edge distribution',dict(sorted(tally.items())))
