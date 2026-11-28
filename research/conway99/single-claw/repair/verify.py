"""Exact short controls for the distance of the 210-failure candidate to the pair caps."""
from pathlib import Path
from itertools import combinations
from collections import Counter
import sys, json
here=Path(__file__).resolve().parent
edges={tuple(sorted(map(int,line.split()))) for line in (here/'../constructions/partial-84.txt').read_text().splitlines()}
assert len(edges)==504
def neighbors(es):
    a=[set() for _ in range(84)]
    for i,j in es:
        assert 0<=i<j<84
        a[i].add(j);a[j].add(i)
    return a
a=neighbors(edges)
assert set(map(len,a))=={12}
def score_hist(a):
    return Counter(len(a[x]&a[y]) + (y in a[x]) for x,y in combinations(range(84),2))
assert score_hist(a)=={1:1155,2:2121,3:189,4:21}
seen=set()
witnesses=json.loads((here/'dual.json').read_text())
for desc in witnesses['weights']:
    i,j=desc['pair']
    w=[{(i,j)}] if (i,j) in edges else []
    w.extend({tuple(sorted((i,z))),tuple(sorted((j,z)))} for z in sorted(a[i]&a[j]))
    triple=desc['paths'];assert len(set(triple))==len(triple)==3
    used=set.union(*(w[i] for i in triple))
    assert not seen & used
    seen.update(used)
assert len(witnesses['weights'])==49
drop=[tuple(sorted(edge)) for edge in json.loads((here/'drop.json').read_text())]
assert len(drop)==len(set(drop))==55 and set(drop)<=edges
after=score_hist(neighbors(edges-set(drop)))
assert max(after)<=2
print('All 3486 pair counts verified; 49 edge-disjoint obstructions proved.')
print('55 listed removals suffice to meet both upper caps; remaining edges: 449.')
print('Pair histogram after deletion:',dict(sorted(after.items())))
