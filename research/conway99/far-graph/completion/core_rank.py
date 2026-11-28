"""Check integer Gram ranks on all eleven component-size partitions and arbitrary cross matchings."""
from itertools import combinations
from random import Random

def partitions(n,lo=1):
    if not n: yield ()
    for v in range(lo,n+1):
        for t in partitions(n-v,v): yield (v,)+t

def rank_mod(M,p=1009):
    a=[list(row) for row in M]; k=0
    for j in range(len(a[0])):
        pivot=next((i for i in range(k,len(a)) if a[i][j]%p),None)
        if pivot is None: continue
        a[k],a[pivot]=a[pivot],a[k]
        rev=pow(a[k][j],-1,p)
        for i in range(k+1,len(a)):
            q=a[i][j]*rev%p
            if q:
                for t in range(j,len(a[0])): a[i][t]=(a[i][t]-q*a[k][t])%p
        k+=1
    return k

def check(A,B,P):
    # 0..11 are the twelve labels on axes other than the central one.
    E={tuple(sorted((group*12+j,group*12+M[j]))) for group,M in enumerate((A,B)) for j in range(12)}
    E|={(j,12+P[j]) for j in range(12)}
    ax=lambda x:(x%12)//2
    N=[set([i]) for i in range(6)]
    for x,y in E:
        N[ax(x)].add(ax(y));N[ax(y)].add(ax(x))
    C=set(range(6));cc=0
    while C:
        wave={next(iter(C))}
        while wave: C-=wave; wave=set.union(*(N[i] for i in wave))&C
        cc+=1
    def G(a,b):
        equal=(a//12==b//12)+(a%12==b%12)
        mate=(a//12!=b//12)+(a%12==(b%12^1))
        return 24*(a==b)-8*(tuple(sorted((a,b))) in E)-3*equal-mate+2
    M=[[G(a,b) for b in range(24)] for a in range(24)]
    for row in M: assert sum(row[:12])==sum(row[12:])==0
    rank=rank_mod(M)
    assert rank==23-cc,(cc,rank)
    # Triangle T=0,1,2; near vertices 3..14,15..26,27..38.
    links=set(combinations(range(3),2))
    for x in range(36): links.add((x//12,x+3))
    for a in range(12):
        links.add(tuple(sorted((3+a,3+(a^1)))))
        links.add((3+a,15+a));links.add((3+a,27+a))
    links|={(15+a,15+b) for a,b in E}
    full=[[28 if a==b else -8 if tuple(sorted((a,b))) in links else 1 for b in range(39)] for a in range(39)]
    assert rank_mod(full)==37-cc
    return cc,rank

def mate(s): return [j^1 for j in range(12)]
if __name__=='__main__':
    for parts in partitions(6):
        P=list(range(12));u=0
        for v in parts:
            for i in range(v):
                for s in range(2): P[2*(u+i)+s]=2*(u+(i+1)%v)+s
            u+=v
        cc,r=check(mate(0),mate(0),P)
        assert cc==len(parts)
        print(parts,'exterior core rank',r,'triangle core rank',37-cc,'remaining dimension',7+cc)
    rng=Random(101)
    for trial in range(160):
        ps=[]
        for _ in range(2):
            v=list(range(12));rng.shuffle(v);q=[0]*12
            for a,b in zip(v[::2],v[1::2]):q[a]=b;q[b]=a
            ps.append(q)
        p=list(range(12));rng.shuffle(p)
        check(*ps,p)
    print('160 additional matching scaffolds pass')
