"""Recover the nine omitted centers using only the exterior adjacency graph (90 or 234 vertices)."""
from itertools import combinations
from random import Random
import sys
from pathlib import Path

def supports(Q):
    n=len(Q); B=[row[:] for row in Q]; cols=[]
    while len(cols)<9:
        unit=next((i for i in range(n) if B[i][i]==1),None)
        if unit is None:break
        c=B[unit][:]
        if any(v not in (0,1) for v in c):raise ValueError('invalid unit row')
        cols.append(c)
        ix=[i for i in range(n) if c[i]]
        for i in ix:
            for j in ix:B[i][j]-=1
    if not cols:
        # Only duplicate pair rows remain. The nonzero rows name the 27 edges of K3,3,3.
        rows=sorted(set(map(tuple,B))-{(0,)*n})
        if len(rows)!=27:raise ValueError('wrong pair-system order')
        reps=[next(i for i in range(n) if tuple(B[i])==r) for r in rows]
        stars=set()
        adjacent=lambda i,j: i==j or B[reps[i]][reps[j]]==1
        # A triangle of incident edges with four or more common closed neighbors is a star.
        for i,j,k in combinations(range(27),3):
            if not all(adjacent(a,b) for a,b in ((i,j),(i,k),(j,k))):continue
            common=frozenset(v for v in range(27) if all(adjacent(v,w) for w in (i,j,k)))
            if len(common)==6:stars.add(common)
        for star in sorted(stars,key=sorted):
            group={rows[t] for t in star}
            cols.append([int(tuple(B[i]) in group) for i in range(n)])
    if len(cols)!=9 or any(Q[i][j]!=sum(c[i]*c[j] for c in cols) for i in range(n) for j in range(i+1)):
        raise ValueError('endpoint factorization failed')
    return cols

def decode(A,k):
    n=len(A);expected=(99 if k==14 else 243) if k in (14,22) else None
    if n+9!=expected or any(i in row or any(j<0 or j>=n or i not in A[j] for j in row) for i,row in enumerate(A)):
        raise ValueError('invalid input graph')
    Q=[[(k-2)*int(i==j)+2-int(j in A[i])-len(A[i]&A[j]) for j in range(n)] for i in range(n)]
    cols=supports(Q)
    C=[{j for j in range(9) if j!=i and not any(a*b for a,b in zip(cols[i],cols[j]))} for i in range(9)]
    if any(len(row)!=2 or any((row-{j})-C[j] for j in row) for row in C):
        raise ValueError('centers do not form three triangles')
    G=[row|{n+p for p,c in enumerate(cols) if c[i]} for i,row in enumerate(A)]
    G.extend({j for j,v in enumerate(c) if v}|{n+j for j in C[p]} for p,c in enumerate(cols))
    if not all(len(row)==k for row in G) or not all(len(G[i]&G[j])==2-int(j in G[i]) for i,j in combinations(range(n+9),2)):
        raise ValueError('common-neighbor or degree condition failed')
    return G

def checks():
    from control import ternary,triangles
    G=ternary();V=set(range(243));T=triangles(G,V)[0];far=V-set(T)-set.union(*(G[x] for x in T))
    F=triangles(G,far)
    a,b=next((a,b) for a,b in combinations(F,2) if not(set(a)&set(b)) and not any(x in G[y] for x in a for y in b))
    S=set(T+a+b);out=sorted(V-S);Random(56).shuffle(out);ix={v:i for i,v in enumerate(out)}
    restored=decode([{ix[y] for y in G[x] if y in ix} for x in out],22)
    assert len(restored)==243
    print('Unlabeled 234-vertex exterior reconstructed a 243-vertex graph; all 29403 pairs pass.')
    for mask in (set(),{(0,3,6)},{(0,3,6),(1,4,7),(2,5,8)}):
        tags=list(map(frozenset,mask));tags.extend(frozenset([c]) for triple in mask for c in triple)
        for i,j in combinations(range(9),2):
            if i//3!=j//3:tags.extend([frozenset((i,j))]*(2-sum(i in t and j in t for t in mask)))
        tags.extend([frozenset()]*(36-len(mask)));Random(57).shuffle(tags)
        Q=[[len(v&w) for w in tags] for v in tags]
        got={tuple(c) for c in supports(Q)};truth={tuple(int(i in v) for v in tags) for i in range(9)}
        assert got==truth
    print('Recovered hidden coordinates in zero-, one-, and three-triple synthetic incidence systems.')
if __name__=='__main__':
    if len(sys.argv)==1:checks()
    else:
        k=int(sys.argv[1]);A=[set() for _ in range({14:90,22:234}[k])]
        for line in Path(sys.argv[2]).read_text().splitlines():
            i,j=map(int,line.split())
            if not 0<=i<j<len(A) or j in A[i]:raise ValueError('invalid undirected edge')
            A[i].add(j);A[j].add(i)
        print('Verified graph order',len(decode(A,k)))
