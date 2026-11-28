from functools import lru_cache
from math import comb
INF=100000
@lru_cache(None)
def lower(n,a):
 if n<=a:return 0
 if a==0 or (a==1 and n>3):return INF
 for m in range(sum(i//a for i in range(n)),comb(n,2)+1):
  maxd=min(2*a,n-1)
  if 2*m>n*maxd:break
  # Choose minimum degree d, then all neighbors have degree >= d.
  for d in range(2*m//n+1):
   if d>maxd:break
   if lower(n-d-1,a-1)+d*d-d//2>m:continue
   good=[i for i in range(d,maxd+1) if lower(n-i-1,a-1)+i*d-i//2<=m]
   if d not in good:continue
   w={i:lower(n-i-1,a-1)+i*i-i//2 for i in good}
   dp={d:w[d]}
   for k in range(1,n):
    dp2={}
    for p,cost in dp.items():
     for j in good:
      s=p+j
      if s+d*(n-k-1)>2*m or s+maxd*(n-k-1)<2*m:continue
      C=cost+w[j]
      if C<dp2.get(s,INF):dp2[s]=C
    dp=dp2
   if dp.get(2*m,INF)<=n*m:return m
 return INF
for a in range(4,8):print(a, lower(21,a))
