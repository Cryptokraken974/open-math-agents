"""Enumerate all compatible 60-vertex far graphs for an unlabeled 41-vertex full-rank seed.

Usage: python3 complete41.py graph.edges path/to/far_rows [output_directory]
Each passing far graph must still pass the companion unlabeled 60-vertex recognizer.
"""
from pathlib import Path
from itertools import combinations
from tempfile import TemporaryDirectory
import subprocess,sys
from basis import metric
def read(path):
    raw=Path(path).read_bytes()
    lines=raw.decode().strip().splitlines()
    if lines[0]!='41':raise ValueError('41 required')
    g=[set() for i in range(41)]
    for ln in lines[1:]:
        x,y=map(int,ln.split())
        if not(0<=x<41 and 0<=y<41 and x!=y and y not in g[x]):raise ValueError('edge')
        g[x].add(y);g[y].add(x)
    return raw,g
def prime_candidates(raw,exe):
    pool=None;count=0;p=1009
    while count<2:
        while any(p%d==0 for d in range(2,int(p**0.5)+1)):p+=2
        out=subprocess.run([exe,str(p)],input=raw,capture_output=True)
        if out.returncode==3:p+=2;continue
        if out.returncode!=0:raise RuntimeError(out.stderr.decode())
        print(out.stderr.decode(),end='')
        S={tuple(map(int,row.split())) for row in out.stdout.decode().splitlines()}
        pool=S if pool is None else pool&S
        count+=1;p+=2
    return pool
def complete(path,exe,out=None):
    raw,B=read(path)
    if any(len(a)>8 for a in B) or any((i in B[j])+len(B[i]&B[j])>2 for i,j in combinations(range(41),2)):return
    try:_,det=metric(14,B,[])
    except ValueError:return
    print('Positive definite basis determinant',det,flush=True)
    pool=sorted(prime_candidates(raw,exe));print('survive both modular norms',len(pool))
    # Exact norms in small batches, then exact cross correlations as needed.
    S=[]
    for k in range(0,len(pool),32):
        piece=pool[k:k+32];V,den=metric(14,B,[(False,set(x)) for x in piece])
        S.extend(set(x) for i,x in enumerate(piece) if V[i][i]==37*den)
    print('exact far profiles',len(S))
    if len(S)<19:return
    gram,den=metric(14,B,[(False,x) for x in S]);compatible=[set() for x in S];adj=[set() for x in S]
    for i,j in combinations(range(len(S)),2):
        if gram[i][j] in (den,-11*den):compatible[i].add(j);compatible[j].add(i)
        if gram[i][j]==-11*den:adj[i].add(j);adj[j].add(i)
    degrees=[8-len(n) for n in B];serial=0
    def dfs(chosen,eligible):
        nonlocal serial
        if len(chosen)==19:
            if any(degrees) or any(len(S[x])+len(adj[x]&set(chosen))!=8 for x in chosen):return
            D=[set(v) for v in B]+[set() for _ in chosen]
            for q,x in enumerate(chosen):
                for i in S[x]:D[i].add(41+q);D[q+41].add(i)
                for r,y in enumerate(chosen[:q]):
                    if y in adj[x]:D[q+41].add(r+41);D[r+41].add(q+41)
            if any((j in D[i])+len(D[i]&D[j])>2 for i,j in combinations(range(60),2)):return
            serial+=1
            if out:
                d=Path(out);d.mkdir(exist_ok=True,parents=True)
                (d/('candidate-%d.edges'%serial)).write_text('60 8 10\n'+''.join(f'{i} {j}\n' for i,j in combinations(range(60),2) if j in D[i]))
            return
        while len(eligible)+len(chosen)>=19:
            x=min(eligible);eligible.remove(x)
            if any(degrees[i]==0 for i in S[x]):continue
            for i in S[x]:degrees[i]-=1
            dfs(chosen+[x],eligible&compatible[x])
            for i in S[x]:degrees[i]+=1
    dfs([],set(range(len(S))))
    print('far graphs for final unlabeled recognition',serial)
if __name__=='__main__':complete(*sys.argv[1:])
