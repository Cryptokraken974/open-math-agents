"""Finite equitable quotient checks for the pair-count relaxation."""
from itertools import combinations
from collections import Counter
from math import gcd


def partitions(total, cells, low=10):
    if cells == 1:
        if total >= low and total % 2 == 0:
            yield (total,)
        return
    for s in range(low, total//cells+1, 2):
        for tail in partitions(total-s, cells-1, s):
            yield (s,*tail)


def rows(s,i):
    n=len(s)
    ans=[]
    def step(j,budget,norm,row):
        if j==n:
            if budget==norm==0:ans.append(tuple(row))
            return
        stride=s[j]//gcd(s[i],s[j])
        cap=min(budget,s[j]-(i==j))
        for a in range(0,cap+1,stride):
            contribution=a*(a*s[i]//s[j])+(a if i==j else 0)
            if contribution>norm:break
            step(j+1,budget-a,norm-contribution,row+[a])
    step(0,13,2+2*s[i],[])
    return ans


def quotient(s):
    allrows=[rows(s,i) for i in range(len(s))]
    if not all(allrows): return False
    order=sorted(range(len(s)),key=lambda i:len(allrows[i]))
    old={}
    def search(depth):
        if depth==len(s):
            return tuple(old[i] for i in range(len(s)))
        i=order[depth]
        for r in allrows[i]:
            if any(r[j]*s[i]!=t[i]*s[j] for j,t in old.items()):continue
            if any(sum(r[k]*t[k]*s[j]//s[k] for k in range(len(s)))+r[j]!=2*s[j]
                   for j,t in old.items()):continue
            old[i]=r
            found=search(depth+1)
            if found:return found
            del old[i]
        return False
    return search(0)

if __name__=='__main__':
    for k in range(2,10):
        types=list(partitions(90,k)); kept=[]
        for s in types:
            q=quotient(s)
            if q:kept.append(s)
        print(k,len(types),len(kept),kept,flush=True)
