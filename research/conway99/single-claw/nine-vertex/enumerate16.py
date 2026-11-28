"""Enumerate the 17-edge induced graphs on nine points compatible with the support lemma."""
from itertools import combinations
from collections import Counter
import networkx as nx

pc=lambda number: bin(number).count("1")

def valid(g):
    return all(pc((g[i]&g[j])) + bool((g[i]>>j)&1)<=2 for i,j in combinations(range(len(g)),2))

def extensions(g):
    n=len(g)
    for row in range(1<<n):
        if pc(row)>5:continue
        if any(pc((g[i]&row))+((row>>i)&1)>2 for i in range(n)):continue
        if any((pc((g[i]&g[j]))+((g[i]>>j)&1)>=2)
               for i,j in combinations([i for i in range(n) if (row>>i)&1],2)):continue
        yield [v+(((row>>i)&1)<<n) for i,v in enumerate(g)]+[row]

def classify():
    candidates=[]
    for G in nx.graph_atlas_g():
        if len(G)!=7:continue
        g=[sum(1<<j for j in G[i])for i in range(7)]
        if not valid(g):continue
        for h in extensions(g):
            for b in extensions(h):
                d=[pc(x) for x in b]
                if sum(d)!=32: continue
                B=nx.Graph();B.add_nodes_from(range(9));B.add_edges_from((i,j) for i,j in combinations(range(9),2) if b[i]>>j&1)
                if not any(nx.is_isomorphic(B,C) for C in candidates):candidates.append(B)
    return candidates
if __name__=='__main__':
    L=classify();print('Admissible isomorphism classes:',len(L))
    for g in L:print(nx.to_graph6_bytes(g,header=False).decode().strip(),sorted(dict(g.degree()).values()))
