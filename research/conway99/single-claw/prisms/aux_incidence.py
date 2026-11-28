from aux_matchings import M
from itertools import permutations
from collections import Counter
edges=sorted(set(sum(M,())))
ms=[set(edges.index(e) for e in m) for m in M]
def rec(xs,left,k):
 if k==15:
  if max(left)==0:yield xs
  return
 for n in range(min(left[e] for e in ms[k])+1):
  L=tuple(a-n*(i in ms[k]) for i,a in enumerate(left))
  if not any(L[e] and not any(e in m for m in ms[k+1:]) for e in range(15)):
   yield from rec(xs+(n,),L,k+1)
def images(xs):
 for p in permutations(range(6)):
  order=[M.index(tuple(sorted(tuple(sorted([p[a],p[b]])) for a,b in m))) for m in M]
  yield tuple(xs[i] for i in order)
def all_types():
 profiles=set(rec((),(2,)*15,0)); count=len(profiles); reps=[]
 while profiles:
  x=min(profiles); copies=set(images(x)); profiles-=copies; reps.append((x,len(copies)))
 return count,reps
if __name__=='__main__':print(all_types())
