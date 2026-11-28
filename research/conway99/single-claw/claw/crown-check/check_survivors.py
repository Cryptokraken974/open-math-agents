"""Apply the trace and triangle conditions to exact characteristic polynomials."""
import itertools as it,json,sys
from pathlib import Path
from collections import Counter
import sympy as sy
A=[(i,j,c) for i,j in it.permutations(range(7),2) for c in range(2)]
ids={a:i for i,a in enumerate(A)}
baseline=sy.zeros(84)
for a,b in it.combinations(range(84),2):
 i,j,c=A[a];k,l,d=A[b]
 if i==k or l==j or (k==j and i==l and c==d):baseline[a,b]=baseline[b,a]=1

def power_sum(poly):
    coef=poly.monic().all_coeffs()[1:]+[0]*3
    c1,c2,c3=coef[:3]
    return -c1,-c1**3+3*c1*c2-3*c3

def admissible(G):
    u,t=sy.symbols('u t')
    factors=sy.factor_list(G.charpoly(u).as_expr())[1]
    seen={(12,12**3)}
    for f,e in factors:
        if f==u-22:assert e==1;continue
        parts=sy.factor_list(f.subs(u,10-t*t-t))[1]
        assert all(m==1 for _,m in parts)
        sums=[power_sum(sy.Poly(q,t)) for q,m in parts]
        if len(sums)==1:
            if e%2:return False
            choices=[tuple(a*e//2 for a in sums[0])]
        else:
            assert len(sums)==2
            choices=[tuple(j*a+(e-j)*b for a,b in zip(*sums)) for j in range(e+1)]
        seen={(x+a,y+b) for x,y in seen for a,b in choices}
    return (0,840) in seen

for path in sys.argv[1:]:
    input=json.loads(Path(path).read_text())
    for sup,mate in input:
        seen=Counter();seq=[]
        for i,j in map(tuple,sup):
            k=seen[i,j];seen[i,j]+=1;seq.extend([ids[i,j,k],ids[j,i,k]])
        g=baseline.copy()
        for i in range(len(seq)):g[seq[i],seq[i^1]]=0
        for i,j in enumerate(mate):g[seq[i],seq[j]]=1
        assert not admissible(g),(sup,mate)
    print(Path(path).name,'excluded',len(input))
