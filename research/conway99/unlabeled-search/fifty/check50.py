"""Usage: python3 check50.py candidate.json path/to/preceding/triangle-tiling/far
candidate.json has valency 14 and a list of ordinary edges in zero-indexed lexicographic order on the fifty pairs.
"""
import json,sys
from pathlib import Path
from erasure import solve as solve_erasure
if len(sys.argv)<2:raise SystemExit(__doc__)
ref=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parent.parent/'triangle-tiling'/'far'
sys.path.insert(0,str(ref));from solve import solve as solve_full
x=json.loads(Path(sys.argv[1]).read_text());k=x.get('valency',14)
if k not in (14,22):raise ValueError('supported valencies: 14 and 22')
n=(k-2)*(k-4)//2-(k-4);D=[set() for i in range(n)]
for i,j in x['edges']:
    if not(0<=i<n and 0<=j<n and i!=j) or j in D[i]:raise ValueError('invalid undirected edge list')
    D[i].add(j); D[j].add(i)
try:G=solve_erasure(k,D,solve_full)
except (ValueError,StopIteration):G=None
if G is None:print('No completion for this induced graph with the specified far labels.')
else:print(json.dumps({'valency':k,'edges':[(i,j) for i,r in enumerate(G) for j in sorted(r) if i<j]}))
