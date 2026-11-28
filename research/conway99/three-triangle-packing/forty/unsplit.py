"""Recover unordered support columns from a range bound over F_101."""
from itertools import combinations
from collections import Counter
def eliminate(M,n,p):
    a=[[v%p for v in row] for row in M];cols=[];i=0
    for c in range(n):
        j=next((v for v in range(i,len(a)) if a[v][c]),None)
        if j is None:continue
        a[i],a[j]=a[j],a[i];u=pow(a[i][c],-1,p);a[i]=[(v*u)%p for v in a[i]]
        for j in range(len(a)):
            if j!=i and a[j][c]:u=a[j][c];a[j]=[(x-u*y)%p for x,y in zip(a[j],a[i])]
        cols.append(c);i+=1
        if i==len(a):break
    return a[:i],cols
def kernel(M,n,p):
    a,cols=eliminate(M,n,p);out=[]
    for free in sorted(set(range(n))-set(cols)):
        w=[0]*n;w[free]=1
        for i,j in enumerate(cols):w[j]=-a[i][free]%p
        out.append(w)
    return out
def support_groups(h,H,linear):
    k,q=h['k'],h['q'];Y,V=h['Y'],h['V'];p=101
    rank=len(linear[0](V));_,cols=eliminate(V,len(V[0]),p)
    if len(cols)!=rank:raise ValueError('Bad prime for range reduction.')
    R=[[row[c] for c in cols] for row in V]
    g=[[2-int(s in v or (s^1) in v)-sum(s in Y[j] for j in row) for s in range(q)]+[bi] for v,row,bi in zip(Y,H,h['b'])]
    supports=[];dims=[]
    for s in range(q+1):
        N=kernel([r for r,row in zip(R,g) if not row[s]],rank,p);d=len(N);dims.append(d)
        if d>12:supports.append([]);continue
        T=[[sum(v*b for v,b in zip(r,a))%p for a in N] for r in R]
        _,I=eliminate(list(zip(*T)),len(T),p)
        G,_=eliminate([T[j]+[int(j==v) for v in I] for j in I],d,p)
        inv=[r[d:] for r in G]
        L=[[sum(a*b for a,b in zip(t,c))%p for c in zip(*inv)] for t in T]
        feasible=[]
        for code in range(1,1<<d):
            bits=[j for j in range(d) if (code>>j)&1]
            v=[sum(r[j] for j in bits)%p for r in L]
            if all(t in (0,1) for t in v):feasible.append(frozenset(i for i,t in enumerate(v) if t))
        mins=[v for v in feasible if not any(u<v for u in feasible)]
        supports.append(mins)
    return dims,supports,g
def unsigned(h,H,linear):
    dims,groups,g=support_groups(h,H,linear);q=h['q'];m=len(H);p=101
    choices=[[list(cs) for cs in combinations(group,4) if all(sum(x in c for c in cs)==row[s] for x,row in enumerate(g))] for s,group in enumerate(groups[:q])]
    print('Unsigned four-column options',Counter(map(len,choices)),flush=True)
    if any(len(v) not in (1,2) for v in choices):return []
    unknown=[j for j,c in enumerate(choices) if len(c)==2]
    masks=[[[sum(1<<b for b,c in enumerate(cs) if i in c) for i in range(m)] for cs in obj] for obj in choices]
    eq=[]
    for x,y in combinations(range(m),2):
        if h['b'][x] and h['b'][y]:continue
        v=[(obj[0][x]&obj[0][y]).bit_count() for obj in masks]
        w=[(masks[j][1][x]&masks[j][1][y]).bit_count()-v[j] for j in unknown]
        rhs=h['V'][x][y]-sum(v)
        if any(w) or rhs:eq.append(w+[rhs])
    a,cols=eliminate(eq,len(unknown),p)
    free=set(range(len(unknown)))-set(cols)
    print('Unsigned binary choices',len(unknown),'linear rank',len(cols),'free',len(free),flush=True)
    if len(free)>20:return []
    out=[]
    for f in range(1<<len(free)):
        u=[0]*len(unknown)
        for i,j in enumerate(sorted(free)):u[j]=(f>>i)&1
        for row,j in zip(a,cols):u[j]=(row[-1]-sum(u[t]*row[t] for t in free))%p
        if any(v>1 for v in u):continue
        get={j:v for j,v in zip(unknown,u)}
        sets=[c[get.get(j,0)] for j,c in enumerate(choices)]
        ms=[mask_[get.get(j,0)] for j,mask_ in enumerate(masks)]
        R=[[h['V'][x][y]-sum((rr[x]&rr[y]).bit_count() for rr in ms) for y in range(m)] for x in range(m)]
        if max(h['b'])>1:continue
        cells={frozenset(j for j,v in enumerate(row) if v) for row in R if any(row)}
        if len(cells)!=4:continue
        if any(sum(x in c and y in c for c in cells)!=R[x][y] for x in range(m) for y in range(m)):continue
        out.append((sets,sorted(cells,key=sorted)))
    return out
def color(h,sets,cells):
    """Assign one of four deleted labels to each group column and verify all endpoint counts."""
    q=h['q'];n=len(h['Y']);Z=h['Z'];p=101
    columns=[v for group in sets for v in group]
    # Fix one cell as the edge 02. Which one of the other three is opposite?
    # The interchange of rows, columns and endpoints identifies every other naming.
    mat=[[int(x in v) for v in columns] for x in range(n)]
    mat.extend([[int(j//4==s) for j in range(4*q)] for s in range(q)])
    eqsets=list(combinations(range(4),2));rhs=[[2-int(i in cells[a])-int(i in cells[b]) for a,b in eqsets] for i in range(n)]
    rhs.extend([[1]*6 for _ in range(q)])
    a,cols=eliminate([r+s for r,s in zip(mat,rhs)],4*q,p)
    free=sorted(set(range(4*q))-set(cols))
    print('Four-color assignment linear nullity',len(free),flush=True)
    if len(free)>20:return
    opts=[[] for k in range(6)]
    for f in range(1<<len(free)):
        u=[0]*(4*q)
        for i,j in enumerate(free):u[j]=f>>i&1
        d=[sum(u[t]*row[t] for t in free) for row in a]
        for l in range(6):
            for row,j,s in zip(a,cols,d):u[j]=(row[4*q+l]-s)%p
            if any(v>1 for v in u):continue
            if any(sum(row[j] for j,v in enumerate(u) if v)!=t[l] for row,t in zip(mat,rhs)):continue
            opts[l].append(frozenset(j for j,b in enumerate(u) if b))
    print('Solutions for six candidate deleted-axis endpoints',list(map(len,opts)),flush=True)
    ix={z:i for i,z in enumerate(Z)}
    for opposite in [1,2,3]:
        adj=[j for j in range(1,4) if j!=opposite]
        aa,bb=adj
        cp=[(0,aa),(bb,opposite),(0,bb),(aa,opposite)]
        cz=[(0,2) if t==0 else (1,3) if t==opposite else (0,3) if t==aa else (1,2) for t in range(4)]
        lists=[opts[eqsets.index(tuple(sorted(pair)))] for pair in cp]
        def extend(t,used,selected):
            if t<4:
                for v in lists[t]:
                    if not v&used:yield from extend(t+1,used|v,selected+[v])
                return
            W=[0]*n
            for u,v in enumerate(selected):
                for j in v:
                    bit=1<<ix[j//4,q+u]
                    for y in columns[j]:W[y]|=bit
            for c,(u,v) in zip(cells,cz):
                bit=1<<ix[q+u,q+v]
                for y in c:W[y]|=bit
            yield W
        yield from extend(0,set(),[])
