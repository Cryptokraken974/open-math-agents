"""Scalar Schur bounds in exact rational arithmetic for each potential root-neighbor column."""
from pathlib import Path
from math import lcm
from fractions import Fraction as Q
from collections import Counter
from gram import patch
from colors import graph
from unsplit import eliminate
def projection(K):
    _,I=eliminate(K,len(K),101);r=len(I)
    T=[[Q(K[i][j]) for j in I]+[Q(i==j) for j in I] for i in I]
    # Positive exact LDL pivots certify positivity of the full symmetric matrix: the full rank has already been checked.
    for j in range(r):
        v=T[j][j]
        if v<=0:return None
        T[j]=[c/v for c in T[j]]
        for i in range(r):
            if i!=j and T[i][j]:
                w=T[i][j];T[i]=[a-w*b for a,b in zip(T[i],T[j])]
    den=lcm(*(v.denominator for row in T for v in row[r:]))
    P=[[0]*49 for j in K]
    for i,row in zip(I,T):
        for j,v in zip(I,row[r:]):P[i][j]=int(v*den)
    a=[-8]+[1]*48
    pa=[sum(c*d for c,d in zip(row,a)) for row in P]
    base=sum(c*d for c,d in zip(pa,a))
    return len(I),den,P,pa,base
def positions(m):return [i+9 for i in range(40) if m>>i&1]
def metric(n,u,v):
    r,den,P,pa,base=n
    return base-9*sum(pa[i] for i in u)-9*sum(pa[j] for j in v)+81*sum(P[i][j] for i in u for j in v)
def run():
    data=[list(map(int,row.split())) for row in Path('colored.txt').read_text().splitlines()]
    ct=Counter();out=[]
    for row in Path('columns.txt').read_text().splitlines():
        z,*ms=map(int,row.split());g,*v=data[z];H=graph(g,v[:5]);cls,K=patch(H,v[5:])
        n=projection(K)
        if n is None:ct['indefinite']+=1;continue
        r,den,*_=n
        eligible=[]
        for m in ms:
            s=positions(m);d=28*den-metric(n,s,s)
            if d>=0 and (d==0 or r<44):eligible.append(m)
        print('patch',z,'rank',r,'nonnegative admissible norms',len(eligible),flush=True)
        if len(eligible)>=10:out.append([z,*eligible]);ct['remaining']+=1
        else:ct['fewer than ten']+=1
    Path('normed.txt').write_text(''.join(' '.join(map(str,row))+'\n' for row in out))
    print(ct)
if __name__=='__main__':run()
