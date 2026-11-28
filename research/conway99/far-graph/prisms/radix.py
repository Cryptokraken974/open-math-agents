"""Integer tests of the triangle-incidence radix-three reconstruction."""
from itertools import combinations, permutations, product, chain
from random import Random
from ternary import ternary_graph

def inverse(p):
    q=[None]*len(p)
    for i,j in enumerate(p):
        q[j]=i
    return q

def table(n):
    return [[0]*n for _ in range(n)]

def checked(L):
    # Mate pairs in these labels are 2*i, 2*i+1.
    n=len(L); h=n//2
    totals=[[sum(L[x][y] for x in (2*i,2*i+1) for y in (2*j,2*j+1))
             for j in range(h)] for i in range(h)]
    m=[[v//3 for v in row] for row in totals]; r=[[v%3 for v in row] for row in totals]
    k=[[L[i][j]-m[i//2][j//2] for j in range(n)] for i in range(n)]
    for matrix in [m,r]:
        assert all(sum(row)==2 and all(0<=x<=2 for x in row)
                   for row in [*matrix,*zip(*matrix)])
    for row in [*k,*zip(*k)]:
        assert sorted(v for v in row if v) in ([],[-1,1])
    return m,r,k

def projected(p):
    n=len(p)//2; m=table(n)
    for i,j in enumerate(p): m[i//2][j//2]+=1
    return m

def six_bit(m1,m2,r):
    h=len(r); choices=[]
    for v in range(h):
        aa=[i for i in range(h) for _ in range(m1[i][v])]
        bb=[i for i in range(h) for _ in range(m2[v][i])]
        choices.append(sorted({tuple(zip(aa,bb)),tuple(zip(aa,bb[::-1]))}))
    def solve(i):
        if i==h: return True
        for route in choices[i]:
            for a,b in route: r[a][b]-=1
            if all(r[a][b]>=0 for a,b in route) and solve(i+1): return True
            for a,b in route: r[a][b]+=1
        return False
    return solve(0)

def test_near(P,B=None):
    n=len(P[0,1]); projection={}; residual={}; nnz=0
    for a,b in permutations(range(3),2):
        c=3-a-b; p=P[a,b]; u=[P[c,b][i] for i in P[a,c]]
        expected=table(n)
        for i,j in enumerate(p):
            for x,y in [(i,j),(i^1,j),(i,j^1),(i,u[i])]: expected[x][y]+=1
        L=expected if B is None else [[2-(x&y).bit_count() for y in B[b]] for x in B[a]]
        assert L==expected
        m,r,k=checked(L)
        assert m==projected(p) and r==projected(u)
        assert all(k[i][j]==int(u[i]==j)-int((p[i^1]^1)==j)
                   for i in range(n) for j in range(n))
        projection[a,b]=m; residual[a,b]=r; nnz+=sum(any(row) for row in k)
    for a,b in permutations(range(3),2):
        c=3-a-b
        assert six_bit(projection[a,c],projection[c,b],[row[:] for row in residual[a,b]])
    # True connected components; compare to complete prism decomposition.
    todo={(a,i) for a in range(3) for i in range(n)}; sizes=[]
    while todo:
        start=todo.pop(); queue=[start]; size=0
        while queue:
            a,i=queue.pop();size+=1
            for u in [(a,i^1)]+[(b,P[a,b][i]) for b in range(3) if b!=a]:
                if u in todo: todo.remove(u);queue.append(u)
        sizes.append(size)
    triangles=sum(P[1,2][P[0,1][i]]==P[0,2][i] for i in range(n))
    assert (nnz==0)==(set(sizes)=={6} and triangles==n)
    return nnz,sorted(sizes)

def control243():
    G=ternary_graph()
    assert all(row.bit_count()==22 for row in G)
    assert all((G[i]&G[j]).bit_count()==2-((G[i]>>j)&1) for i,j in combinations(range(len(G)),2))
    keys=set()
    for u in range(len(G)):
        for v in [j for j in range(u+1,len(G)) if G[u]>>j&1]:
            xyz=G[u]&G[v];w=xyz.bit_length()-1
            t=tuple(sorted((u,v,w)))
            if t in keys: continue
            keys.add(t)
            if len(keys) not in (1,135,349,891): continue
            fibers=[]
            for x in t:
                g={v for v in range(len(G)) if v not in t and G[x]>>v&1}
                row=[]
                while g:
                    i=min(g);g.remove(i);j=next(v for v in g if G[i]>>v&1);g.remove(j);row.extend((i,j))
                fibers.append(row)
            fs=sorted(set(range(len(G)))-set(t)-set(chain(*fibers)))
            B=[[sum(((G[v]>>f)&1)<<j for j,f in enumerate(fs)) for v in group] for group in fibers]
            P={(a,b):[next(i for i,y in enumerate(fibers[b]) if G[x]>>y&1) for x in fibers[a]]
               for a,b in permutations(range(3),2)}
            print('243 control',t,test_near(P,B))

if __name__=='__main__':
    R=Random(5430); n=12; counts={}
    for trial in range(200):
        P={}
        for a,b in combinations(range(3),2):
            p=list(range(n)); R.shuffle(p);P[a,b]=p;P[b,a]=inverse(p)
        nnz,sizes=test_near(P)
        counts[nnz]=counts.get(nnz,0)+1
    print('200 random local permutation systems; nonzero row totals',min(counts),max(counts))
    control243()
