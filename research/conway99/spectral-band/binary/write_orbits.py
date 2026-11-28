from itertools import combinations
from ast import literal_eval
from collections import Counter
V=[tuple(x) for x in combinations(range(14),2) if x[0]//2!=x[1]//2]
Gs=literal_eval(open('minimal-groups.txt').read())
for ig,G in enumerate(Gs):
 gens=[[V.index(tuple(sorted((g[a]-1,g[b]-1)))) for a,b in V] for g in G]
 pairs=set(combinations(range(84),2));O=[]
 while pairs:
  x=min(pairs);orb={x};todo=[x]
  while todo:
   a,b=todo.pop()
   for g in gens:
    t=tuple(sorted([g[a],g[b]]))
    if t not in orb:orb.add(t);todo.append(t)
  pairs-=orb;rows=[0]*84
  for a,b in orb:rows[a]^=1<<b;rows[b]^=1<<a
  O.append(rows)
 assert all(all(r.bit_count()==o[0].bit_count() for r in o) for o in O)
 print(ig,len(O), Counter(o[0].bit_count() for o in O))
 with open('orbit'+str(ig)+'.dat','w') as f:
  print(len(O),file=f)
  for rows in O:print(*(f'{r%(1<<64)} {r>>64}' for r in rows),file=f)
