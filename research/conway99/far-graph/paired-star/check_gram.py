"""Two independent integer controls for the paired-star Gram formula."""
from itertools import product
import random

def mat_rank(rows,p=1009):
    a=[[x%p for x in row] for row in rows]; r=0
    for col in range(len(a[0])):
        pivot=next((i for i in range(r,len(a)) if a[i][col]),None)
        if pivot is None: continue
        a[r],a[pivot]=a[pivot],a[r]
        inv=pow(a[r][col],-1,p); row=[v*inv%p for v in a[r]]
        for i in range(r+1,len(a)):
            if a[i][col]:
                c=a[i][col];a[i]=[(x-c*y)%p for x,y in zip(a[i],row)]
        r+=1
    return r

def mateperm(a):
    q=list(range(len(a)))
    for x,y in zip(a[::2],a[1::2]): q[x]=y;q[y]=x
    return q

def schur84():
    labels=range(14)
    pts=[(a,b) for a in labels for b in range(a+1,14) if (a^1)!=b]
    L=[[27*(i==j)-9*((i^1)==j)+1 for j in labels] for i in labels]
    Li=[[24*(i==j)+8*((i^1)==j)-1 for j in labels] for i in labels]
    assert all(sum(a*b for a,b in zip(x,y))==576*(i==j) for i,x in enumerate(L) for j,y in enumerate(Li))
    B=[[1-9*(j in x) for j in labels] for x in pts]
    BL=[[sum(a*b for a,b in zip(x,y)) for y in Li] for x in B]
    for i,x in enumerate(pts):
        for j,y in enumerate(pts):
            overlap=len(set(x)&set(y));mates=len({a^1 for a in x}&set(y))
            expected=1944*overlap+648*mates-720
            assert sum(a*b for a,b in zip(BL[i],B[j]))==expected
    print('All 7,056 exterior Schur entries and the 14-label inverse check over the integers verified.')
def run84():
    rng=random.Random(73114)
    P=mateperm(list(range(12))); results={}
    for blocks in ((6,), (5,1),(4,2),(3,3),(4,1,1),(3,2,1),(2,2,2),(2,2,1,1),(2,1,1,1,1),(1,1,1,1,1,1)):
        for trial in range(9):
            q1=list(P);q2=list(P);r=list(range(12)); lo=0
            for n in blocks:
                s=list(range(lo,lo+2*n)); rng.shuffle(s)
                for i,j in zip(s[::2],s[1::2]): q1[i]=j;q1[j]=i
                rng.shuffle(s)
                for i,j in zip(s[::2],s[1::2]): q2[i]=j;q2[j]=i
                rng.shuffle(s);r[lo:lo+2*n]=s;lo+=2*n
            S=set(range(12)); O=[]
            while S:
                A={next(iter(S))}
                while True:
                    B=A|{q[i] for i in A for q in [P,q1,q2,r]}
                    if A==B:break
                    A=B
                O.append(A);S-=A
            labs=[(k,i) for k in (12,13) for i in range(12)]
            def e(i,j):
                a,b=labs[i];c,d=labs[j]
                if a==c:return (q1 if a==12 else q2)[b]==d
                return (r[d]==b if a==12 else r[b]==d)
            g=[]
            for i,s in enumerate(labs):
                g.append([(24 if i==j else 0)+2-3*len(set(s)&set(t))-len(set(s)&{x^1 for x in t})-8*e(i,j) for j,t in enumerate(labs)])
            for A in O:
                assert all(sum(row[i] for i,(_,x) in enumerate(labs) if x in A)==0 for row in g)
            rank=mat_rank(g); assert rank==23-len(O)
            results[rank]=results.get(rank,0)+1
    print('90 exact finite-field rank controls by observed block rank:', sorted(results.items()))

def run243():
    D=set();v=(1,0,0,0,0)
    for _ in range(11):
        D.add(v);D.add(tuple(-a%3 for a in v))
        v=tuple(((v[i-1] if i else 0)-v[-1]*(2,0,1,2,1)[i])%3 for i in range(5))
    V=list(product(range(3),repeat=5)); zero=(0,)*5
    def adj(x,y):return tuple((a-b)%3 for a,b in zip(x,y)) in D
    N=list(sorted(D));X=[x for x in V if x!=zero and x not in D]
    t=[{i for i,n in enumerate(N) if adj(x,n)} for x in X];assert all(len(i)==2 for i in t)
    mate=[next(j for j,m in enumerate(N) if adj(n,m)) for n in N]
    tm=[{mate[i] for i in s} for s in t]
    G=[[(60 if i==j else 0)-15*adj(x,y)-4*len(t[i]&t[j])-len(t[i]&tm[j])+2 for j,y in enumerate(X)] for i,x in enumerate(X)]
    assert all(row[i]==54 for i,row in enumerate(G))
    assert all(sum(a*b for a,b in zip(row,col))==135*row[j] for row in G for j,col in enumerate(G))
    assert all(sum(row[j] for j in range(220) if k in t[j])==0 for row in G for k in range(22))
    assert mat_rank(G)==88
    print('Known 243-vertex analogue: all 48,400 projection identities, all 4,840 label sums, rank 88 confirmed.')
if __name__=='__main__':schur84();run84();run243()
