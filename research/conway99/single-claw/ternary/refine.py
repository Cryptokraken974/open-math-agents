from fibers import *
from functools import lru_cache
@lru_cache(None)
def dp(n,vals):
 if n==0:return {0:1}
 d=dp(n-1,vals);q={}
 for t,b in d.items():
  for i in vals:q[t+i]=q.get(t+i,0)|(b<<(i*i))
 return q
def allowed_mom(n,t,m,vals):
 return bool(m>=0 and (dp(n,vals).get(t,0)>>m)&1)
@lru_cache(None)
def sums(vals,n):
 if n==0:return {0}
 return {x+y for x in sums(vals,n-1) for y in vals}
def fil(a,b,c,t):
 n=(a,b,c);P=a*b+b*c+c*a
 m=tuple((2*n[(i+1)%3]*n[(i+2)%3]+29*t-4*P//3)//3 for i in range(3))
 supports=[tuple(range(8)) for _ in n]
 while True:
  reduced=[]
  for i in range(3):
   tmp=[]
   for r in supports[i]:
    if not allowed_mom(n[i]-1,t-r,m[i]-r*r,supports[i]):continue
    common=None
    for j in range(3):
     d=r if j!=i else 14-2*r
     if d>n[j]-(i==j):break
     # translated set of three T_j, which should have common parameter
     possible={3*y+2*n[j]-(198-45*r)*(i==j) for y in sums(supports[j],d)}
     common=possible if common is None else common&possible
     if not common:break
    else:tmp.append(r)
   reduced.append(tuple(tmp))
  if [] in reduced or () in reduced:return
  if reduced==supports:return reduced
  supports=reduced
if __name__=='__main__':
 ninit=nend=0
 for a in range(1,34):
  for b in range(a,1+(99-a)//2):
   c=99-a-b;tset=get(a,b,c)
   if not tset:continue
   results=[]
   for t in tset:
    ninit+=1
    if (s:=fil(a,b,c,t)) is not None:
     results.append(t);nend+=1
   print((a,b,c),results)
 print(ninit,nend)
