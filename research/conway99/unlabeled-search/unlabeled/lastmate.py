"""Check whether the final mate block is uniquely forced by a modular linear condition."""
from collections import Counter
from mates import enumerate_labels
from recognize import parameters,read
import sys

def nullspace(M,cols,p):
    a=[row[:] for row in M]; piv=[];k=0
    for j in range(cols):
        q=next((i for i in range(k,len(a)) if a[i][j]%p),None)
        if q is None:continue
        a[k],a[q]=a[q],a[k]
        inv=pow(a[k][j],-1,p);a[k]=[v*inv%p for v in a[k]]
        for i in range(len(a)):
            if i!=k and (c:=a[i][j]%p):a[i]=[(v-c*w)%p for v,w in zip(a[i],a[k])]
        piv.append(j);k+=1
    free=sorted(set(range(cols))-set(piv))
    N=[]
    for j in free:
        z=[0]*cols;z[j]=1
        for i,v in enumerate(piv):z[v]=-a[i][j]%p
        N.append(z)
    return N

def finish_blocks(D,sets,p=101):
    frames=enumerate_labels(D,sets);n=len(D);k,r,t,b,rank=parameters(n)
    K=[[b+t*(r*int(i==j)-int(j in D[i])) for j in range(n)] for i in range(n)]
    ker=nullspace(K,n,p); assert n-len(ker)==rank
    cases=Counter()
    for stars,_ in frames:
        for a in range(0,k-2,2):
            old=stars[:a]+stars[a+2:];deg=[sum(i in v for v in old) for i in range(n)]
            assert max(deg)==2 and min(deg)==1
            single={i for i in range(n) if deg[i]==1}
            pairs=[sorted(s&single) for s in old];assert all(len(v)==2 for v in pairs)
            diff=[[row[i]-row[j] for i,j in pairs] for row in ker]
            split=nullspace(diff,len(old),p)
            cases[len(split)]+=1
            if len(split)==1:
                w=split[0]; den=w[0]; assert den
                signs=[(v*pow(den,-1,p))%p for v in w]
                assert all(s in (1,p-1) for s in signs)
                S=frozenset(i if z==1 else j for (i,j),z in zip(pairs,signs))
                assert S in stars[a:a+2]
    print('Number of true nearly-complete fibers by modular residual nullity',dict(cases))
if __name__=='__main__': finish_blocks(*read(*sys.argv[1:3]))
