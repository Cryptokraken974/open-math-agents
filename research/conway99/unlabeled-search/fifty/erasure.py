"""An exact residual Gram for a labeled 50-vertex candidate. Python standard library."""
from fractions import Fraction as Q
from itertools import combinations
from math import lcm
from functools import reduce
from math import gcd

def tr(A):return list(zip(*A))
def dot(u,v):return sum(x*y for x,y in zip(u,v))
def mm(A,B):
    C=tr(B)
    return [[dot(x,y) for y in C] for x in A]

def inv(A):
    n=len(A);R=[[Q(v) for v in row]+[Q(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        p=next(i for i in range(j,n) if R[i][j])
        R[p],R[j]=R[j],R[p]
        lead=R[j][j]; R[j]=[v/lead for v in R[j]]
        for i in range(n):
            if i!=j and R[i][j]:
                a=R[i][j];R[i]=[x-a*y for x,y in zip(R[i],R[j])]
    return [r[n:] for r in R]

def basis(A,order):
    B={};I=[]
    for j in order:
        v=list(A[j])
        for p,row in B.items():
            if v[p]:
                a,b=row[p],v[p];v=[a*x-b*y for x,y in zip(v,row)]
                g=reduce(gcd,v,0)
                if g>1:v=[q//g for q in v]
        p=next((i for i,x in enumerate(v) if x),None)
        if p is not None: B[p]=v;I.append(j)
    return I

def row_choices(count,d):
    """Enumerate all three-fiber binary splittings of one row."""
    l=len(count); spots=[(p, v) for p,v in enumerate(count) if v]
    choices=[]; colors=[0]*(3*l-2); totals=[0,0,0]; goal=[2,2,d]
    def visit(i):
        if i==len(spots):
            if totals==goal:choices.append(tuple(colors))
            return
        p,v=spots[i]; possible=tuple(range(3 if p>=2 else 2))
        for assignment in combinations(possible,v):
            if any(totals[a]>=goal[a] for a in assignment): continue
            for a in assignment: colors[a*l+p-(2 if a==2 else 0)]=1;totals[a]+=1
            visit(i+1)
            for a in assignment: colors[a*l+p-(2 if a==2 else 0)]=0;totals[a]-=1
    if all(0<=v<=2 for v in count):visit(0)
    return choices

def data(k,D):
    l=k-2;f=[(i,j) for i,j in combinations(range(l),2) if i!=0 and j!=(i^1)]
    n=len(f); assert len(D)==n
    for x,row in enumerate(D):
        if x in row or any(not 0<=y<n or x not in D[y] for y in row):raise ValueError('not simple symmetric')
    delta=[k-6-len(row) for row in D]
    if any(v not in (0,1,2) for v in delta):raise ValueError('impossible cut degree')
    E=[[int(p in e) for p in range(l)] for e in f]
    C=[[2-int(p in e or (p^1) in e)-sum(E[y][p] for y in D[i])-int(p==0)*delta[i]
        for p in range(l)] for i,e in enumerate(f)]
    opts=[row_choices(c,d) for c,d in zip(C,delta)]
    if any(not opt for opt in opts):raise ValueError('no row splitting')
    labels=[(0,p) for p in range(l)]+[(1,p) for p in range(l)]+[(2,p) for p in range(2,l)]
    F=[[int(q==p) for q in range(l)]+[int(a==0),int(a==1)] for a,p in labels]
    K=[r+[2,2] for r in C]; FI=mm(inv(mm(tr(F),F)),tr(F))
    base=mm(K,FI)
    # Represent every residual by denom * residual to retain exact integer arithmetic.
    den=lcm(*(v.denominator for row in base for v in row))
    B=[[int(v*den) for v in row] for row in base]
    V=[[((k-2)*int(i==j)+2-int(j in D[i])-len(D[i]&D[j])-dot(E[i],E[j]))
        for j in range(n)] for i in range(n)]
    G=[[den**2*V[i][j]-dot(B[i],B[j]) for j in range(n)] for i in range(n)]
    I=basis(G,sorted(range(n),key=lambda i:len(opts[i])))
    if len(I)>2*l-4:raise ValueError('rank too high')
    coeff=mm([[g[i] for i in I] for g in G],inv([[G[i][j] for j in I] for i in I])) if I else [[] for g in G]
    return dict(k=k,f=f,delta=delta,G=G,B=B,den=den,opts=opts,I=I,coeff=coeff,V=V,ngrp=K)

def recover(h,anchors):
    B,den,I=h['B'],h['den'],h['I']
    R=[[den*v-b for v,b in zip(row,B[i])] for i,row in zip(I,anchors)]
    S=mm(h['coeff'],R) if R else [[0]*len(b) for b in B]
    L=[[Q(v+b,den) for v,b in zip(row,base)] for row,base in zip(S,B)]
    if any(tuple(r) not in opt for r,opt in zip(L,h['opts'])):raise ValueError('forced row invalid')
    L=[[int(v) for v in row] for row in L]
    if mm(L,tr(L))!=h['V']:raise ValueError('Gram mismatch')
    return L

def hidden_options(D,h,L):
    l=h['k']-2; Y=h['f'];Z=[(0,q) for q in range(2,l)]
    cols=tr(L);cuts=[{i for i,v in enumerate(col) if v} for col in cols[2*l:]]
    sizes=[h['k']-6-len(col) for col in cuts]
    if any(v not in (0,1) for v in sizes):raise ValueError('impossible hidden matching degree')
    allopts=[]
    for i,e in enumerate(Z):
        opts=[]
        partners=[j for j in range(len(Z)) if sizes[j]==1 and j!=i] if sizes[i] else [None]
        for j in partners:
            row=[Y[v] for v in cuts[i]]+([Z[j]] if j is not None else [])
            c=[2-int(q in e or (q^1) in e)-sum(q in v for v in row) for q in range(l)]
            if any(v not in (0,1,2) for v in c) or sum(c)!=4:continue
            ones=[q for q in range(l) if c[q]==1];both={q for q in range(l) if c[q]==2}
            for plus in combinations(ones,len(ones)//2):
                a=both|set(plus);b=both|(set(ones)-set(plus))
                if len(a)!=2 or len(b)!=2:continue
                def far_eq(x):
                    return (int(x in cuts[i])+len(D[x]&cuts[i])+int(j is not None and x in cuts[j])
                            +len(set(Y[x])&set(e))+sum(L[x][p] for p in a)+sum(L[x][l+p] for p in b))
                if all(far_eq(x)==2 for x in range(len(Y))):opts.append((j,a,b))
        allopts.append(opts)
    return cuts,allopts

def triangle_invariants(k,D,tags):
    """Tests scalar restrictions; E is the set of unremoved endpoint labels."""
    l=k-2
    triangles=sum(len(D[i]&D[j]) for i,r in enumerate(D) for j in r if i<j)//3
    same=sum(bool(set(x)&set(tags[j])) for i,x in enumerate(tags) for j in D[i] if i<j)
    # Every near vertex has k−4 far neighbors. Within a label star this leaves
    # (k−4)/2 edges if the crossing fixes p, one fewer otherwise.
    fixed=same-l*(k-6)//2
    # For valency k, a far x has t_x + (k−12)/2 far triangles.
    expected=(len(tags)*(k-12)//2 + 3*l-3*fixed)//3
    assert expected==triangles
    return dict(triangles=triangles,shared_label_edges=same,fixed_crossings=fixed)

def nullspace(A,n):
    C=[[Q(v) for v in row] for row in A];piv=[];s=0
    for j in range(n):
        t=next((t for t in range(s,len(C)) if C[t][j]),None)
        if t is None:continue
        C[s],C[t]=C[t],C[s];v=C[s][j];C[s]=[x/v for x in C[s]]
        for t in range(len(C)):
            if t!=s and C[t][j]:
                v=C[t][j];C[t]=[x-v*y for x,y in zip(C[t],C[s])]
        piv.append(j);s+=1
    out=[]
    for q in sorted(set(range(n))-set(piv)):
        v=[Q(0)]*n;v[q]=Q(1)
        for s,j in enumerate(piv):v[j]=-C[s][q]
        out.append(v)
    return out

def recover_column_sets(h):
    """Conditional factorization into unordered near/far columns, from the induced graph alone."""
    k=h['k'];l=k-2;V=h['V'];B=h['ngrp']
    I=basis(V,range(len(V)));R=[[row[i] for i in I] for row in V]
    groups=[];dims=[]
    for p in range(l):
        subset=[i for i,b in enumerate(B) if not b[p]]
        N=nullspace([R[i] for i in subset],len(I))
        dims.append(len(N))
        if len(N)!=(2 if p<2 else 3):groups.append(None);continue
        M=mm(R,tr(N))
        den=lcm(*(a.denominator for row in M for a in row))
        J=basis([[int(den*a) for a in row] for row in M],range(len(M)))
        P=mm(M,inv([M[i] for i in J]));vec=[]
        for code in range(1,1<<len(N)):
            u=[sum(a for j,a in enumerate(row) if code>>j&1) for row in P]
            if all(x in (0,1) for x in u):vec.append(frozenset(i for i,v in enumerate(u) if v))
        minimal=[v for v in vec if not any(w<v for w in vec)]
        if len(minimal)!=len(N):raise ValueError('wrong minimal supports')
        if any(sum(i in v for v in minimal)!=b[p] for i,b in enumerate(B)):raise ValueError('wrong totals')
        groups.append(minimal)
    return dims,groups

def certified_completion(k,D,h,L,full_solver):
    """Use mixed far-pair checks to prune the ≤ 9!! possible hidden matchings (degree 14)."""
    S,dom=hidden_options(D,h,L)
    if any(not r for r in dom):return None
    partners=[set(item[0] for item in r) for r in dom]
    avail={i for i,v in enumerate(partners) if None not in v}
    if len(avail)%2:return None
    f=h['f'];U=sorted(f+[(0,q) for q in range(2,k-2)]);ix={e:i for i,e in enumerate(U)}
    ixY=[ix[x] for x in f];ixZ=[ix[0,q] for q in range(2,k-2)]
    DD=[set() for e in U]
    for x,r in enumerate(D):
        for y in r: DD[ixY[x]].add(ixY[y])
    for j,cut in enumerate(S):
        for x in cut:DD[ixZ[j]].add(ixY[x]);DD[ixY[x]].add(ixZ[j])
    def go(rem):
        if not rem:
            try:return full_solver(k,DD)
            except ValueError:return None
        j=min(rem,key=lambda v:len(partners[v]&rem))
        for q in partners[j]&rem:
            if j not in partners[q]:continue
            JJ,QQ=ixZ[j],ixZ[q];DD[JJ].add(QQ);DD[QQ].add(JJ)
            ans=go(rem-{j,q}); DD[JJ].remove(QQ);DD[QQ].remove(JJ)
            if ans is not None:return ans
        return None
    return go(avail)

def solve(k,D,full_solver):
    h=data(k,D)
    def visit(rows):
        t=len(rows);I=h['I'];V=h['V']
        if t==len(I):
            try:L=recover(h,rows)
            except ValueError:return None
            return certified_completion(k,D,h,L,full_solver)
        j=I[t]
        for w in h['opts'][j]:
            if all(dot(w,v)==V[j][i] for i,v in zip(I[:t],rows)):
                ans=visit(rows+[w])
                if ans is not None:return ans
        return None
    return visit([])
