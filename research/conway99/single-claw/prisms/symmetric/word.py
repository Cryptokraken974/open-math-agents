from itertools import combinations,permutations
from collections import Counter
def match(els):
 if not els:yield ();return
 a,*rest=els
 for i,b in enumerate(rest):
  for tail in match(rest[:i]+rest[i+1:]):
   yield ((a,b),)+tail
M=list(match(list(range(6))))
fac=next(q for q in combinations(range(15),5) if len(set(sum((M[i] for i in q),())))==15)
patterns=[(q,c) for q,m in enumerate(M) if q not in fac for c in permutations(range(3))]
words=[[next(c[i] for i,e in enumerate(M[q]) if j in e) for j in range(6)] for q,c in patterns]
def block(v,w):
 return [i for i,row in enumerate(words) if row[v]==w]
G=[block(i,c) for i in range(6) for c in range(3)]
def candidates(k):
 g=G[k]
 bits=lambda s:sum(1<<i for i in s)
 tests={bits(i for i,x in enumerate(g) if x in h) for j,h in enumerate(G) if j//3!=k//3}
 tests=sorted([(x,x.bit_count()//2) for x in tests],key=lambda p:p[1])
 out=[]
 for z in combinations(range(1,20),10):
  m=bits(z)
  if all((m&x).bit_count()==n for x,n in tests):
   out.append(bits(g[i] for i in z))
 return out
if __name__=='__main__':
 import json
 print(fac,flush=True)
 sets=[candidates(k) for k in range(18)]
 print(list(map(len,sets)),flush=True)
 open('signed.json','w').write(json.dumps({'rows':words,'sets':sets}))
