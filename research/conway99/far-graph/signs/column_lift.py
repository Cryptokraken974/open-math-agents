"""Recover all signed columns from a fixed far graph when each support has nullity one."""
from fractions import Fraction
from itertools import combinations
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'triangle-tiling'/'far'))
from solve import initial,near_and_full

def null_one(rows,n):
 a=[[Fraction(x) for x in row] for row in rows]
 idx=0;piv=[]
 for j in range(n):
  q=next((q for q in range(idx,len(a)) if a[q][j]),None)
  if q is None:continue
  a[idx],a[q]=a[q],a[idx]
  lead=a[idx][j];a[idx]=[v/lead for v in a[idx]]
  for q in range(len(a)):
   if q!=idx and a[q][j]:
    z=a[q][j]; a[q]=[x-z*y for x,y in zip(a[q],a[idx])]
  piv.append(j);idx+=1
 free=sorted(set(range(n))-set(piv))
 if len(free)!=1:return None
 f=free[0]; x=[Fraction(0)]*n;x[f]=1
 for i,j in enumerate(piv):x[j]=-a[i][f]
 return x

def decode(k,D):
 E,C,G,_,S,_=initial(k,D);d=k-2;r=len(S)
 if r!=d-1:raise ValueError('wrong rank')
 L=[[row[j] for j in S] for row in G];cols=[]
 for p in range(d):
  T=[i for i,row in enumerate(C) if row[p]==1]
  v=null_one([row for row,c in zip(L,C) if c[p]!=1],r)
  if v is None:return None
  w=[sum(x*y for x,y in zip(row,v)) for row in L]
  if not T or w[T[0]]==0:raise ValueError('invalid support direction')
  den=w[T[0]];w=[x/den for x in w]
  if not all((abs(x)==1 if c[p]==1 else x==0) for x,c in zip(w,C)):raise ValueError('column magnitudes')
  cols.append(w)
 rows=list(zip(*cols));s=null_one(rows,d)
 if s is None or any(abs(x)!=1 for x in s):raise ValueError('no common balancing signs')
 W=[[int(x*y) for x,y in zip(row,s)] for row in rows]
 if any(sum(a*b for a,b in zip(w,v))!=G[i][j] for i,w in enumerate(W) for j,v in enumerate(W[:i+1])):raise ValueError('Gram mismatch')
 T=[e+[(x+y)//2 for x,y in zip(c,w)]+[(x-y)//2 for x,y in zip(c,w)] for e,c,w in zip(E,C,W)]
 return near_and_full(k,D,T)

def control():
 sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'triangle-tiling'))
 from controls import ternary,verify_graph
 A=ternary();k=verify_graph(A);order=[]
 for x in sorted(A[0]):
  if x not in order:order.extend([x,next(iter(A[x]&A[0]))])
 ix={x:i for i,x in enumerate(order)};far={}
 for x in range(1,len(A)):
  if x not in A[0]:
   label=tuple(sorted(ix[u] for u in A[x]&A[0]))
   if label[0]>=2:far[label]=x
 f=[far[x] for x in sorted(far)]; D=[{j for j,y in enumerate(f) if y in A[x]} for x in f]
 B=decode(k,D)
 assert B is not None and verify_graph(B)==k
 print('Rank-one support directions for all',k-2,'labels. Recovered',len(B),'vertices from the far graph alone; every pair verified.')
if __name__=='__main__':control()
