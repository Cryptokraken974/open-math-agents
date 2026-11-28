"""Prove a lower bound on the rational Gram rank by elimination modulo a prime."""
from itertools import combinations
from check_candidate import check_candidate
import sys

def signed_gram(D):
 labels=[e for e in combinations(range(12),2) if e[0]//2!=e[1]//2]
 C=[[2-int(p in v or (p^1) in v)-sum(p in labels[j] for j in D[i]) for p in range(12)] for i,v in enumerate(labels)]
 assert all(set(c)<=set(range(3)) and sum(c)==4 for c in C)
 return [[2*(12*(i==j)+2-len(D[i]&D[j])-int(j in D[i])-len(set(v)&set(w)))-sum(a*b for a,b in zip(C[i],C[j])) for j,w in enumerate(labels)] for i,v in enumerate(labels)]

def modular_rank(A, prime=101):
 A=[row.copy() for row in A];k=0
 for c in range(len(A[0])):
  t=next((i for i in range(k,len(A)) if A[i][c]%prime),None)
  if t is None:continue
  A[t],A[k]=A[k],A[t]
  inv=pow(A[k][c],-1,prime)
  for i in range(k+1,len(A)):
   m=(A[i][c]*inv)%prime
   if m:A[i]=[(x-m*y)%prime for x,y in zip(A[i],A[k])]
  k+=1
 return k
if __name__=='__main__':
 D=check_candidate(sys.argv[1]); print('Lower bound on rational rank (mod 101):',modular_rank(signed_gram(D)))

def det_mod(A,p):
 A=[row.copy() for row in A];det=1
 for k in range(len(A)):
  t=next((i for i in range(k,len(A)) if A[i][k]%p),None)
  if t is None:return 0
  if t!=k:
   A[t],A[k]=A[k],A[t];det=-det
  det=det*A[k][k]%p
  for i in range(k+1,len(A)):
   c=A[i][k]*pow(A[k][k],-1,p)%p
   A[i]=[(x-c*y)%p for x,y in zip(A[i],A[k])]
 return det%p
if __name__=='__main__':
 G=signed_gram(D)
 assert all(sum(row)==0 for row in G)
 print('First twelve principal rows and columns, determinant mod 101:',det_mod([row[:12] for row in G[:12]],101))
