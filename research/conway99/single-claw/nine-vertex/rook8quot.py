"""Exact aggregate quotient of 23 cells surrounding a noncompleted rook patch."""
from itertools import combinations
from fractions import Fraction as F
from rook8 import setup,enumerate8

def positive_semidefinite(a):
    a=[list(map(F,rr)) for rr in a]
    for k in range(len(a)):
        if a[k][k]<0:return False
        if a[k][k]==0:
            if any(a[k][j] for j in range(k+1,len(a))):return False
            continue
        for i in range(k+1,len(a)):
            for j in range(i,len(a)):
                a[i][j]-=a[k][i]*a[k][j]/a[k][k]
    return True

def quotient(edges,matrices=False):
    g,base,lines=setup()
    for k,(i,j) in enumerate(combinations(range(8,14),2)):
        if edges>>k&1:g[i]|=1<<j;g[j]|=1<<i
    n=23;s=[1]*14+[10 if (r!=2 and c!=2) else 8 for r,c in base]+[13]
    B=[[0]*n for _ in range(n)]
    for i in range(14):
        for j in range(14): B[i][j]=g[i]>>j&1
    for i in range(8):B[i][i+14]=B[i+14][i]=s[i+14]
    for i in range(8,14):
        for j in range(8):
            B[i][14+j]=B[14+j][i]=2-B[i][j]-(g[i]&g[j]).bit_count()
        B[i][22]=B[22][i]=14-sum(B[i])
    for i in range(14,23):
        for j in range(8):
            B[i][14+j]=(2-(i==14+j))*s[i]-sum(B[i][k]*B[k][j] for k in range(14))
        B[i][22]=14*s[i]-sum(B[i][:22])
    for i in range(14,22):B[22][i]=B[i][22]
    B[22][22]=14*s[22]-sum(B[22][:22])
    assert all(B[i][j]==B[j][i] for i in range(n) for j in range(n))
    if any(B[i][i]%2 or B[i][i]>s[i]*(s[i]-1) for i in range(n)):return None
    if any(not 0<=B[i][j]<=s[i]*s[j] for i in range(n) for j in range(n)):return None
    # Exact compressions of A+4I and 3I-A+J/9.
    L=[[27*s[i]*(i==j)-9*B[i][j]+s[i]*s[j] for j in range(n)]for i in range(n)]
    U=[[4*s[i]*(i==j)+B[i][j] for j in range(n)]for i in range(n)]
    if matrices:return s,B,L,U
    return positive_semidefinite(L),positive_semidefinite(U)

if __name__=='__main__':
    from collections import Counter
    a=enumerate8(); print(Counter(quotient(e) for e in a))
