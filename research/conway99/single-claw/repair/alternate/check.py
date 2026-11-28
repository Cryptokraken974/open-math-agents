from pathlib import Path
from itertools import combinations
from collections import Counter
import json
p=Path(__file__).parent
base={tuple(map(int,line.split())) for line in (p/'partial-84.txt').read_text().splitlines()}
assert len(base)==504
w=json.loads((p/'best-repair.json').read_text())
drop=set(map(tuple,w['deleted']));add=set(map(tuple,w['added']))
assert drop<=base and len(drop)==55 and add.isdisjoint(base)
new=(base-drop)|add
rows=[set() for _ in range(84)]
for i,j in new:
 assert 0<=i<j<84
 rows[i].add(j);rows[j].add(i)
hist=Counter((j in rows[i])+len(rows[i]&rows[j]) for i,j in combinations(range(84),2))
assert max(hist)<=2 and sum(hist.values())==3486
print('Deleted',len(drop),'added',len(add),'edges',len(new),'pair-score histogram',sorted(hist.items()))
