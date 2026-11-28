"""For every missing edge, test the smallest number of old-edge deletions needed
to admit it. Each forbidden diamond or K_{2,3} in G+e must lose one of its old edges."""
from itertools import combinations
from collections import Counter
import json,sys
E=set(tuple(pair) for pair in json.load(open(sys.argv[1])))
n=99
G=[set() for i in range(n)]
for a,b in E:G[a].add(b);G[b].add(a)
def edge(a,b):return min(a,b),max(a,b)
def cuts(u,v):
 q=edge(u,v);rows=set()
 G[u].add(v);G[v].add(u)
 pairs={q}|{edge(u,x) for x in G[v] if u!=x}|{edge(v,x) for x in G[u] if v!=x}
 for x,y in pairs:
  pts=G[x]&G[y]
  if y in G[x] and len(pts)>=2:
   for c in combinations(pts,2):
    H=frozenset([edge(x,y)]+[edge(w,z) for w in (x,y) for z in c]); assert q in H
    rows.add(H-{q})
  if len(pts)>=3:
   for c in combinations(pts,3):
    H=frozenset(edge(w,z) for w in (x,y) for z in c); assert q in H
    rows.add(H-{q})
 G[u].remove(v);G[v].remove(u)
 return rows
def hit(rows,cap):
 if not rows:return []
 if not cap:return None
 # Bound by disjoint obstruction edge sets.
 used=set();cnt=0
 for r in sorted(rows,key=len):
  if not used.intersection(r):used.update(r);cnt+=1
 if cnt>cap:return None
 r=min(rows,key=len)
 freq=Counter(a for q in rows for a in q)
 for a in sorted(r,key=lambda x:-freq[x]):
  sub=hit([t for t in rows if a not in t],cap-1)
  if sub is not None:return [a]+sub
 return None
outs=[]
for u,v in combinations(range(n),2):
 if (u,v) in E:continue
 rows=cuts(u,v);hs=hit(rows,3)
 if hs is not None:outs.append(([u,v],hs))
print('At most three original edge removals suffice on',len(outs),'nonedges. First:',outs[:2],flush=True)
if outs:
 assert min(len(x[1]) for x in outs)>=3
