"""Verify all reverse inclusions by a distinct Euler-product sieve and exact image lookup."""
from pathlib import Path
import ast,re
from array import array
from collections import defaultdict
def rows(file):
    return {name: set(ast.literal_eval(lit)) for name,lit in re.findall(r'def (row\d+|bad11) : List Nat := (\[[^\n]*\])',Path(file).read_text())}
jobs=[]
for f in ['GateCore.lean','Gap3.lean','Gap9.lean']:
    r=rows(f)
    for i in sorted(int(k[3:]) for k in r if k.startswith('row')):
        pre='bad11' if f=='GateCore.lean' and i==12 else f'row{i-1}'
        if pre in r:jobs.append((f,i,r[pre],r[f'row{i}']))
    if 'bad11' in r:assert r['bad11']==r['row11']-{120}
targets=set.union(*(pre for _,_,pre,_ in jobs))
# For odd x, x <= phi(x)^2 (OddBound.lean), so no preimage is missed.
limit=max(targets)**2
phi=array('I',range(limit+1))
for p in range(2,limit+1):
    if phi[p]==p:
        for j in range(p,limit+1,p):phi[j]-=phi[j]//p
lookup=defaultdict(list)
for j in range(1,limit+1,2):
    if phi[j] in targets:lookup[phi[j]].append(j)
for file,i,pre,post in jobs:
    computed={j-2*i+1 for t in pre for j in lookup[t] if j>=2*i-1}
    assert computed==post,(file,i)
print('verified',len(jobs),'exact reverse transitions; all odd inputs checked through',limit)
