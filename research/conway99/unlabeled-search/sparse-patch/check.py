"""Verify the graph6 input counts via Burnside and the accepted 12-label certificates."""
from itertools import combinations
from math import factorial
from collections import Counter
from pathlib import Path
base=Path(__file__).resolve().parent
def partitions(n,lo=1):
 if n==0:yield []
 for i in range(lo,n+1):
  for tail in partitions(n-i,i):yield [i]+tail
E=list(combinations(range(12),2))
tot=[0]*11
for parts in partitions(12):
 perm=[];off=0
 for a in parts:
  perm.extend(off+(i+1)%a for i in range(a));off+=a
 scale=factorial(12)
 for a,h in Counter(parts).items():scale//=a**h*factorial(h)
 seen=set();f=[1]+[0]*10
 for e in E:
  if e in seen:continue
  r=0
  while e not in seen:
   seen.add(e);r+=1;e=tuple(sorted(perm[t] for t in e))
  for i in range(10,r-1,-1):f[i]+=f[i-r]
 for i in range(11):tot[i]+=scale*f[i]
total=[a//factorial(12) for a in tot];assert all(x%factorial(12)==0 for x in tot)
def graph(s):
 bits=[(ord(v)-63>>i)&1 for v in s[1:] for i in range(5,-1,-1)]
 A=[set() for _ in range(12)];k=0
 for j in range(12):
  for i in range(j):
   if bits[k]: A[i].add(j);A[j].add(i)
   k+=1
 return A
counts=Counter(sum(map(len,graph(s)))//2 for s in (base/'all.g6').read_text().splitlines())
assert [counts[i] for i in range(11)]==total
print('Burnside counts',total)
labels=[set(e) for e in combinations(range(6),2) if e[0]//2!=e[1]//2]
for name,limit,cellcap in [('hits.txt',10,4),('nogrid.g6map',8,2)]:
 lines=(base/name).read_text().splitlines(); seen=set()
 for line in lines:
  s,*idx=line.split();assert s not in seen;seen.add(s);A=graph(s)
  idx=list(map(int,idx));assert sorted(idx)==list(range(12))
  V=[labels[i] for i in idx]; assert sum(map(len,A))<=2*limit
  for x,y in combinations(range(12),2):
   assert (y in A[x])+len(A[x]&A[y])+len(V[x]&V[y])<=2
  for i,v in enumerate(V):
   for p in range(6):assert sum(p in V[j] for j in A[i])<=2-int(p in v or p^1 in v)
  for a,b in combinations(range(3),2):
   z=[j for j,v in enumerate(V) if {p//2 for p in v}=={a,b}]
   e=sum(j in A[i] for i,j in combinations(z,2))
   assert e<=cellcap and e!=3
 print('certificates',name,len(lines))
