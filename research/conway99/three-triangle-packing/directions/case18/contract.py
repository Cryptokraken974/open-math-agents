from itertools import combinations
from pathlib import Path
from cubic_stats import load,tri
root=Path(__file__).parent
def g6(A):
 bits=[(A[j]>>i)&1 for j in range(len(A)) for i in range(j)]
 bits+=[0]*((-len(bits))%6)
 return chr(len(A)+63)+''.join(chr(63+sum(b<<(5-j) for j,b in enumerate(bits[i:i+6]))) for i in range(0,len(bits),6))
def enum(s):
 B=load(s,10)
 E=[(i,j) for i in range(10) for j in range(i) if B[i]&(1<<j)]
 d=[3-b.bit_count() for b in B]; pairs=[]
 def rec(n):
  if n==len(E):
   if any(d):return
   for C in combinations(range(10),4):
    c=set(C)
    if any(pairs.count(e)>1 and not c.intersection(e) for e in E):continue
    slots={};total=0;A=[0]*18;ci=[]
    def edge(x,y):A[x]|=1<<y;A[y]|=1<<x
    for i in range(10):
     if i in c:
      ci.append(total);slots[i]=list(range(total,total+3));total+=3
      for x,y in combinations(slots[i],2):edge(x,y)
     else:slots[i]=[total]*3;total+=1
    for x,y in pairs:edge(slots[x].pop(),slots[y].pop())
    if any(x.bit_count()!=3 for x in A):continue
    T=tri(A)
    if len(T)!=4:continue
    if any((A[i]&A[j]).bit_count()+(A[i]>>j&1)>2 for i in range(18) for j in range(i)):continue
    ri=[0]*18
    for k in ci:
     for x,y in combinations(range(k,k+3),2):ri[x]|=1<<y;ri[y]|=1<<x
    ok=True
    for x in range(18):
     for y in range(x):
      common=A[x]&A[y]
      if common.bit_count()!=2:continue
      z,w=[j for j in range(18) if common>>j&1]
      if (ri[x]>>z&1)!=(ri[y]>>w&1) or (ri[x]>>w&1)!=(ri[y]>>z&1):ok=False;break
     if not ok:break
    if ok:yield g6(A)
   return
  x,y=E[n];nmax=min(d[x],d[y])
  for v in range(nmax+1):
   d[x]-=v;d[y]-=v; pairs.extend([(x,y)]*(v+1))
   yield from rec(n+1)
   del pairs[-(v+1):];d[x]+=v;d[y]+=v
 yield from rec(0)
with (root/'expanded.g6').open('w') as out:
 for s in (root/'support10.g6').read_text().splitlines():
  for g in enum(s):print(g,file=out)
