"""Independently recover the symmetric two-color incidence data by edge-sign propagation."""
from itertools import combinations
from collections import deque
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'triangle-tiling'/'far'))
from solve import near_and_full
from column_lift import null_one

def decode(k,D):
 d=k-2;labels=[set(v) for v in combinations(range(d),2) if v[0]//2!=v[1]//2]
 n=len(labels)
 assert len(D)==n and all(len(row)==k-6 and x not in row and
   all(0<=y<n and x in D[y] for y in row) for x,row in enumerate(D))
 c=[[2-int(p in e or (p^1) in e)-sum(p in labels[y] for y in D[x]) for p in range(d)] for x,e in enumerate(labels)]
 assert all(all(h in {0,1,2} for h in row) and sum(row)==4 for row in c)
 supp=[{i for i,h in enumerate(row) if h==1} for row in c]
 G=[[2*((k-2)*(x==y)+2-len(D[x]&D[y])-int(y in D[x])-len(labels[x]&labels[y]))-sum(v*w for v,w in zip(c[x],c[y])) for y in range(n)] for x in range(n)]
 direction=[[0]*d for _ in range(n)];worst=0
 for p in range(d):
  T=[i for i in range(n) if p in supp[i]];assert len(T) in {2*(k-4),2*(k-4)-2}
  graph={i:[] for i in T}
  for i,j in combinations(T,2):
   m=len(supp[i]&supp[j]);v=G[i][j];assert abs(v)<=m and (v-m)%2==0
   if abs(v)==m:
    sign=1 if v>0 else -1
    graph[i].append((j,sign));graph[j].append((i,sign))
  worst=max(worst,max(len(T)-1-len(row) for row in graph.values()))
  assert all(len(T)-1-len(row)<=8 for row in graph.values())
  direction[T[0]][p]=1;q=deque([T[0]])
  while q:
   i=q.popleft()
   for j,sign in graph[i]:
    v=sign*direction[i][p]
    if direction[j][p]:assert direction[j][p]==v
    else:direction[j][p]=v;q.append(j)
  assert all(direction[i][p] for i in T)
 signs=null_one(direction,d)
 assert signs is not None and all(abs(v)==1 for v in signs)
 W=[[int(x*y) for x,y in zip(row,signs)] for row in direction]
 assert all(sum(W[i][p]*W[j][p] for p in range(d))==G[i][j] for i in range(n) for j in range(i+1))
 inc=[[int(p in labels[i]) for p in range(d)]+[(x+y)//2 for x,y in zip(c[i],w)]+[(x-y)//2 for x,y in zip(c[i],w)] for i,w in enumerate(W)]
 print('Signed columns:',d,'largest number of missing propagation edges at a vertex:',worst)
 return near_and_full(k,D,inc)
if __name__=='__main__':
 sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'triangle-tiling'))
 from controls import ternary,verify_graph
 A=ternary(); k=verify_graph(A);order=[]
 for x in sorted(A[0]):
  if x not in order:order.extend([x,next(iter(A[x]&A[0]))])
 ix={x:i for i,x in enumerate(order)};f={}
 for y in range(1,len(A)):
  if y not in A[0]:
   s=tuple(sorted(ix[z] for z in A[y]&A[0]))
   if s[0]>=2:f[s]=y
 F=[f[v] for v in sorted(f)]
 D=[{j for j,y in enumerate(F) if y in A[x]} for x in F]
 B=decode(k,D)
 assert verify_graph(B)==k
 print('From the',len(F),'far vertices the independent deterministic lift reconstructed',len(B),'vertices; all',len(B)*(len(B)-1)//2,'pair counts verified.')
