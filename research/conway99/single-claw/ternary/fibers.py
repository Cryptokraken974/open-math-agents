from functools import lru_cache
from itertools import combinations_with_replacement
@lru_cache(None)
def allowed(n):
 d={0:1}
 for _ in range(n):
  q={}
  for t,b in d.items():
   for i in range(8):q[t+i]=q.get(t+i,0)|(b<<(i*i))
  d=q
 return d
def get(a,b,c):
 P=a*b+b*c+c*a
 if P%3!=0:return []
 f=[]
 for t in range(7*a+1):
  if any((i*7-t)%3 for i in (a,b,c)):continue
  M=[(2*x*y+29*t-4*P//3) for x,y in ((b,c),(a,c),(a,b))]
  if any(m<0 or m%3 or not((allowed(i)[t]>>(m//3))&1) for m,i in zip(M,(a,b,c))):continue
  f.append(t)
 return f
if __name__=='__main__':
 res={(a,b,99-a-b):t for a in range(1,34) for b in range(a,1+(99-a)//2) if (t:=get(a,b,99-a-b))}
 print(len(res),min(a for a,b,c in res),max(c for a,b,c in res));print([x for x in res if min(x)<=10 or max(x)>=48]);print(res.get((33,33,33)))
