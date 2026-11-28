"""Forty-point completion for Conway's graph. Standard Python, plus previous far solver."""
from itertools import combinations
from math import lcm
from pathlib import Path
import sys

def use_far(path):
    sys.path.insert(0, str(Path(path).resolve()))
    from solve import independent, inverse, mm, solve
    return independent, inverse, mm, solve

def pairs(k):
    return [v for v in combinations(range(k),2) if v[0]//2 != v[1]//2]

def layouts(k):
    q=k-4
    Y=pairs(q)
    Z=[v for v in pairs(k) if max(v)>=q]
    return Y,Z

def mask(bits):
    return sum(1 << b for b in bits)

def profiles(k,Z,sums,b):
    q=k-4
    ix={z:i for i,z in enumerate(Z)}
    pure=[z for z in Z if min(z)>=q]
    out=[]
    if any(t not in (0,1,2) for t in sums) or not 0<=b<=4:return out
    for edges in combinations(pure,b):
        left=[2-sum(q+j in z for z in edges) for j in range(4)]
        spots=[(p,v) for p,v in enumerate(sums[:q]) if v]
        if sum(v for p,v in spots)!=sum(left):continue
        def run(i,w):
            if i==len(spots):
                if left==[0]*4:out.append(w)
                return
            p,v=spots[i]
            for take in combinations([j for j,c in enumerate(left) if c],v):
                for j in take:left[j]-=1
                run(i+1,w|mask(ix[p,q+j] for j in take))
                for j in take:left[j]+=1
        run(0,mask(ix[z] for z in edges))
    return out

def data(k,H,linear):
    independent,inverse,mm,_=linear
    Y,Z=layouts(k);q=k-4;n=len(Y)
    if len(H)!=n or any(i in h or any(j not in range(n) or i not in H[j] for j in h) for i,h in enumerate(H)):
        raise ValueError('Expected a symmetric simple graph on the labeled nonmate pairs.')
    b=[len(h)-(k-10) for h in H]
    if any(v not in range(5) for v in b):raise ValueError('Degree outside the permitted range.')
    cell_edges=sum(map(len,H))//2-((k-10)*n//2+2*(k-6))
    if cell_edges not in (0,1,2,4) and k==14:raise ValueError('Four-point cell size is impossible.')
    if cell_edges not in range(7):raise ValueError('Four-point cell count out of bounds.')
    if k==14 and cell_edges==4 and set(b)!={1}:raise ValueError('A full Conway grid dominates its exterior.')
    if sum(v*(v-1)//2 for v in b)>8:raise ValueError('Too many multiple incidences on the four-point cell.')
    sums=[[2-int(p in v or (p^1) in v)-sum(p in Y[j] for j in h) for p in range(k)] for v,h in zip(Y,H)]
    V=[[(k-2)*int(i==j)+2-int(j in H[i])-len(H[i]&H[j])-len(set(x)&set(y)) for j,y in enumerate(Y)] for i,x in enumerate(Y)]
    options=[profiles(k,Z,s,t) for s,t in zip(sums,b)]
    if any(not v for v in options):raise ValueError('No compatible endpoint profiles.')
    T=[[int(i in z) for i in range(k)] for z in Z]
    TT=list(zip(*T)); right=mm(inverse(mm(TT,T)),TT); raw=mm(sums,right)
    den=lcm(*(v.denominator for row in raw for v in row))
    B=[[int(z*den) for z in row] for row in raw]
    proj=mm(B,list(zip(*B)))
    G=[[den**2*v-proj[i][j] for j,v in enumerate(row)] for i,row in enumerate(V)]
    I=independent(G,sorted(range(n),key=lambda i:len(options[i])))
    if len(I)>len(Z)-k:raise ValueError('Centered rank too high.')
    coeff=mm([[g[j] for j in I] for g in G],inverse([[G[i][j] for j in I] for i in I])) if I else [[] for g in G]
    return dict(k=k,q=q,Y=Y,Z=Z,V=V,b=b,opts=options,I=I,B=B,den=den,coeff=coeff,edges=cell_edges)

def restore(h,anchors):
    den=h['den'];B=h['B'];I=h['I'];m=len(h['Z']);coeff=h['coeff']
    bases=[[den*((row>>p)&1)-B[i][p] for p in range(m)] for i,row in zip(I,anchors)]
    cols=list(zip(*bases)) if bases else [()]*m
    out=[]
    for i,co in enumerate(coeff):
        row=[sum(a*b for a,b in zip(co,col))+v for col,v in zip(cols,B[i])]
        if any(v not in (0,den) for v in row):raise ValueError('Forced coordinates are not binary.')
        w=mask(j for j,v in enumerate(row) if v)
        if w not in h['opts'][i]:raise ValueError('Forced profile violates endpoint quotas.')
        out.append(w)
    if any((a&b).bit_count()!=h['V'][i][j] for i,a in enumerate(out) for j,b in enumerate(out)):raise ValueError('Gram mismatch.')
    return out

def staropts(h,H,W):
    k,q,Y,Z=h['k'],h['q'],h['Y'],h['Z'];ZIX={z:i for i,z in enumerate(Z)}
    S=sorted((p,t) for p in range(q) for t in [q,q+1]); m=len(S)
    cut=[{i for i,w in enumerate(W) if (w>>ZIX[z])&1} for z in S]
    near=[[{p for p in range(q+2) if w>>ZIX[p,q+t]&1} for t in (2,3)] for w in W]
    allowed=[]
    for i,z in enumerate(S):
        local=[]
        for a in [None]+[j for j,w in enumerate(S) if w[1]==z[1] and j!=i]:
            for b in [None]+[j for j,w in enumerate(S) if w[1]!=z[1]]:
                P=frozenset(j for j in (a,b) if j is not None)
                if len(cut[i])+len(P)!=k-6:continue
                Dlabels=[Y[t] for t in cut[i]]+[S[j] for j in P]
                c=[2-int(p in z or (p^1) in z)-sum(p in e for e in Dlabels) for p in range(q+2)]
                if any(v not in (0,1,2) for v in c) or sum(c)!=4:continue
                once={j for j,a in enumerate(c) if a==1};both={j for j,a in enumerate(c) if a==2}
                need=[2-int(x in cut[i])-len(set(y)&set(z))-len(H[x]&cut[i])-sum(x in cut[t] for t in P) for x,y in enumerate(Y)]
                if any(v not in range(5) for v in need): continue
                for av in combinations(once,2-len(both)):
                    A=set(av)|both;B=(once-set(av))|both
                    if all(len(A&u)+len(B&v)==d for (u,v),d in zip(near,need)):local.append((P,A,B))
        allowed.append(local)
    return S,cut,allowed

def complete(h,H,W,linear):
    S,cut,opts=staropts(h,H,W)
    choices=[{v[0] for v in oo} for oo in opts]
    if any(not C for C in choices):return None
    k=h['k'];Y=h['Y'];tags=pairs(k-2);ix={z:i for i,z in enumerate(tags)}; n=len(S)
    def search(fix,dom):
        if len(fix)==n:
            F=[set() for tag in tags]
            def edge(a,b):
                i,j=ix[a],ix[b];F[i].add(j);F[j].add(i)
            for x,neigh in enumerate(H):
                for y in neigh:edge(Y[x],Y[y])
            for i,v in enumerate(S):
                for x in cut[i]:edge(v,Y[x])
                for j in dom[i][0]:edge(v,S[j])
            try:return linear[3](k,F)
            except (ValueError,StopIteration):return None
        i=min((i for i in range(n) if i not in fix),key=lambda t:len(dom[t]))
        for a in dom[i]:
            nextdom=[[(a)] if j==i else [v for v in d if (j in a)==(i in v)] for j,d in enumerate(dom)]
            if any(not d for d in nextdom):continue
            solution=search(fix|{i},nextdom)
            if solution:return solution
        return None
    return search(set(),[list(v) for v in choices])

def run(k,H,linear):
    h=data(k,H,linear);I=h['I']
    def search(prefix):
        t=len(prefix)
        if t==len(I):
            try:W=restore(h,prefix)
            except ValueError:return None
            return complete(h,H,W,linear)
        i=I[t]
        for w in h['opts'][i]:
            if all((w&v).bit_count()==h['V'][i][j] for v,j in zip(prefix,I[:t])):
                ans=search(prefix+[w])
                if ans:return ans
        return None
    return search([])

if __name__=='__main__':
    import json
    if len(sys.argv)!=3:raise SystemExit('python3 forty.py candidate.json path/to/triangle-tiling/far')
    raw=json.loads(Path(sys.argv[1]).read_text());k=raw.get('valency',14)
    if k not in (14,22):raise ValueError('Supported valencies are 14 and 22.')
    H=[set() for x in layouts(k)[0]]
    for i,j in raw['edges']:
        if not (0<=i<len(H) and 0<=j<len(H) and i!=j) or j in H[i]:raise ValueError('Bad edge.')
        H[i].add(j);H[j].add(i)
    ans=run(k,H,use_far(sys.argv[2]))
    print(json.dumps(None if not ans else {'edges':[(i,j) for i,v in enumerate(ans) for j in v if i<j]}))
