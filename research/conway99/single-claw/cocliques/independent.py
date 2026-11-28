"""Independent cover verification using Z3, and an independent neighborhood replay."""
from pathlib import Path
from itertools import combinations
import subprocess, tempfile, collections, json, functools
from cyclic import trans,mask
from local import solve
from group_designs import gens

def generated_orbit(seed, perms):
    visited={seed}; stack=[seed]
    while stack:
        item=stack.pop()
        for g in perms:
            image=frozenset(g[x] for x in item)
            if image not in visited:
                stack.append(image);visited.add(image)
    return visited

def feasibility(perms):
    uncovered=set(map(frozenset,combinations(range(22),4)))
    pair=collections.defaultdict(list); triple=collections.defaultdict(list);count=0
    while uncovered:
        o=generated_orbit(next(iter(uncovered)),perms);uncovered-=o
        if len(o)>77:continue
        pairs=collections.Counter(t for b in o for t in combinations(sorted(b),2))
        triples=[t for b in o for t in combinations(sorted(b),3)]
        if max(pairs.values())>2 or len(set(triples))<len(triples):continue
        for p,w in pairs.items():pair[p].extend([count]*w)
        for t in triples:triple[t].append(count)
        count+=1
    lines=['(set-logic QF_FD)']+[f'(declare-const v{i} Bool)' for i in range(count)]
    seen=set()
    for p in combinations(range(22),2):
        ids=tuple(sorted(pair[p]))
        if ids in seen:continue
        seen.add(ids)
        if len(ids)<2:return 'unsat'
        z=' '.join('v'+str(x) for x in ids)
        lines.extend([f'(assert ((_ at-most 2) {z}))',f'(assert ((_ at-least 2) {z}))'])
    seen=set()
    for L in triple.values():
        ids=tuple(sorted(L))
        if len(ids)<2 or ids in seen:continue
        seen.add(ids);z=' '.join('v'+str(x) for x in ids)
        lines.append(f'(assert ((_ at-most 1) {z}))')
    lines.append('(check-sat)')
    return subprocess.run(['z3','-in','-T:100'],input='\n'.join(lines),capture_output=True,text=True).stdout.strip()

def csp_check():
    for d,reps in enumerate(json.loads(Path('designs.json').read_text())):
        blocks=[trans(b,1,j) for i,b in enumerate(reps) for j in range(11 if i==0 else 22)]
        L=[mask(b) for b in blocks];P={b:i for i,b in enumerate(blocks)}
        domain={}
        for a,m in [(0,11),(11,22),(33,22),(55,22)]:
            answers,_=solve(L,a,10**9)
            for q in range(m):
                domain[a+q]=[mask(P[trans(blocks[j],1,q)] for j in row) for row in answers]
        def compatible(i,x,j,y):
            e=(x>>j)&1
            return e==(y>>i)&1 and (x&y).bit_count()+(L[i]&L[j]).bit_count()+e==2
        # Synchronous pruning (the C++ implementation uses immediate updates).
        while all(domain.values()):
            new={i:[x for x in D if all(any(compatible(i,x,j,y) for y in E)
                    for j,E in domain.items() if j!=i)] for i,D in domain.items()}
            assert any(len(domain[k])!=len(new[k]) for k in domain)
            domain=new
        print('cyclic',d,'empty domain', min(k for k,D in domain.items() if not D),flush=True)

if __name__=='__main__':
 import sys
 if len(sys.argv)>1 and sys.argv[1]=='csp':csp_check()
 else:
  for i,n,g in gens():
   ans=feasibility(g)
   print(i,ans,flush=True)
   assert ans==('sat' if i==1 else 'unsat')
