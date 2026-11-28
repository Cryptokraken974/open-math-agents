"""Unlabeled Conway residual-basis tests with integer fraction-free elimination."""
from itertools import combinations
from pathlib import Path
import sys,json

def params(k):
    # far nonedge, near-far nonedge, near-near different-color nonedge,
    # same-color deduction, scaled adjacency difference, far and near squared norms
    return {14:(1,2,1,3,12,37,34),22:(4,6,3,12,60,244,231)}[k]

def metric(k,B,profiles):
    """Return the unique rational Gram numerator/denominator on exterior support profiles."""
    f,m,c,u,s,ff,mm=params(k)
    n=len(B); t=len(profiles); N=n+t
    X=[[ff if i==j else f-s*(j in B[i]) for j in range(n)] for i in range(n)]
    Y=[[m-s*(j in S) if near else f-s*(j in S) for j in range(n)] for near,S in profiles]
    T=[row+[y[i] for y in Y] for i,row in enumerate(X)]+[y+[0]*t for y in Y]
    prev=1
    for i in range(n):
        a=T[i][i]
        if a<=0:raise ValueError('basis must be positive definite')
        for j in range(i+1,N):
            b=T[j][i]
            for l in range(j,N):
                T[j][l]=(a*T[j][l]-b*T[i][l])//prev
                T[l][j]=T[j][l]
        prev=a
    G=[[-T[n+i][n+j] for j in range(t)] for i in range(t)]
    return G,prev

def decoder(k,B,profiles):
    """Given the basis adjacencies of each missing point and its near/far type, recover every other edge and all colors."""
    f,m,c,u,s,ff,mm=params(k)
    n=len(B);z=len(profiles);G,den=metric(k,B,profiles)
    graph=[set(row) for row in B]+[set() for _ in range(z+3)];near={i for i,(b,_) in enumerate(profiles) if b}
    def edge(i,j):graph[i].add(j);graph[j].add(i)
    same={i:{i} for i in near}
    for i,(t,S) in enumerate(profiles):
        if G[i][i]!=den*(mm if t else ff):raise ValueError('support norm')
        for j in S:edge(n+i,j)
        for j,(v,_) in enumerate(profiles[:i]):
            w=G[i][j]
            if t and v:
                base=c
                if w in [den*(c-u),den*(c-u-s)]:
                    base-=u;same[i].add(j);same[j].add(i)
            else:base=m if (t or v) else f
            if w==den*(base-s):edge(n+i,n+j)
            elif w!=den*base:raise ValueError('nonintegral or incorrect pair')
    colors=sorted({tuple(sorted(a)) for a in same.values()})
    if len(colors)!=3 or any(len(a)!=k-2 for a in colors) or sum(map(len,colors))!=len(set().union(*map(set,colors))):
        raise ValueError('invalid color classes')
    for i,cl in enumerate(colors):
        for j in cl:edge(n+z+i,n+j)
    for i,j in combinations(range(n+z,n+z+3),2):edge(i,j)
    if len(graph)!=(k*k+2)//2 or any(len(row)!=k for row in graph) or any(len(graph[i]&graph[j])!=2-int(j in graph[i]) for i,j in combinations(range(len(graph)),2)):
        raise ValueError('final parameter check')
    return graph,colors

def basis_ix(matrix,order,p=1009):
    # For a PSD matrix, independent rows specify a nonsingular principal submatrix.
    piv={};selected=[]
    for i in order:
        x=[int(v)%p for v in matrix[i]]
        for j,u in sorted(piv.items()):
            if x[j]:
                a=x[j];x=[(v-a*b)%p for v,b in zip(x,u)]
        j=next((z for z,e in enumerate(x) if e),None)
        if j is not None:
            inv=pow(x[j],-1,p);piv[j]=[v*inv%p for v in x];selected.append(i)
    return selected

def determinant_star():
    for a in range(1,5):
        B=[set() for _ in range(9)]
        for j in range(8):B[8].add(j);B[j].add(8)
        for j in range(a):B[2*j].add(2*j+1);B[2*j+1].add(2*j)
        print('star with',a,'matched leaf pairs: determinant',metric(14,B,[])[1])

if __name__=='__main__':
    if len(sys.argv)==1:determinant_star()
    else:
        inp=json.loads(Path(sys.argv[1]).read_text());k=inp['k'];n=inp['n'];B=[set() for _ in range(n)]
        for i,j in inp['basis_edges']:B[i].add(j);B[j].add(i)
        A,c=decoder(k,B,[(b,set(x)) for b,x in inp['profiles']])
        print('Certified parameters:',len(A),k,'pair counts:',len(A)*(len(A)-1)//2)
