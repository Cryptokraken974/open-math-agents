"""Exact unlabeled recognition from binary support candidates, including a full pair check.
Input edge-list header: n, far degree, star size. Candidate lines are space-separated indices.
Uses integer fraction-free Gaussian elimination; stars and colors are not supplied."""
from itertools import combinations
from collections import Counter
from pathlib import Path
import sys

def parameters(n):
    if n==60:return (14,3,9,1,42)
    if n==180:return (22,4,27,2,108)
    raise ValueError('supported far orders are 60 and 180')

def schur(K,cols):
    n=len(K); k=len(cols); m=n+k
    T=[r+[c[i] for c in cols] for i,r in enumerate(K)]
    T+=[list(c)+[0]*k for c in cols]
    prev=1
    for i in range(n):
        pick=next((j for j in range(i,n) if T[j][j]>0),None)
        if pick is None:
            if any(T[j][l] for j in range(i,n) for l in range(i,n)):
                raise ValueError('far Gram is indefinite')
            break
        if i!=pick:
            T[i],T[pick]=T[pick],T[i]
            for row in T:row[i],row[pick]=row[pick],row[i]
        p=T[i][i]
        for j in range(i+1,m):
            row=T[j]; a=row[i]; ref=T[i]
            for l in range(j,m):
                row[l]=(p*row[l]-a*ref[l])//prev
                T[l][j]=row[l]
        prev=p
    else:i=n
    valid=[v for v in range(k) if all(T[j][n+v]==0 for j in range(i,n))]
    metric=[[-T[n+a][n+b] for b in valid] for a in valid]
    return i,prev,valid,metric

def full(D,clique,stars,k,r,scale,b,p,metric):
    n=len(D);L=3*(r+1); q=n+3
    G=[set(row) for row in D]+[set() for i in range(3+len(clique))]
    def edge(i,j):
        G[i].add(j);G[j].add(i)
    for i,j in combinations(range(n,q),2):edge(i,j)
    for t,(s,col) in enumerate(clique):
        edge(q+t,n+col)
        for i in stars[s]:edge(q+t,i)
        for u,(s2,col2) in enumerate(clique[:t]):
            y=L*metric[s][s2]+(2*scale if col==col2 else -scale)*p
            if y==(b-scale)*L*p:edge(q+t,q+u)
            elif y!=b*L*p:raise AssertionError('incompatible')
    assert all(len(row)==k for row in G)
    assert all(len(G[i]&G[j])==2-int(j in G[i]) for i,j in combinations(range(len(G)),2))
    return G

def solve(D,allS,exhaust=False):
    n=len(D);k,r,scale,b,rank=parameters(n);L=3*(r+1);m=3*(k-2)
    K=[[b+scale*(r*int(i==j)-int(j in D[i])) for j in range(n)] for i in range(n)]
    vec=[[b-scale*int(i in s) for i in range(n)] for s in allS]
    rk,p,valid,metric=schur(K,vec)
    print('Far rank',rk,'initial candidates',len(allS),'in range',len(valid),flush=True)
    if rk!=rank:return [],[]
    keep=[j for j in range(len(valid)) if L*metric[j][j]==p*(L*(r*scale+b)-2*scale)]
    stars=[allS[valid[j]] for j in keep];metric=[[metric[i][j] for j in keep] for i in keep]
    print('Correct norm',len(stars),'target',m,flush=True)
    # An exact colored clique in the compatibility graph. Use a high-degree branching
    # order; all six color orders are retained in the full enumeration.
    num=len(stars); rows=[0]*(3*num)
    for i,j in combinations(range(num),2):
        v=L*metric[i][j]
        for same in (True,False):
            if v in [p*(L*(b-scale*a)-(2*scale if same else -scale)) for a in (0,1)]:
                for a in range(3):
                    for c in range(3):
                        if (a==c)==same:
                            u=3*i+a;z=3*j+c;rows[u]|=1<<z;rows[z]|=1<<u
    out=[];visits=0
    def dfs(chosen,avail):
        nonlocal visits
        visits+=1
        if len(chosen)==m:
            out.append(chosen)
            return not exhaust
        if len(chosen)+avail.bit_count()<m:return False
        # Greedy proper coloring supplies an upper bound for each branch.
        left=avail;order=[];colors=[];h=0
        while left:
            h+=1;u=left
            while u:
                bit=u&-u;j=bit.bit_length()-1;u^=bit;left^=bit;u&=~rows[j];order.append(j);colors.append(h)
        for z in range(len(order)-1,-1,-1):
            if len(chosen)+colors[z]<m:return False
            j=order[z]
            if dfs(chosen+[j],avail&rows[j]):return True
            avail^=1<<j
        return False
    dfs([], (1<<(3*num))-1)
    print('Clique-search nodes',visits,'found',len(out),flush=True)
    if exhaust:
        families={tuple(sorted(j//3 for j in q)) for q in out}
        print('Distinct support families',len(families),'pairwise intersection sizes',[len(set(a)&set(b)) for a,b in combinations(sorted(families),2)])
        for q in out: full(D,[(j//3,j%3) for j in q],stars,k,r,scale,b,p,metric)
    if not out:return [],[]
    assignment=[(j//3,j%3) for j in out[0]]
    return full(D,assignment,stars,k,r,scale,b,p,metric),[stars[j] for j,c in assignment]

def read(edgefile,candidates):
    h,*edges=Path(edgefile).read_text().splitlines();n,d,t=map(int,h.split());D=[set() for i in range(n)]
    for e in edges:
        a,b=map(int,e.split());D[a].add(b);D[b].add(a)
    assert all(len(s)==d for s in D)
    S=[frozenset(map(int,l.split())) for l in Path(candidates).read_text().splitlines()]
    assert len(set(S))==len(S) and all(len(s)==t for s in S)
    return D,S
if __name__=='__main__':
    D,S=read(*sys.argv[1:3]);
    try: A,used=solve(D,S,exhaust='--all' in sys.argv)
    except ValueError as err: print('No completion:',err); sys.exit(0)
    print('Full order',len(A),'verified pairs',len(A)*(len(A)-1)//2)
    if len(sys.argv)>3 and sys.argv[3]!='--all':
        truth=set(frozenset(map(int,l.split())) for l in Path(sys.argv[3]).read_text().splitlines())
        print('Recovered original incidence support family',set(used)==truth)
