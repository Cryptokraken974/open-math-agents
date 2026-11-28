"""Independently audit a twenty-row prefix in the rooted triangle coordinate system."""
from itertools import combinations
from collections import Counter
from pathlib import Path
import sys
def rot(p,t): return p if p>=10 else p//5*5+(p+t)%5
def mate(p): return 21-p if p>=10 else (p+5)%10
def edge(p,q): return tuple(sorted((p,q)))
V=[(p,q) for p,q in combinations(range(12),2) if q!=mate(p)]
core=[v for v in V if max(v)<10]
star=[edge(w,q) for w in (10,11) for q in range(10)]
def build(line,ms):
 t=list(map(int,line.split()[1:]));D={};A={};B={}
 for c in range(4):
  d,a,b=t[c*3:c*3+3];w=10+c//2;j=(c%2)*5;m=ms[c//2]
  for k in range(5):
   q=rot(j,k);v=edge(w,q);other=(q%5 + (m if j==0 else -m))%5+(5 if j==0 else 0)
   D[v]={edge(w,other), edge(21-w,q)} | {edge(rot(l,k),rot(r,k)) for i,(l,r) in enumerate(core) if (d>>i)&1}
   A[v]={rot(p,k) for p in range(10) if (a>>p)&1}
   B[v]={rot(p,k) for p in range(10) if (b>>p)&1}
 for x in star:
  assert len(D[x])==8 and len(A[x])==len(B[x])==2
  for p in range(12):assert int(p in A[x])+int(p in B[x])+sum(p in y for y in D[x])==2-int(p in x or mate(p) in x)
 for x,y in combinations(star,2):
  assert (y in D[x])==(x in D[y])
  assert len(set(x)&set(y))+len(D[x]&D[y])+int(y in D[x])+len(A[x]&A[y])+len(B[x]&B[y])==2
 return D,A,B
def test(line,ms,y):
 D,A,B=build(line,ms)
 fixed={x for x in star if y in D[x]};assert len(fixed)==3
 res=[2-int(p in y or mate(p) in y)-sum(p in x for x in fixed) for p in range(12)]
 req=[2-len(set(y)&set(x))-int(x in fixed)-len(D[x]&fixed) for x in star]
 candidates=[z for z in core if z!=y]
 masks={z:tuple(z)+tuple(12+i for i,x in enumerate(star) if z in D[x]) for z in candidates}
 ic=[{z for z in candidates if i in masks[z]} for i in range(32)]
 def exact(cols,c,remain):
  if remain==0:return not any(c)
  live={z for z in cols if all(c[i]>0 for i in masks[z])}
  if len(live)<remain:return False
  options=[]
  for i,need in enumerate(c):
   if not need:continue
   avail=ic[i]&live
   if len(avail)<need:return False
   options.append((len(avail),-need,i,avail))
  if not options:return False
  *_,choices=min(options,key=lambda x:x[:2])
  # Pick the first occupied candidate in this ordered set.
  for z in sorted(choices):
   live.discard(z);cc=c.copy()
   for i in masks[z]:cc[i]-=1
   if exact(live,cc,remain-1):return True
  return False
 viable=[set(z) for z in combinations(range(12),2)]
 for a in viable:
  if a in A.values():continue
  for b in viable:
   if b in B.values():continue
   c=[res[p]-(p in a)-(p in b) for p in range(12)]
   if min(c)<0:continue
   c.extend(r-len(a&A[x])-len(b&B[x]) for x,r in zip(star,req))
   if min(c)>=0 and exact(candidates,c,5):return True
 return False
if __name__=='__main__':
 m,n,path=int(sys.argv[1]),int(sys.argv[2]),Path(sys.argv[3])
 import gzip
 raw=gzip.decompress(path.read_bytes()).decode() if path.suffix=='.gz' else path.read_text()
 profiles=[t for t in raw.splitlines() if t.startswith('profile ')]
 targets=[0]*len(profiles)
 if len(sys.argv)>4:
  pairs=[tuple(map(int,line.split())) for line in Path(sys.argv[4]).read_text().splitlines()]
  assert [a for a,b in pairs]==list(range(1,len(profiles)+1))
  targets=[b for a,b in pairs]

 for i,line in enumerate(profiles):
  build(line,(m,n))
  assert not test(line,(m,n),core[targets[i]])
 print(f'Checked all 190 far-pair equations, mixed counts and the specified single-core-row failures on {len(profiles)} prefixes.')
