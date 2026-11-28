"""Independent finite controls for triangle/square propagation and slot transpositions."""
from collections import Counter, deque
from itertools import combinations, permutations, product


def ternary(d, vectors):
    points=list(product(range(3),repeat=d))
    ix={p:i for i,p in enumerate(points)}
    return [{ix[tuple((a+t*b)%3 for a,b in zip(p,v))] for t in (1,2) for v in vectors} for p in points]


def golay():
    v=(1,0,0,0,0)
    g=[]
    for _ in range(11):
        g.append(v)
        v=tuple(((v[i-1] if i else 0)-v[-1]*(2,0,1,2,1)[i])%3 for i in range(5))
    return ternary(5,g)


class Partition:
    def __init__(self, n):
        self.parents=list(range(n))
    def root(self,i):
        while self.parents[i]!=i:
            self.parents[i]=self.parents[self.parents[i]]
            i=self.parents[i]
        return i
    def merge(self,i,j):
        i,j=self.root(i),self.root(j)
        self.parents[j]=i
    def sizes(self):
        return sorted(Counter(self.root(i) for i in range(len(self.parents))).values())


def analyze(A):
    n=len(A);k=len(A[0])
    assert all(len(r)==k for r in A)
    assert all(len(A[x]&A[y])==2-int(y in A[x]) for x,y in combinations(range(n),2))
    edges=[(x,y) for x in range(n) for y in sorted(A[x]) if x<y]
    ix={e:i for i,e in enumerate(edges)}
    def edge(x,y):return ix[tuple(sorted((x,y)))]
    colors=Partition(len(edges))
    for x,y in edges:
        w,=A[x]&A[y]
        colors.merge(edge(x,y),edge(x,w))
        colors.merge(edge(x,y),edge(y,w))
    for x,y in combinations(range(n),2):
        if y in A[x]:continue
        u,v=A[x]&A[y]
        colors.merge(edge(x,u),edge(y,v))
        colors.merge(edge(x,v),edge(y,u))
    # Propagate the unordered SLOT PAIRS that can be obtained by transporting a
    # true triangle pair through any path. This avoids enumerating all walks.
    discovered=[set() for _ in A];q=deque()
    for x in range(n):
        for u,v in combinations(sorted(A[x]),2):
            if v in A[u]:
                discovered[x].add((u,v));q.append((x,u,v))
    def transport(x,y,t):
        if t==y:return x
        if t in A[y]:return t
        w,=(A[t]&A[y])-{x}
        return w
    while q:
        x,u,v=q.popleft()
        for y in A[x]:
            a,b=sorted((transport(x,y,u),transport(x,y,v)))
            if (a,b) not in discovered[y]:
                discovered[y].add((a,b));q.append((y,a,b))
    nb=sorted(A[0]); parts=Partition(k)
    for u,v in discovered[0]:parts.merge(nb.index(u),nb.index(v))
    return colors.sizes(),parts.sizes()


def rook_automorphisms():
    sym=list(permutations(range(3)))
    fixed=Counter()
    for f,g,swap in product(sym,sym,(False,True)):
        perm={(i,j):(f[j],g[i]) if swap else (f[i],g[j]) for i,j in product(range(3),repeat=2)}
        if all(v==w or (v[0]!=w[0] and v[1]!=w[1]) for v,w in perm.items()):
            fixed[swap,sum(v==w for v,w in perm.items())]+=1
    assert fixed=={(False,9):1,(False,0):4,(True,3):6}
    return sorted(fixed.items())


if __name__=='__main__':
    for name,A,ncolors in [('rook',ternary(2,[(1,0),(0,1)]),2),('ternary Golay',golay(),11)]:
        e,s=analyze(A)
        assert e==[len(A)]*ncolors and s==[2]*ncolors
        print(name,len(A),'vertices;',len(e),'edge classes of size',e[0],';',len(s),'two-slot swap components')
    print('rook automorphisms by (swap, fixed points):',rook_automorphisms())
