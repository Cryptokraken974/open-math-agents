"""Exact low-degree census for the two minimal transitive actions on the 84 outer labels."""
import ast
import collections
import itertools
import json
import sys
from pathlib import Path

F = list((a,b) for a,b in itertools.combinations(range(14),2) if a//2 != b//2)
sets = [set(p) for p in F]
def mask(I): return sum(1<<i for i in I)
def image(A,x):
    v=0
    while x:
        b=x&-x
        v ^= A[b.bit_length()-1]
        x-=b
    return v
def edge_orbits(gens):
    G = [[F.index(tuple(sorted((p[a]-1,p[b]-1)))) for a,b in F] for p in gens]
    unseen=set(itertools.combinations(range(84),2))
    matrices=[]
    while unseen:
        p=min(unseen); seen={p};todo=[p]
        while todo:
            a,b=todo.pop()
            for g in G:
                x=tuple(sorted((g[a],g[b])))
                if x not in seen:seen.add(x);todo.append(x)
        unseen-=seen
        A=[0]*84
        for a,b in seen:A[a]|=1<<b;A[b]|=1<<a
        assert len({x.bit_count() for x in A})==1
        matrices.append(A)
    return matrices
def examine(gens,wanted=18):
    orb=edge_orbits(gens)
    D=[mask(j for j,y in enumerate(sets) if len(x&y)%2) for x in sets]
    weights=[A[0].bit_count() for A in orb]
    cross=[[image(a,b[0])^image(b,a[0]) for b in orb] for a in orb]
    lin=[a[0]^image(a,a[0]) for a in orb]
    hist=collections.Counter();example={}
    def search(start,sel,w,r):
        if r==D[0]:
            H=[0]*84
            for i in sel:H=[x^y for x,y in zip(H,orb[i])]
            assert all(x.bit_count()==w and (image(H,x)^x)==z for x,z in zip(H,D))
            hist[w]+=1
            example[w]=H
        for i in range(start,len(orb)):
            if w+weights[i]>wanted:continue
            d=lin[i]
            for j in sel:d ^= cross[i][j]
            search(i+1,sel+[i],w+weights[i],r^d)
    search(0,[],0,0)
    return hist,example
if __name__=='__main__':
    groups=ast.literal_eval(Path(sys.argv[1]).read_text())
    for i,g in enumerate(groups):
        hist,ex=examine(g)
        print(i,dict(sorted(hist.items())))
        if ex and len(sys.argv)>2:
            H=ex[min(ex)]
            Path(sys.argv[2]).write_text(json.dumps([(i,j) for i,j in itertools.combinations(range(84),2) if H[i]&(1<<j)]))
