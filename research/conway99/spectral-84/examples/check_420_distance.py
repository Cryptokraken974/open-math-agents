"""Find the maximum set of mutually compatible unchanged-neighborhood states
for the specified 84-vertex signed Conway outer packing. No packages required.
An unchanged vertex retains all original incident edges; the exact completion
would give it two more. The four missing inner labels determine those pairs.
"""
import itertools, json, sys
from collections import Counter
from functools import lru_cache
labels=[p for p in itertools.combinations(range(14),2) if p[0]//2!=p[1]//2]
rows=[set() for p in labels]
for u,v in json.load(open(sys.argv[1])):
 assert 0<=u<84 and 0<=v<84 and u!=v and v not in rows[u]
 rows[u].add(v);rows[v].add(u)
assert all(len(r)==10 for r in rows)
assert all(len(rows[u]&rows[v])+int(v in rows[u])+len(set(labels[u])&set(labels[v]))<=2 for u,v in itertools.combinations(range(84),2))
states=[]
for x, p in enumerate(labels):
 residual=[2-int(i in p)-int((i^1) in p)-sum(i in labels[z] for z in rows[x]) for i in range(14)]
 assert min(residual)>=0 and sum(residual)==4
 # Enumerate all pairs directly. No tuple ordering convention is needed.
 options=[]
 for y,z in itertools.combinations((i for i in range(84) if i!=x and i not in rows[x]),2):
  if all(int(i in labels[y])+int(i in labels[z])==residual[i] for i in range(14)):options.append((y,z))
 for y,z in options:states.append((x, frozenset(rows[x]|{y,z})))
g=[0]*len(states)
for i,j in itertools.combinations(range(len(states)),2):
 x,N=states[i];y,M=states[j]
 if x!=y and (y in N)==(x in M) and len(N&M)+int(y in N)+len(set(labels[x])&set(labels[y]))==2:
  g[i]|=1<<j;g[j]|=1<<i
# Exact maximum clique by recursion with a proper greedy coloring of each
# candidate set. In any color class a clique can use at most one vertex.
best=();calls=0
def search(chosen,candidates):
 global best,calls
 calls+=1
 if len(chosen)>len(best):best=chosen
 order=[];bounds=[];uncolored=candidates;col=0
 while uncolored:
  col+=1;eligible=uncolored
  while eligible:
   bit=eligible&-eligible;node=bit.bit_length()-1
   uncolored-=bit;eligible &= ~(bit|g[node]);order.append(node);bounds.append(col)
 for node,k in zip(reversed(order),reversed(bounds)):
  if len(chosen)+k<=len(best):return
  search(chosen+(node,),candidates&g[node]);candidates^=1<<node
search((),(1<<len(states))-1)
assert all(g[i]>>j&1 for i,j in itertools.combinations(best,2))
print(f'{len(states)} possible states, maximum clique {len(best)}, {calls} recursion nodes')
print(f'At least {(85-len(best))//2} old edges lost on the same fixed outer labels.')
# An independent maximal-clique enumeration does not use a coloring bound.
def vertices(bits):
 while bits:
  bit=bits&-bits;bits-=bit;yield bit.bit_length()-1
maximal=Counter()
def bron_kerbosch(size, P, X):
 if not (P|X):
  maximal[size]+=1;return
 pivot=max(vertices(P|X),key=lambda v:(P&g[v]).bit_count())
 for v in vertices(P&~g[pivot]):
  bron_kerbosch(size+1,P&g[v],X&g[v])
  P ^= 1<<v; X |= 1<<v
bron_kerbosch(0,(1<<len(states))-1,0)
assert max(maximal)==len(best)
print('Independent maximal-clique histogram:',sorted(maximal.items()))
