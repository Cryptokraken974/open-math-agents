"""Exact extension checks on the particular optimum upper-cap subgraph."""
from verify import neighbors, edges, drop
from itertools import combinations
from collections import Counter
a=neighbors(edges-set(drop))
n=len(a)
s=[[int(j in a[i])+len(a[i]&a[j]) for j in range(n)] for i in range(n)]
available=[]
for u,v in combinations(range(n),2):
    if v in a[u] or s[u][v]>=2:
        continue
    if any(s[v][z]>=2 for z in a[u]) or any(s[u][z]>=2 for z in a[v]):
        continue
    available.append((u,v))
potential=[sum(i in edge for edge in available) for i in range(n)]
print('Cap-preserving individual additions:',len(available))
print('Base edges plus all individual additions:',449+len(available))
print('Degree deficiency histogram:',dict(sorted(Counter(12-len(row) for row in a).items())))
blocked=[(i,len(a[i]),potential[i]) for i in range(n) if len(a[i])+potential[i]<12]
print('Vertices unable to return to degree 12:',len(blocked))
print('First five (vertex,degree,additional choices):',blocked[:5])
