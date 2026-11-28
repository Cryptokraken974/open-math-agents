import itertools,sympy as s, json
from pathlib import Path
arcs=[(i,j,c) for i,j in itertools.permutations(range(7),2) for c in range(2)]
n=len(arcs)
D=s.zeros(n)
for a,b in itertools.combinations(range(n),2):
 i,j,c=arcs[a];k,l,d=arcs[b]
 if i==k or l==j or (k==j and i==l and c==d):D[a,b]=D[b,a]=1
K=41*s.eye(n)+8*s.ones(n)-4*D
q=K.inv(method='DM')
den=int(s.ilcm(*(v.q for v in q)))
data=[[int(den*q[i,j]) for j in range(n)] for i in range(n)]
Path(__file__).with_name('inv.json').write_text(json.dumps([den,data]))
assert s.Matrix(data)*K==den*s.eye(n)
print(den,flush=True)
