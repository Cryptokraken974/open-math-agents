"""Exhaust small numbers of nonreversing pairs, quotienting broken index pairs by S7."""
import itertools as it,json,math,sys
from pathlib import Path
from collections import Counter,defaultdict
A=[(i,j,c) for i,j in it.permutations(range(7),2) for c in range(2)]
aid={a:i for i,a in enumerate(A)}
den,inverse=json.loads(Path(__file__).with_name('inv.json').read_text())

def canonical(edges):
    vs=sorted(set(x for edge in edges for x in edge))
    deg=Counter(x for edge in edges for x in edge)
    colors=defaultdict(list)
    for v in vs:
        adj=[b if a==v else a for a,b in edges if a==v or b==v]
        colors[(deg[v],tuple(sorted(deg[w] for w in adj)))].append(v)
    groups=[g for _,g in sorted(colors.items())]
    best=None
    for order in it.product(*(it.permutations(g) for g in groups)):
        ren={v:i for i,v in enumerate(it.chain.from_iterable(order))}
        e=tuple(sorted(tuple(sorted((ren[u],ren[v]))) for u,v in edges))
        if best is None or e<best:best=e
    return best

def match(arcs):
 n=len(arcs)
 opts=[]
 for i,(u,v,k) in enumerate(arcs):
    opts.append([j for j,(a,b,c) in enumerate(arcs) if j>i and a!=u and b!=v and (a!=v or b!=u)])
 p=[-1]*n
 def visit(mask):
    if not mask: yield p; return
    i=(mask&-mask).bit_length()-1
    for j in opts[i]:
        if mask>>j&1:
            p[i],p[j]=j,i
            yield from visit(mask^(1<<i)^(1<<j))
 yield from visit((1<<n)-1)

def det_mod(a,p):
    n=len(a); product=1
    for k in range(n):
        j=next((j for j in range(k,n) if a[j][k]),None)
        if j is None:return 0
        if j!=k:a[j],a[k]=a[k],a[j]; product=-product
        num=a[k][k]; product=product*num%p; inverse=pow(num,-1,p)
        for i in range(k+1,n):
            v=a[i][k]*inverse%p
            if v:
                for j in range(k+1,n):a[i][j]=(a[i][j]-v*a[k][j])%p
    return product%p

def det_exact(a):
    n=len(a); prev=1; sign=1
    for k in range(n-1):
        i=next((i for i in range(k,n) if a[i][k]),None)
        if i is None:return 0
        if i!=k:a[i],a[k]=a[k],a[i];sign=-sign
        piv=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                v=piv*a[i][j]-a[i][k]*a[k][j]
                assert v%prev==0
                a[i][j]=v//prev
        prev=piv
    return sign*a[-1][-1]

primes=[11,13,17,23,29,31,37,43,47,53,59,61,67,71,73,79,83,89,97,101,103]
def residual(support):
    hits=Counter();arc=[]
    for u,v in support:
        k=hits[u,v];hits[u,v]+=1
        arc.extend([(u,v,k),(v,u,k)])
    ix=[aid[x] for x in arc];n=len(ix);keep=[];counts=Counter()
    ii=[[inverse[i][j] for j in ix] for i in ix]
    for mat in match(arc):
        counts['repairs']+=1
        t=[[den*(i==j)-4*(ii[i][mat[j]]-ii[i][j^1]) for j in range(n)] for i in range(n)]
        # det(K0)*det(t)/den**n, n even, det(K0) squareclass 2337=41*57.
        for p in primes:
            v=det_mod([[x%p for x in row] for row in t],p)*2337%p
            if pow(v,(p-1)//2,p)==p-1:break
        else:
            v=2337*det_exact(t)
            if v>=0 and math.isqrt(v)**2==v:keep.append((support,tuple(mat)))
    return counts['repairs'],keep

supports=[()];end=int(sys.argv[1])
for j in range(1,end+1):
    out=set()
    for e in supports:
        maxv=max((v for uv in e for v in uv),default=-1)
        for uv in it.combinations(range(min(7,maxv+3)),2):
            if e.count(uv)<2:out.add(canonical(e+(uv,)))
    supports=sorted(out)
    c=0;ks=[]
    for e in supports:
        num,sur=residual(e);c+=num;ks.extend(sur)
    print('nonreversing',j,'support orbits',len(supports),'representative repairs',c,'survivors',len(ks),flush=True)
    Path(__file__).with_name('surv'+str(j)+'.json').write_text(json.dumps(ks))
