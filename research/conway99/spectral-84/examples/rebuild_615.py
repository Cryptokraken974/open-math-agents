"""Build and check the 615-edge packing, using only the Python standard library.
With an optional JSON path, also require equality with that saved edge list.
"""
from collections import Counter
from itertools import combinations, product
import json,sys
from pathlib import Path

# Label 24*j+i is (u,j), where u is the i-th tuple in this list and 0<=j<4.
coords=list(product(range(2),range(2),range(2),range(3)))
index={p:i for i,p in enumerate(coords)}
def multiply(x,y):
    j,i=divmod(x,24)
    k,l=divmod(y,24)
    a,b,c,d=coords[i]
    A,B,C,D=coords[l]
    if j%2:
        A,B,C,D=(B+C)%2,(A+C)%2,C,(-D)%3
    carry=int(j+k>=4)
    return 24*((j+k)%4)+index[((a+A)%2,(b+B+carry)%2,(c+C+carry)%2,(d+D)%3)]

generators=(37,76,47,80,41,92,60,69,13,14,24,81)
edges={tuple(sorted((x,multiply(x,s)))) for x in range(96) for s in generators}
assert len(edges)==576 and all(x<y for x,y in edges)
for x,y in ((3,21),(4,22),(5,23),(6,12),(7,13),(8,14),(51,69),(52,70),(53,71),(54,60),(55,61),(56,62)):
    edges.add((x,y))
for y,neighbors in ((96,(2,5,20,23,32,35,38,41)),(97,(55,58,61,64,73,76,91,94,96)),(98,(0,3,18,21,72,75,90,93,96,97))):
    edges.update((x,y) for x in neighbors)
assert len(edges)==615
if len(sys.argv)>1:
    raw=json.loads(Path(sys.argv[1]).read_text())
    assert len(raw)==615 and {tuple(sorted(e)) for e in raw}==edges
adj=[set() for _ in range(99)]
for x,y in edges:
    adj[x].add(y);adj[y].add(x)
hist={True:Counter(),False:Counter()}
for x,y in combinations(range(99),2):
    adjacent=y in adj[x]
    cn=len(adj[x]&adj[y])
    assert cn<=2-int(adjacent),(x,y,cn)
    hist[adjacent][cn]+=1
print('edges',len(edges),'degree counts',dict(sorted(Counter(map(len,adj)).items())))
print('common-neighbor counts on edges',dict(sorted(hist[True].items())))
print('common-neighbor counts on nonedges',dict(sorted(hist[False].items())))
def slack(x,y):
    return 2-int(y in adj[x])-len(adj[x]&adj[y])
eligible=[(x,y) for x,y in combinations(range(99),2)
          if y not in adj[x] and slack(x,y) and
          all(slack(x,w) for w in adj[y]) and all(slack(y,w) for w in adj[x])]
assert not eligible
print('Every one of the 4,236 possible edge additions violates a common-neighbor cap.')
