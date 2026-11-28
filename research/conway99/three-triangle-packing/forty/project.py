"""Exact fast check for the full-span version of the forty-point criterion."""
from itertools import combinations
from unsplit import eliminate
def known(k,H):
    from forty import layouts
    Y,Z=layouts(k)
    n=1+k+len(Y);adj=[set() for i in range(n)]
    def edge(i,j):adj[i].add(j);adj[j].add(i)
    for p in range(k):
        edge(0,p+1);edge(1+p,1+(p^1))
    for i,y in enumerate(Y):
        for p in y:edge(1+p,1+k+i)
        for j in H[i]:edge(1+k+i,1+k+j)
    a,scale,b,rank=((3,9,1,44) if k==14 else (4,27,2,110))
    K=[[a*scale*int(i==j)-scale*int(j in row)+b for j in range(n)] for i,row in enumerate(adj)]
    return adj,K,scale,b,rank
def projected(k,H,W,linear):
    from forty import layouts
    Y,Z=layouts(k)
    adj,K,scale,b,rank=known(k,H)
    # rank mod 101 suffices for certifying a positive control whose total Gram rank is already known.
    _,I=eliminate(K,len(K),101)
    print('Rank of the known root, root neighbors and retained points, modulo 101',len(I),'full target rank',rank,flush=True)
    if len(I)!=rank:return None
    B=[[b-scale*(int(i in (1+z[0],1+z[1])) if i<=k else int(W[i-k-1]>>x&1)) for i in I] for x,z in enumerate(Z)]
    mul=linear[2];Q=linear[1]([[K[i][j] for j in I] for i in I]);M=mul(mul(B,Q),list(zip(*B)))
    n=len(adj)
    G=[set(s) for s in adj]+[set() for z in Z]
    def edge(i,j):G[i].add(j);G[j].add(i)
    for x,z in enumerate(Z):
        for p in z:edge(n+x,1+p)
        for y,w in enumerate(W):
            if w>>x&1:edge(y+1+k,n+x)
        for j in range(x):
            if M[x][j]==b-scale:edge(n+x,n+j)
            elif M[x][j]!=b:return None
    if any(len(r)!=k for r in G) or any(len(G[i]&G[j])!=2-int(j in G[i]) for i,j in combinations(range(len(G)),2)):return None
    return G
