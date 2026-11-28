from itertools import combinations, permutations,product
C=list(combinations(range(5), 2))
def induced():
 features=[]
 for S in range(1<<10):
  g=[0]*7
  for p,(i,j) in enumerate(C):
   if S>>p&1: g[i]|=1<<j;g[j]|=1<<i
  if any((g[i]&g[j]).bit_count()+((g[i]>>j)&1)>2 for i,j in C):continue
  masks=[m for m in range(32) if m.bit_count()>=3 and all(not(g[i]&m) for i in range(5) if (m>>i)&1)]
  for m1,m2 in combinations(masks,2):
   if (m1&m2).bit_count()>2:continue
   y=g.copy();y[5],y[6]=m1,m2
   for i in range(5):y[i]|=((m1>>i)&1)<<5|((m2>>i)&1)<<6
   if not all(q.bit_count()>=3 for q in y):continue
   if any((y[i]&y[j]).bit_count()+((y[i]>>j)&1)>2 for i,j in combinations(range(7),2)):continue
   features.append(y)
 return features
if __name__=='__main__':
 from collections import Counter
 f=induced();print(len(f))
 print(Counter(tuple(sorted(r.bit_count() for r in g)) for g in f))
 print(f[:3])
