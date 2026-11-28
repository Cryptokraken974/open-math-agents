from fractions import Fraction as F
from pathlib import Path
import sys
graph=Path(sys.argv[1])
R=F(sys.argv[2])
edges=[tuple(map(int,l.split())) for l in graph.read_text().splitlines()]
n=84
assert len(edges)==len(set(edges))==504 and all(0<=a<b<n for a,b in edges)
adj=[set() for _ in range(n)]
for a,b in edges:adj[a].add(b);adj[b].add(a)
assert all(len(neigh)==12 for neigh in adj)
seen={0}
for i in range(n): seen|=set.union(*(adj[a] for a in seen))
assert len(seen)==n
def mult(z):return [sum(z[j] for j in adj[i]) for i in range(n)]
def polynomial(start):
 v=[0]*n;v[start]=1; basis={}
 for d in range(n+1):
  w=list(map(F,v));p=[F(0)]*d+[F(1)]
  for i,(q,t) in sorted(basis.items()):
   c=w[i]
   if not c:continue
   w=[a-c*b for a,b in zip(w,q)]
   for j in range(len(t)):p[j]-=c*t[j]
  k=next((i for i,a in enumerate(w) if a),None)
  if k is None:return p
  u=w[k];basis[k]=([a/u for a in w],[a/u for a in p]);v=mult(v)
def trim(p):
 while p and not p[-1]:p.pop()
 return p
def divide(a,b):
 r=list(a);q=[F(0)]*(len(a)-len(b)+1)
 while len(r)>=len(b):
  j=len(r)-len(b);c=q[j]=r[-1]/b[-1]
  for i,v in enumerate(b):r[i+j]-=c*v
  trim(r)
 return trim(q),r
p=polynomial(0)
assert all(f.denominator==1 for f in p)
p=list(map(int,p))
# Check that this polynomial annihilates every basis vector, independent of transitivity.
for i in range(n):
 z=[0]*n
 for c in reversed(p):z=mult(z);z[i]+=c
 assert not any(z)
q,rem=divide(list(map(F,p)),[F(-12),F(1)]);assert not rem
def value(p,x):
 y=F(0)
 for c in reversed(p):y=y*x+c
 return y
seq=[q,[i*q[i] for i in range(1,len(q))]]
while seq[-1]:
 _,r=divide(seq[-2],seq[-1]);seq.append([-v for v in r])
seq.pop()
def var(x):
 ls=[value(a,x) for a in seq]; sg=[v>0 for v in ls if v]
 return sum(a!=b for a,b in zip(sg,sg[1:]))
l,h=-R-F(1,2),R-F(1,2)
assert value(q,l) and value(q,h)
assert var(l)-var(h)==len(q)-1
print('edges=504 degree=12 connected=True annihilator=',p)
print('Sturm roots inside',l,h,'=',len(q)-1,'; strict shifted spectral radius <',R)
