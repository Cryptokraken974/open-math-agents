"""Check the two complementary induced subgraphs at every three-axis choice of one root."""
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'triangle-tiling'))
from controls import ternary, verify_graph

G = ternary()
k = verify_graph(G)
root = 0
neighbors = G[root]
axes = sorted({tuple(sorted((v, next(iter(neighbors & G[v]))))) for v in neighbors})
axis = {v: i for i, pair in enumerate(axes) for v in pair}
outer = set(range(len(G))) - {root} - neighbors
tags = {v: {axis[p] for p in neighbors & G[v]} for v in outer}
checked = 0
for triple in combinations(range(len(axes)), 3):
    chosen = set(triple)
    A = {x for x in outer if tags[x] <= chosen}
    B = {x for x in outer if tags[x].isdisjoint(chosen)}
    a, b = len(chosen), len(axes) - len(chosen)
    assert len(A) == 2*a*(a-1) and len(B) == 2*b*(b-1)
    for group, opposite, count in ((A, B, b), (B, A, a)):
        for x in group:
            assert len(G[x] & opposite) - len(G[x] & group) == 4*count-k+2
    checked += 1
print('Verified complementary neighbor identities on', checked, 'partitions at one root of the 243-vertex graph.')
