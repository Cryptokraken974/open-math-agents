"""Enumerate the small cliques of mate blocks that give a possible labeling of D."""
from itertools import combinations
import sys
from pathlib import Path
from recognize import parameters,read,schur

def enumerate_labels(D,sets):
    n=len(D);k,r,t,b,rank=parameters(n);L=3*(r+1);nstar=k-2
    K=[[b+t*(r*int(i==j)-int(j in D[i])) for j in range(n)] for i in range(n)]
    ax=[[b-t*int(i in v) for i in range(n)] for v in sets]
    rk,p,vs,met=schur(K,ax)
    if rk!=rank:return []
    valid=[j for j in range(len(vs)) if L*met[j][j]==p*(L*(t*r+b)-2*t)]
    S=[sets[vs[j]] for j in valid]
    f=lambda i,j: L*met[valid[i]][valid[j]]
    blocks=[(i,j) for i,j in combinations(range(len(S)),2) if not S[i]&S[j] and f(i,j)==p*(L*(b-t)-2*t)]
    E=[0]*len(blocks)
    for i,j in combinations(range(len(blocks)),2):
        if all(len(S[x]&S[y])==1 and f(x,y)==p*(L*b-2*t) for x in blocks[i] for y in blocks[j]):
            E[i]|=1<<j;E[j]|=1<<i
    sol=[];nodes=0
    def visit(chosen,avail):
        nonlocal nodes
        nodes+=1
        if 2*len(chosen)==nstar:
            ss=[S[i] for j in chosen for i in blocks[j]]
            membership=[tuple(i for i,s in enumerate(ss) if x in s) for x in range(n)]
            assert all(len(z)==2 and z[0]//2!=z[1]//2 for z in membership)
            assert len(set(membership))==n
            sol.append((ss,membership));return
        while 2*(len(chosen)+avail.bit_count())>=nstar:
            v=avail&-avail;avail^=v;i=v.bit_length()-1
            visit(chosen+[i],avail&E[i])
    visit([],(1<<len(E))-1)
    print('Compatible mate-blocks',len(blocks),'labels per block graph',len(sol),'nodes',nodes)
    return sol

if __name__=='__main__':
    D,S=read(*sys.argv[1:3])
    sol=enumerate_labels(D,S)
    if len(sys.argv)>3:
        sys.path.insert(0,str(Path(sys.argv[3]).resolve()))
        from solve import solve
        k=parameters(len(D))[0];passing=0
        for stars,labels in sol:
            perm=sorted(range(len(D)),key=lambda x:labels[x]);ix={x:i for i,x in enumerate(perm)}
            DD=[{ix[y] for y in D[x]} for x in perm]
            try: g=solve(k,DD)
            except ValueError: g=None
            if g: passing+=1
        print('Labelings passing direct reconstruction',passing,'of',len(sol))
