"""Exact square recognition test. Four corners are numbered 0,1,2,3 in cyclic order."""
from itertools import combinations
from collections import Counter
from pathlib import Path
import sys

def bits(v):
    while v:
        k=v & -v
        yield k.bit_length()-1
        v-=k

def bareiss(K):
    T=[r[:] for r in K]
    d=1
    for k in range(len(T)-1):
        w=T[k][k]
        if w<=0:return 0
        for i in range(k+1,len(T)):
            for j in range(i,len(T)):
                T[i][j]=(T[i][j]*w-T[i][k]*T[k][j])//d
                T[j][i]=T[i][j]
        d=w
    return T[-1][-1]

def inverse(K,p):
    n=len(K);T=[[a%p for a in row]+[int(i==j) for j in range(n)] for i,row in enumerate(K)]
    for k in range(n):
        i=next((j for j in range(k,n) if T[j][k]),None)
        if i is None:return
        T[i],T[k]=T[k],T[i];T[k]=[(a*pow(T[k][k],-1,p))%p for a in T[k]]
        for i in range(n):
            if i!=k and T[i][k]:
                w=T[i][k];T[i]=[(a-w*b)%p for a,b in zip(T[i],T[k])]
    return [row[n:] for row in T]

def check(g,p=1009,all_rows=False,rowindex=1):
    n=len(g);assert n==48 and all(len(list(bits(g[i])))==14 for i in range(4))
    for i in range(n):
        assert not ((g[i]>>i)&1)
        for j in range(i):
            assert ((g[i]>>j)&1)==((g[j]>>i)&1)
            v=(g[i]&g[j]).bit_count()+((g[i]>>j)&1)
            assert v<=2 and (j>=4 or v==2)
    b=range(4,n);K=[[27*(i==j)-9*((g[i]>>j)&1)+1 for j in b] for i in b]
    det=bareiss(K);assert det>0
    other=[[44*(i==j)+11*((g[i]>>j)&1)-2 for j in b] for i in b]
    assert bareiss(other)>0
    if det%p==0:raise ValueError('choose a different prime')
    I=inverse(K,p)
    const=(sum(sum(row) for row in I)-28)%p
    s1=[(-18*sum(I[i])+81*I[i][i])%p for i in range(n-4)]
    D=[[162*v%p for v in r] for r in I]
    def norm(S):
        s=[x-4 for x in bits(S)]
        return (const+sum(s1[i] for i in s)+sum(D[i][j] for i,j in combinations(s,2)))%p
    cand=[]
    for c in range(4):
        v=[]
        for i,j in combinations(bits(g[c]&~15),2):
            if not (g[i]>>j&1) and (g[i]&g[j])==1<<c:v.append((1<<i)|(1<<j))
        assert len(v)==51;cand.append(v)
    forbidden=[sum(1<<j for j in range(n) if j!=i and (g[i]&g[j]).bit_count()+((g[i]>>j)&1)==2) for i in range(n)]
    def next_options(prefix,i):
        S=0
        for v in prefix:S|=v
        C=0
        for c in range(i):C|=g[c]
        bad=0
        for v in bits(S):bad|=forbidden[v]
        for q in cand[i]:
            if (g[i]&C&q)!=(g[i]&S) or (q&~S)&bad:continue
            yield q
    counts=Counter(); surviving=[]
    for row in (cand[0] if all_rows else cand[0][rowindex:rowindex+1]):
        for u in next_options([row],1):
            for v in next_options([row,u],2):
                for w in next_options([row,u,v],3):
                    S=row|u|v|w
                    if any((S&g[i]).bit_count()+((S>>i)&1)>2 for i in range(4,n)):continue
                    counts['local']+=1
                    if norm(S)==0:surviving.append(S)
        if not all_rows:break
    return det,counts['local'],surviving
if __name__=='__main__':
    g=list(map(int,Path(sys.argv[1]).read_text().split()))
    for p in [1009,10007,100003,1000000007]:
        det,n,v=check(g,p,'--all' in sys.argv);print('prime',p,'local tuples',n,'with exact modular norm',len(v),'det',det)
