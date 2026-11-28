"""Two direct counts on the known ternary SRG and a reproducible Conway packing seed."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys

def ternary():
    v=(1,0,0,0,0); generators=set()
    for _ in range(11):
        generators|={v,tuple(-j%3 for j in v)}
        v=tuple(((v[i-1] if i else 0)-v[-1]*(2,0,1,2,1)[i])%3 for i in range(5))
    pts=list(product(range(3),repeat=5));ix={v:i for i,v in enumerate(pts)}
    return [{ix[tuple((a+b)%3 for a,b in zip(x,s))] for s in generators} for x in pts]

def triangles(G,V):
    return [(x,y,z) for x in sorted(V) for y in sorted(G[x]&V) if x<y
            for z in sorted(G[x]&G[y]&V) if y<z]

def verify(G,S,k):
    V=sorted(set(range(len(G)))-set(S))
    U=[set(S)&G[x] for x in V]; r=[len(q) for q in U]; A=[G[x]&set(V) for x in V]
    caps=0;score=0
    for i,j in combinations(range(len(V)),2):
        adj=int(V[j] in A[i]);cap=2-len(U[i]&U[j])-adj-len(A[i]&A[j])
        assert cap>=0
        caps+=2*cap
        score+=adj*(2*k-r[i]-r[j])
    target=sum((k-v)**2 for v in r); degree_error=sum((len(a)+v-k)**2 for a,v in zip(A,r))
    assert 2*(target-score)==caps+degree_error
    return score,target,degree_error,caps

def main():
    G=ternary();V=set(range(243))
    assert all(len(G[i]&G[j])==2-int(i in G[j]) for i,j in combinations(V,2))
    tri=triangles(G,V);T=tri[0]; far=V-set(T)-set.union(*(G[x] for x in T))
    assert len(far)==180
    F=triangles(G,far); counts=Counter(y for t in F for y in t)
    I=sum(n*(n-1)//2 for n in counts.values())
    base=sum(counts[x]*counts[y] for x in far for y in G[x]&far if x<y)
    P=0;cross=0; example=None; intersections=0
    for s,t in combinations(F,2):
        if set(s)&set(t):intersections+=1;continue
        n=sum(v in G[w] for v in s for w in t);cross+=n
        if n==0:
            P+=1
            if example is None:example=(s,t)
    assert I==intersections and base==3*len(F)+4*I+cross
    S=tuple(T)+tuple(example[0])+tuple(example[1])
    print('243-point graph, central triangle',T,'far triangles',len(F),'anticomplete pairs',P,'intersecting pairs',I)
    print('243-point score, target, degree errors, ordered pair deficits',verify(G,S,22))
    # Retain the entire multiple-hit system, the required singletons and 36-u nonneighbors.
    exterior=sorted(V-set(S)); hits={x:frozenset(set(S)&G[x]) for x in exterior}
    triple=[x for x in exterior if len(hits[x])==3]
    chosen=[x for x in exterior if len(hits[x])>=2]
    for c in S:
        needed=sum(c in hits[x] for x in triple)
        chosen += [x for x in exterior if hits[x]=={c}][:needed]
    chosen += [x for x in exterior if not hits[x]][:36-len(triple)]
    assert len(chosen)==len(set(chosen))==90
    sel=list(S)+chosen; ids={x:j for j,x in enumerate(sel)}
    small=[{ids[y] for y in G[x] if y in ids} for x in sel]
    result=verify(small,range(9),14)
    print('Conway packing seed, u',len(triple),'score, target, degree errors, ordered pair deficits',result)
    if len(sys.argv)>1:
        text=[str(sum(1<<S.index(c) for c in hits[x])) for x in chosen]
        edges=[f'{i} {j}' for i,j in combinations(range(90),2) if chosen[i] in G[chosen[j]]]
        Path(sys.argv[1]).write_text(' '.join(text)+'\n'+'\n'.join(edges)+'\n')
if __name__=='__main__':main()
