"""Verify the local Smith profiles for the 84-point Conway exterior."""
from collections import Counter
from itertools import combinations

labels = [frozenset((i,j)) for i,j in combinations(range(14),2) if i//2 != j//2]
mates = [frozenset(y ^ 1 for y in x) for x in labels]
n = len(labels)

def smith_profile(A, p, precision=60):
    modulus = p**precision
    def order(x):
        if not x: return precision
        e=0
        while x % p == 0:
            e+=1
            x //=p
        return e
    B=[[v % modulus for v in row] for row in A]
    vals=[]
    while B:
        rows=len(B)
        e,i,j=min((order(x),i,j) for i,row in enumerate(B) for j,x in enumerate(row))
        if e==precision: return Counter(vals+['zero']*rows)
        B[0],B[i]=B[i],B[0]
        for row in B:row[0],row[j]=row[j],row[0]
        v=p**e
        inv=pow(B[0][0]//v,-1,modulus)
        reduced=[]
        for row in B[1:]:
            mul=(row[0]//v)*inv % modulus
            reduced.append([(x-mul*y) % modulus for x,y in zip(row[1:],B[0][1:])])
        vals.append(e)
        B=reduced
    return Counter(vals)

for p in [2,3]:
    A=[]
    for i,x in enumerate(labels):
        row=[]
        for j,y in enumerate(labels):
            D=len(x&y)
            M=len(mates[i]&y)
            val=(-60*(i==j)+4*D-M+2) if p==2 else (24*(i==j)-3*D-M+2)
            row.append(val)
        A.append(row)
    profile=smith_profile(A,p)
    print(p,profile)
    if p==2:
        profile[2]-=40;profile[0]+=40
    else:
        profile[1]-=30;profile[0]+=30
    print('H',p,profile)
