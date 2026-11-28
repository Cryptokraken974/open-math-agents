from pathlib import Path
import re
from collections import Counter
root=Path(__file__).parent
def solve(s):
 hi=[int(x) for x in re.findall(r'\(<= n\d+ (\d+)\)',s)]
 eqs=[]
 for ls,tg in re.findall(r'\(assert \(= \(\+ ([^)]*)\) (\d+)\)\)',s):
  eqs.append(([int(x[1:]) for x in ls.split()],int(tg)))
 bad=[(int(i),int(j)) for i,j in re.findall(r'\(assert \(or \(= n(\d+) 0\) \(= n(\d+) 0\)\)\)',s)]
 pairs=[[] for h in hi]
 for i,j in bad:pairs[i].append(j);pairs[j].append(i)
 calls=[0]
 def rec(lo,hi):
  calls[0]+=1
  change=True
  while change:
   change=False
   for i,ids in enumerate(pairs):
    if lo[i]:
     for j in ids:
      if lo[j]:return False
      if hi[j]:hi[j]=0;change=True
   for ids,n in eqs:
    b=sum(lo[j] for j in ids);t=sum(hi[j] for j in ids)
    if b>n or t<n:return False
    for j in ids:
     l=max(lo[j],n-t+hi[j]);h=min(hi[j],n-b+lo[j])
     if l>h:return False
     if l!=lo[j] or h!=hi[j]:change=True;lo[j]=l;hi[j]=h
  if lo==hi:return True
  choices=[(len([j for j in ids if hi[j]>lo[j]]),ids) for ids,n in eqs if any(hi[j]>lo[j] for j in ids)]
  _,ids=min(choices,key=lambda q:q[0])
  i=next(j for j in ids if hi[j]>lo[j])
  for k in range(lo[i],hi[i]+1):
   ll=lo.copy();hh=hi.copy();ll[i]=hh[i]=k
   if rec(ll,hh):return True
  return False
 out=rec([0]*len(hi),hi);return out,calls[0]
