from itertools import combinations
from collections import Counter
from functools import lru_cache
import math
A=((0,1),(2,3),(4,5))
V=range(12)
edges=list(combinations(V,2)); trip={t:i for i,t in enumerate(combinations(V,3))}
@lru_cache(None)
def syndrome(tr):
    s=0
    for a,b in combinations(tr,2):
        for xyz in combinations(sorted(a+b),3):
            s ^= 1<<trip[xyz]
    return s
def matching(tr): return len(set(sum(tr,())))==6
fails=Counter(); exs={}
num=0
for B in combinations(edges,3):
    if not matching(B) or len(set(A)&set(B))>=2: continue
    num+=1
    orig=sorted((A,B)); sig=syndrome(A)^syndrome(B); combined=A+B; seen=set()
    for ii in combinations(range(1,6),2):
        ids={0,*ii}; C=tuple(sorted(combined[i] for i in ids));D=tuple(sorted(combined[i] for i in range(6) if i not in ids))
        dest=tuple(sorted((C,D)))
        if dest in seen:continue
        seen.add(dest)
        if list(dest)==orig or not matching(C) or not matching(D): continue
        if syndrome(C)^syndrome(D)==sig:
            typ=len(set().union(*(set(e) for e in combined))),len(set(A)&set(B))
            fails[typ]+=1
            exs[typ]=A,B,C,D
assert num == 13778 and not fails
print(f"Two erasures: {num} normalized original pairs; no alternate pair has the same syndrome.")
