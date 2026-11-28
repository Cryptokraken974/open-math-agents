"""Independently derive all pointed lifts from the GAP transgrp degree-20 generators.

Optional input: directory containing the five trans20*.grp[.gz] files.
Output contains duplicate isomorphic actions when different orbits give the
same fiber action. No abstract subgroup conjugacy or external algebra system.
"""
from pathlib import Path
from itertools import combinations
from collections import deque, Counter
import re, gzip, sys

def catalog(directory):
    def read(name):
        base = Path(directory) / name
        return base.read_text() if base.is_file() else gzip.decompress(Path(str(base)+'.gz').read_bytes()).decode()
    sizes = re.search(r'TRANSSIZES\[20\]:=\[([\s\d,]+)\]', read('trans20.grp')).group(1)
    sizes = list(map(int, sizes.split(',')))
    rows = []
    for c in 'abcd':
        data = read('trans20'+c+'.grp').split('TRANSPROPERTIES')[0]
        for text, name in re.findall(r'\[\s*((?:\([^)]*\)\s*,?\s*)+),?\s*"([^"]+)"\]', data):
            group = []
            for gen in re.split(r'\)\s*,\s*(?=\()',text):
                perm=list(range(20))
                for cycle in re.findall(r'\(([\d,\s]+)\)?',gen):
                    v=[int(x)-1 for x in cycle.split(',')]
                    for i,x in enumerate(v):perm[x]=v[(i+1)%len(v)]
                assert set(perm)==set(range(20))
                group.append(tuple(perm))
            index = int(re.match(r't20n(\d+)$',name)[1]);assert index==len(rows)+1
            rows.append((sizes[index-1], group))
    assert len(rows)==len(sizes)==1117
    return rows

def comp(a,b):return tuple(a[x] for x in b)

def invert(p):
    r=[0]*20
    for i,j in enumerate(p):r[j]=i
    return tuple(r)

def schreier(gens, x):
    ident=tuple(range(20));t={x:ident};queue=[x]
    for y in queue:
        for g in gens:
            z=g[y]
            if z not in t:
                t[z]=comp(g,t[y]);queue.append(z)
    inv={y:invert(v) for y,v in t.items()}
    gs={comp(inv[g[y]],comp(g,v)) for y,v in t.items() for g in gens}
    gs.discard(ident)
    return tuple(gs)

def orbits(gens, domain):
    left=set(domain)
    while left:
        start=min(left);q=[start];left.remove(start)
        for y in q:
            for g in gens:
                z=g[y]
                if z in left:left.remove(z);q.append(z)
        yield tuple(sorted(q))

def transform(g, subset):
    return tuple(sorted(g[x] for x in subset))

def blocks(H,O):
    # Any part containing j is a union of orbits of the point stabilizer H_j.
    j=O[0];pts=schreier(H,j);parts=list(orbits(pts,O))
    need=len(O)//3
    todo=[(j,)]
    for part in parts:
        if j in part:continue
        todo.extend([s+part for s in todo if len(s)+len(part)<=need])
    for s in todo:
        if len(s)!=need:continue
        s=tuple(sorted(s));classes={s};queue=[s];bad=False
        for t in queue:
            for g in H:
                u=transform(g,t)
                if u not in classes:
                    if len(classes)==3 or any(set(u)&set(v) for v in classes):bad=True;break
                    classes.add(u);queue.append(u)
            if bad:break
        if not bad and len(classes)==3:yield s

def lift(gens,B):
    # An element of the 60-point action consists of a block label and
    # a part of the equivariant three-way partition attached to that label.
    start=(0,B);nodes={start};queue=[start]
    for x,U in queue:
        for g in gens:
            y=(g[x],transform(g,U))
            if y not in nodes:nodes.add(y);queue.append(y)
    assert len(nodes)==60
    nodes=sorted(nodes)
    partidx={n:i for i,n in enumerate(nodes)}
    assert all(n[0]==i//3 for i,n in enumerate(nodes))
    return [tuple(partidx[g[x],transform(g,U)] for x,U in nodes) for g in gens]

def main(directory,out):
    ng=na=0
    with open(out,'w') as f:
        for id,(size,G) in enumerate(catalog(directory),1):
            if size%60:continue
            H=schreier(G,0);c=0
            for O in orbits(H,range(1,20)):
                if len(O)%3:continue
                for B in blocks(H,O):
                    c+=1;gs=lift(G,B)
                    print(id,c,len(gs),file=f)
                    for g in gs:print(*g,file=f)
            ng+=bool(c);na+=c
    print(ng,'groups and',na,'actions before deduplicating repeated fibers')

if __name__=='__main__':main(sys.argv[1],sys.argv[2])
