"""Exact characteristic-polynomial band test, after quotienting only verified group automorphisms."""
from collections import defaultdict,Counter
from itertools import combinations
from math import comb
from pathlib import Path
def characteristic(table,S):
    v=[1]+[0]*39;trace=[40];coeff=[1]
    rows=[[table[40*i+s] for s in S] for i in range(40)]
    for k in range(1,41):
        v=[sum(v[y] for y in row) for row in rows]
        trace.append(40*v[0])
        z=-sum(coeff[k-j]*trace[j] for j in range(1,k+1))
        assert z%k==0
        coeff.append(z//k)
    return coeff
def div(poly,a):
    Q=[poly[0]]
    for c in poly[1:-1]:Q.append(a*Q[-1]+c)
    return Q,poly[-1]+a*Q[-1]
def shifts(poly,center,reverse=False):
    a=poly[::-1];return [sum(a[j]*comb(j,h)*(center**(j-h)) for j in range(h,len(a)))*((-1)**(len(a)-1+h) if reverse else 1) for h in range(len(a))]
As=defaultdict(list);ss=defaultdict(set)
for row in Path('aut.txt').read_text().splitlines():
    g,*aut=map(int,row.split());assert sorted(aut)==list(range(40));As[g].append(aut)
for row in Path('rank-survivors.txt').read_text().splitlines():
    g,*S=map(int,row.split());ss[g].add(tuple(sorted(S)))
results=[]
for g in range(1,15):
    table=Path(f'tables/{g}.bin').read_bytes();gens=As[g]
    for a in gens:
        assert all(a[table[40*i+j]]==table[40*a[i]+a[j]] for i in range(40) for j in range(40))
    st=ss[g].copy(); types=band=actual=0
    while st:
        seed=min(st);todo=[seed];orbit={seed}
        while todo:
            S=todo.pop()
            for a in gens:
                o=tuple(sorted(a[j] for j in S))
                if o not in orbit:orbit.add(o);todo.append(o)
        assert orbit<=st;st-=orbit;types+=1
        P=characteristic(table,seed);poly,e=div(P,5);assert e==0
        if min(shifts(poly,3))<0 or min(shifts(poly,-4,True))<0:continue
        Q,e=div(poly,1);Q,f=div(Q,-1);Q,h=div(Q,-1)
        if any([e,f,h]):continue
        band+=1;actual+=len(orbit);results.append((g,*seed))
    print('group',g,'modular orbits',types,'both spectral tests',band,'labeled',actual)
Path('survivors.txt').write_text(''.join(' '.join(map(str,v))+'\n' for v in results))
print('Total surviving group-automorphism orbits',len(results))
