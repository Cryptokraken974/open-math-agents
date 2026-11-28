"""Generate an exact Boolean encoding for the edge-hitting lower bound."""
from pathlib import Path
from itertools import combinations
import json,sys
edges=[tuple(sorted(map(int,s.split()))) for s in Path(sys.argv[1]).read_text().splitlines()];idx={e:i+1 for i,e in enumerate(edges)};n=504;clauses=[]
def lit():
 global n
 n+=1;return n
adj=[set() for _ in range(84)]
for i,j in edges:adj[i].add(j);adj[j].add(i)
def ws(i,j):
 x=[(idx[i,j],)] if (i,j) in idx else []
 x.extend((idx[tuple(sorted((i,k)))],idx[tuple(sorted((j,k)))]) for k in sorted(adj[i]&adj[j]))
 return x
for i,j in combinations(range(84),2):
 for trio in combinations(ws(i,j),3):
  clauses.append([z for walk in trio for z in walk])
def card(a,cap):
 # forward-only totalizer. output entry t is forced if >=t+1 inputs are true.
 if len(a)<=1:return list(a)
 mid=len(a)//2;p=card(a[:mid],cap);q=card(a[mid:],cap);o=[lit() for _ in range(min(cap,len(p)+len(q)))]
 for i,b in enumerate(p):clauses.append([-b,o[i]])
 for j,b in enumerate(q):clauses.append([-b,o[j]])
 for i,u in enumerate(p):
  for j,v in enumerate(q):clauses.append([-u,-v,o[min(len(o)-1,i+j+1)]])
 return o
d=json.loads(Path(sys.argv[2]).read_text());groups=[];used=set()
for w in d['weights']:
 i,j=w['pair'];paths=ws(i,j)
 g=[z for h in w['paths'] for z in paths[h]]
 assert w['weight']==d['denominator'] and not used.intersection(g)
 groups.append(g);used.update(g)
extras=[e for g in groups for e in card(g,7)[1:]]+[e for e in range(1,505) if e not in used]
budget=int(sys.argv[3])-len(groups)
global_count=card(extras,budget+1)
clauses.append([-global_count[budget]])
out=Path(sys.argv[4]);out.write_text(f'p cnf {n} {len(clauses)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in clauses))
