"""Generate the known ternary graph, retain only a permuted unlabeled far graph as decoder input."""
from itertools import product,combinations
from random import Random
from pathlib import Path
import json
def ternary():
    moves=set(); v=(1,0,0,0,0)
    for _ in range(11):
        moves.update((v,tuple(-a%3 for a in v)))
        v=tuple(((v[i-1] if i else 0)-v[-1]*(2,0,1,2,1)[i])%3 for i in range(5))
    pts=list(product(range(3),repeat=5));pos={v:i for i,v in enumerate(pts)}
    return [{pos[tuple((a+b)%3 for a,b in zip(x,t))] for t in moves} for x in pts]
def make(n,out):
    A=ternary(); assert len(A)==243
    assert all(len(A[i]&A[j])==2-int(i in A[j]) for i,j in combinations(range(243),2))
    a=0;b=min(A[a]); c,=A[a]&A[b]
    tri={a,b,c}; near=set.union(*(A[x] for x in tri))-tri
    far=sorted(set(range(len(A)))-near-tri)
    Random(n).shuffle(far); F={j:i for i,j in enumerate(far)}
    E=[(i,j) for i,j in combinations(range(len(far)),2) if far[i] in A[far[j]]]
    out.joinpath('control.edges').write_text('180 16 18\n'+''.join(f'{i} {j}\n' for i,j in E))
    truth=sorted(sorted(F[y] for y in A[x] if y in F) for x in near)
    out.joinpath('control.truth').write_text('\n'.join(' '.join(map(str,s)) for s in truth)+'\n')
if __name__=='__main__':make(99,Path('.'))
