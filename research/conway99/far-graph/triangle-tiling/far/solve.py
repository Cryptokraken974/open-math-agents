"""Recognize a labeled 60-vertex Conway far graph by deterministic sign propagation.
Input JSON: {"valency":14,"edges":[[v,w],...]}; far indices are the lexicographic
nonmate pairs on 0,...,11, with 2i,2i+1 mates. A successful run outputs a
directly verified 99-vertex graph. Python standard library only.
"""
from fractions import Fraction
from parity_lift import parity_lift
from functools import reduce
from itertools import combinations
from math import gcd
import json, sys


def dot(a,b): return sum(x*y for x,y in zip(a,b))
def trans(a): return list(zip(*a))
def mm(a,b): return [[dot(x,y) for y in trans(b)] for x in a]
def need(value,message):
    if not value: raise ValueError(message)

def independent(rows,order=None):
    basis={}
    out=[]
    for i in (range(len(rows)) if order is None else order):
        v=list(rows[i])
        for j,u in basis.items():
            if not v[j]: continue
            a,b=u[j],v[j]
            v=[a*x-b*y for x,y in zip(v,u)]
            g=reduce(gcd,v,0)
            if g>1:v=[x//g for x in v]
        j=next((j for j,vj in enumerate(v) if vj),None)
        if j is not None:
            basis[j]=v;out.append(i)
    return out

def inverse(M):
    m=len(M)
    out=[[Fraction(v) for v in row]+[Fraction(i==j) for j in range(m)] for i,row in enumerate(M)]
    for i in range(m):
        p=next((j for j in range(i,m) if out[j][i]),None)
        need(p is not None,'independent Gram anchors have singular overlap matrix')
        out[i],out[p]=out[p],out[i]
        a=out[i][i]
        out[i]=[v/a for v in out[i]]
        for j in range(m):
            if j!=i and out[j][i]:
                b=out[j][i]
                out[j]=[x-b*y for x,y in zip(out[j],out[i])]
    return [row[m:] for row in out]

def options(c):
    indices=[p for p,a in enumerate(c) if a==1]
    need(all(a in (0,1,2) for a in c) and sum(c)==4,'bad combined incidence')
    return [tuple((1 if p in pos else -1) if a==1 else 0 for p,a in enumerate(c))
            for pos in combinations(indices,len(indices)//2)]

def component_order(G,choices):
    remaining={i for i,row in enumerate(G) if any(row)}
    order=[]
    sizes=[]
    while remaining:
        todo={min(remaining,key=lambda i:(len(choices[i]),i))}
        component=[]
        while todo:
            i=min(todo,key=lambda j:(len(choices[j]),j))
            todo.remove(i)
            remaining.remove(i)
            component.append(i)
            todo.update(j for j in remaining if G[i][j])
        order.extend(component)
        sizes.append(len(component))
    return order,sizes

def initial(k,D):
    need(k in (14,22),'this completion checker covers valencies 14 and 22')
    d=k-2
    labels=[t for t in combinations(range(d),2) if t[1]!=(t[0]^1)]
    n=len(labels)
    need(len(D)==n and all(len(row)==k-6 and i not in row and
         all(0<=j<n and i in D[j] for j in row) for i,row in enumerate(D)),
         'far graph must be simple symmetric and regular')
    E=[[int(p in x) for p in range(d)] for x in labels]
    DE=[[sum(E[y][p] for y in D[i]) for p in range(d)] for i in range(n)]
    totals=mm(trans(E),DE)
    for p in range(d):
        coarse=[v+(k-8)*int(q in (p,p^1))-(2*k-14) for q,v in enumerate(totals[p])]
        need(all(v>=0 for v in coarse) and sum(coarse)==4 and coarse[p] in (0,2),
             'wrong aggregate counts between far label stars')
    C=[[2-int(p in x or (p^1) in x)-DE[i][p] for p in range(d)] for i,x in enumerate(labels)]
    choices=[options(c) for c in C]
    G=[[2*((k-2)*(i==j)+2-len(D[i]&D[j])-int(j in D[i])-dot(E[i],E[j]))-dot(C[i],C[j])
        for j in range(n)] for i in range(n)]
    need(all(G[i][i]==dot(choices[i][0],choices[i][0]) for i in range(n)),
         'signed norms disagree')
    order,component_sizes=component_order(G,choices)
    if k==14: need(len(component_sizes)<=2,"too many nonzero orthogonal Gram components")
    S=independent(G,order)
    need(len(S)==d-1,'signed Gram has the wrong rank')
    if S:
        coeff=mm([[g[j] for j in S] for g in G],inverse([[G[i][j] for j in S] for i in S]))
    else:
        coeff=[[] for g in G]
    return E,C,G,choices,S,coeff

def last_null(rows,width):
    """One rational null vector if and only if the matrix has nullity one."""
    pivots=independent(rows)
    if len(pivots)!=width-1: return None
    L=[[Fraction(v) for v in rows[i]] for i in pivots]
    active=[]
    r=0
    for j in range(width):
        p=next((i for i in range(r,len(L)) if L[i][j]),None)
        if p is None: continue
        L[r],L[p]=L[p],L[r]
        v=L[r][j];L[r]=[a/v for a in L[r]]
        for i in range(len(L)):
            if i!=r and L[i][j]:
                v=L[i][j];L[i]=[a-v*b for a,b in zip(L[i],L[r])]
        active.append(j);r+=1
    free,=set(range(width))-set(active)
    h=[Fraction(0) for _ in range(width)]
    h[free]=Fraction(1)
    for i,j in enumerate(active):h[j]=-L[i][free]
    return h

def column_solution(data):
    E,C,G,choices,S,coeff=data
    r=len(S);d=len(E[0])
    if r!=d-1: return None
    columns=[]
    gs=[[g[j] for j in S] for g in G]
    for p in range(d):
        h=last_null([row for row,c in zip(gs,C) if c[p]!=1],r)
        if h is None: return None
        col=[dot(row,h) for row in gs]
        v=next((x for x in col if x),None)
        need(v is not None,'invalid signed support line')
        col=[x/v for x in col]
        need(all(abs(x)==int(c[p]==1) for c,x in zip(C,col)),'invalid magnitudes on support line')
        columns.append([int(x) for x in col])
    Z=trans(columns)
    signs=last_null(Z,d)
    need(signs is not None and all(abs(x)==1 for x in signs),'no simultaneous balanced signs')
    return [tuple(a*int(b) for a,b in zip(Z[i],signs)) for i in S]

def propagation(k,data):
    E,C,G,choices,S,coeff=data
    n=len(C);d=k-2
    masks=[sum(1<<p for p,a in enumerate(row) if a==1) for row in C]
    Z=[[0 for _ in range(d)] for row in C]
    min_degrees=[]
    for p in range(d):
        support=[x for x in range(n) if (masks[x]>>p)&1]
        need(len(support) in (2*(k-4),2*(k-4)-2),'column has wrong support size')
        links={x:[] for x in support}
        for x,y in combinations(support,2):
            overlap=(masks[x]&masks[y]).bit_count()
            if abs(G[x][y])==overlap:
                relation=1 if G[x][y]>0 else -1
                links[x].append((y,relation));links[y].append((x,relation))
        min_degrees.append(min(len(q) for q in links.values()))
        for x in support:
            budget=8 if masks[x].bit_count()==4 else 2
            need(len(support)-1-len(links[x])<=budget,'too many unsaturated overlaps')
        todo=[support[0]];Z[support[0]][p]=1
        while todo:
            x=todo.pop()
            for y,relation in links[x]:
                sign=Z[x][p]*relation
                if Z[y][p]:
                    need(Z[y][p]==sign,'inconsistent saturated overlap signs')
                else:
                    Z[y][p]=sign;todo.append(y)
        need(all(Z[x][p] for x in support),'disconnected saturated overlap graph')
    e=last_null(Z,d)
    need(e is not None and all(abs(q)==1 for q in e),'no consistent balanced column signs')
    W=[[a*int(b) for a,b in zip(row,e)] for row in Z]
    return W,min_degrees

def complete_signs(k,D,data,anchors):
    E,C,G,choices,S,coeff=data
    n=len(D);d=k-2
    W=mm(coeff,anchors) if anchors else [tuple(0 for p in range(d)) for i in range(n)]
    return incidence_from_rows(k,D,data,W)

def incidence_from_rows(k,D,data,W):
    E,C,G,choices,S,coeff=data
    n=len(D);d=k-2
    need(all(tuple(w) in opts for w,opts in zip(W,choices)),'forced row violates support or balance')
    W=[[int(x) for x in w] for w in W]
    need(all(dot(W[i],W[j])==G[i][j] for i in range(n) for j in range(i+1)),'bad full Gram')
    A=[[(x+y)//2 for x,y in zip(c,w)] for c,w in zip(C,W)]
    B=[[(x-y)//2 for x,y in zip(c,w)] for c,w in zip(C,W)]
    T=[u+a+b for u,a,b in zip(E,A,B)]
    need(all(sum(rr)==k-4 for rr in trans(T)),'wrong near fiber row weight')
    return T

def near_and_full(k,D,T):
    """Near adjacency is uniquely determined on image(B), color contrasts, and the rest."""
    n=len(D); d=k-2; m=3*d
    B=trans(T)
    P=independent(T)
    Q=[list(T[i]) for i in P]
    C=[[2-T[i][j]-sum(T[v][j] for v in D[i]) for j in range(m)] for i in P]
    # E Q+ = (C_P - 3Q) (Q^t Q)^-1 Q^t, with Q transposed in our row storage
    temp=mm(trans([[x-3*y for x,y in zip(c,q)] for c,q in zip(C,Q)]),inverse(mm(Q,trans(Q))))
    N=mm(temp,Q)
    N=[[a+3*int(i==j)-Fraction(3*int(i//d==j//d)-1,d) for j,a in enumerate(row)] for i,row in enumerate(N)]
    return assemble(k,D,T,N)

def near_by_counts(k,D,T):
    """The three near internal matchings and their remaining crossing use pair counts only."""
    d=k-2
    columns=trans(T)
    N=[[0 for j in range(3*d)] for i in range(3*d)]
    def link(i,j): N[i][j]=N[j][i]=1
    for p in range(d):
        link(p,p^1);link(p,d+p);link(p,2*d+p)
    for off in (d,2*d):
        for p,q in combinations(range(d),2):
            bit=1-dot(columns[off+p],columns[off+q])
            need(bit in (0,1),'nonbinary near matching')
            if bit: link(off+p,off+q)
        need(all(sum(N[off+p][off:off+d])==1 for p in range(d)),'near fiber lacks a perfect matching')
    for p in range(d):
        for q in range(d):
            bit=2-(p==q)-(q==(p^1))-N[d+p][d+q]-dot(columns[p],columns[d+q])
            need(bit in (0,1),'nonbinary crossing near edge')
            if bit:link(d+q,2*d+p)
    return assemble(k,D,T,N)

def assemble(k,D,T,N):
    n=len(D);d=k-2;m=3*d
    graph=[set() for _ in range(3+m+n)]
    def edge(i,j):
        graph[i].add(j);graph[j].add(i)
    for i,j in combinations(range(3),2):edge(i,j)
    for i in range(m):
        edge(i//d,3+i)
        need(all(v in (0,1) and (i!=j or not v) for j,v in enumerate(N[i])),'near adjacency is not simple binary')
    need(all(N[i][j]==N[j][i] for i in range(m) for j in range(i)),'near asymmetry')
    for i,j in combinations(range(m),2):
        if N[i][j]:edge(3+i,3+j)
    for i,row in enumerate(T):
        for j,v in enumerate(row):
            if v: edge(3+m+i,3+j)
        for y in D[i]:
            if i<y:edge(3+m+i,3+m+y)
    need(all(len(r)==k for r in graph),'wrong full degree')
    need(all(len(graph[i]&graph[j])==2-int(j in graph[i]) for i,j in combinations(range(len(graph)),2)),
         'full common-neighbor check failed')
    return graph

def solve(k,D):
    data=initial(k,D)
    W,degrees=propagation(k,data)
    return near_by_counts(k,D,incidence_from_rows(k,D,data,W))

if __name__=='__main__':
    with open(sys.argv[1]) as f: x=json.load(f)
    k=x['valency']; n=(k-2)*(k-4)//2; D=[set() for _ in range(n)]
    for i,j in x['edges']: D[i].add(j);D[j].add(i)
    try: A=solve(k,D)
    except ValueError: A=None
    if A is None: print('No completion for this fixed labeling and far graph')
    else: print(json.dumps({'valency':k,'edges':[(i,j) for i,r in enumerate(A) for j in sorted(r) if i<j]}))
