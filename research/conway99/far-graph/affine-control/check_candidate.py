"""Check an explicit Conway triangle packing and its reconstructed edge failures."""
import json, sys
from itertools import combinations
from collections import Counter
from pathlib import Path
def check_candidate(path):
 data=json.loads(Path(path).read_text())
 V=[(i,j) for i,j in combinations(range(14),2) if i//2!=j//2]
 ix={v:i for i,v in enumerate(V)}
 near=[set() for x in V]
 times=Counter()
 for triangle in data['triangles']:
  t=[tuple(e) for e in triangle]
  assert len(set(sum(t,())))==6
  for v in t: times[v]+=1
  for u,v in combinations(t,2):
   i,j=ix[u],ix[v];assert j not in near[i]
   near[i].add(j);near[j].add(i)
 assert set(times.values())=={5} and len(times)==84
 neigh=[n.copy() for n in near]; stars=set()
 for t in combinations(range(14),3):
  side=[tuple(q for q in t if q!=p) for p in t]
  idx=[ix.get(e) for e in side]
  res=[0 if qi is None else 2-int((p^1) in q)-sum(p in V[j] for j in near[qi]) for p,q,qi in zip(t,side,idx)]
  for a,b,c in [(0,1,2),(0,2,1),(1,2,0)]:
   s=res[a]+res[b]-res[c];assert s in (0,2)
   if s:
    i,j=idx[a],idx[b]; assert i is not None and j is not None
    stars.add(tuple(sorted((side[a],side[b]))));neigh[i].add(j);neigh[j].add(i)
 assert stars=={tuple(sorted(tuple(e) for e in xy)) for xy in data['control_star_edges']}
 assert len(stars)==84 and all(len(n)==12 for n in neigh)
 for i,uv in enumerate(V):
  for p in range(14):assert sum(p in V[j] for j in neigh[i])==2-int(p in uv or (p^1) in uv)
 pairs=[(i,j) for i,j in combinations(range(84),2) if j not in neigh[i] and not set(V[i])&set(V[j])]
 hist=Counter(len(neigh[i]&neigh[j]) for i,j in pairs)
 assert len(pairs)==2142
 print('Recovered star edges:',len(stars),'Counts by number of common neighbors:',dict(sorted(hist.items())))
 print('Disjoint nonedges with fewer than two common neighbors:',hist[0]+hist[1])
 # Direct bipartite incidence check on the 60-vertex far subgraph.
 fi=[i for i,v in enumerate(V) if v[0]>=2]
 far=[{j for j,y in enumerate(fi) if y in neigh[x]} for x in fi]
 assert all(len(r)==8 for r in far)
 return far
if __name__=='__main__':check_candidate(sys.argv[1])
