from math import gcd
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys

def symbol(x,y,p):
 def decomp(q):
  a,b=q.as_integer_ratio();v=0
  while a%p==0:a//=p;v+=1
  while b%p==0:b//=p;v-=1
  n=8 if p==2 else p
  return v,a*pow(b,-1,n)%n
 a,u=decomp(x);b,v=decomp(y)
 if p==2:return -1 if (((u-1)//2)*((v-1)//2)+a*((v*v-1)//8)+b*((u*u-1)//8))%2 else 1
 def chi(t):return 1 if pow(t,(p-1)//2,p)==1 else -1
 return (-1 if (a*b*(p-1)//2)%2 else 1)*(chi(u) if b%2 else 1)*(chi(v) if a%2 else 1)

def diag(A):
 T=[r[:] for r in A];L=[];d=1
 for k in range(len(T)):
  w=T[k][k];assert w>0
  L.append(Fraction(w,d))
  for i in range(k+1,len(T)):
   for j in range(i,len(T)):
    T[i][j]=(T[i][j]*w-T[i][k]*T[k][j])//d;T[j][i]=T[i][j]
  d=w
 return L
for s in sys.argv[1:]:
 g=list(map(int,Path(s).read_text().split()));B=range(4,48);K=[[27*(i==j)-9*((g[i]>>j)&1)+1 for j in B] for i in B];L=diag(K)
 for p in (2,3,5,7,11):
  hs=1;v=Fraction(1)
  for x in L:hs*=symbol(v,x,p);v*=x
  expected={2:-1,3:1,5:1,7:-1,11:1}
  if Path(s).name in ('candidate_204_86.txt','candidate_584_222.txt'):
   expected[3]=-1;expected[7]=1
  if Path(s).name in ('cyclic.txt','candidate_204_86.txt','candidate_584_222.txt'):
   assert hs==expected[p]
  print(s,p,hs)
