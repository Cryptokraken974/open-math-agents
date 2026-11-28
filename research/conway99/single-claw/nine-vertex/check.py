"""Standard-library exact tests and reconstruction for the 90-vertex grid branch."""
import argparse
from itertools import combinations
import json


def components(adj):
    unseen=set(range(len(adj)))
    result=[]
    while unseen:
        start=min(unseen)
        stack=[start]
        unseen.remove(start)
        cell=[]
        while stack:
            v=stack.pop()
            cell.append(v)
            new=unseen&adj[v]
            stack.extend(new)
            unseen-=new
        result.append(sorted(cell))
    return result


def verify(adj, degree):
    return all(len(N)==degree for N in adj) and all(
        len(adj[i]&adj[j])+int(j in adj[i])==2 for i,j in combinations(range(len(adj)),2))


def recover(adj, outer_degree=13):
    n=len(adj)
    if any(len(N)!=outer_degree for N in adj):
        return None
    D=[set() for _ in adj]
    for i,j in combinations(range(n),2):
        s=(j in adj[i])+len(adj[i]&adj[j])
        if s not in (1,2):return None
        if s==1:D[i].add(j);D[j].add(i)
    cells=components(D)
    if any(len(D[i])!=len(cell)-1 for cell in cells for i in cell):return None
    R=[set() for _ in cells]
    for i,cell in enumerate(cells):
        for j,dest in enumerate(cells):
            counts={len(adj[x]&set(dest)) for x in cell}
            if len(counts)!=1:return None
            r=2-(i==j)-counts.pop()
            if r not in (0,1) or (i==j and r):return None
            if r:R[i].add(j)
    graph=[set(N) for N in adj]+[set() for _ in R]
    for i,cell in enumerate(cells):
        for x in cell:graph[x].add(n+i);graph[n+i].add(x)
        for j in R[i]:graph[n+i].add(n+j)
    assert verify(graph,outer_degree+1)
    return graph


def order_candidates():
    candidates=[]
    for n in range(86,172,2):
        q=2*n-170
        if n%q==0:
            t=n//q;candidates.append((n,q,t))
    assert candidates==[(86,2,43),(90,10,9),(102,34,3),(170,170,1)]
    return candidates


def controls():
    # Remove the first triangle of the 3-by-3 rook graph: the remaining six
    # vertices are a prism, with three recovered classes of size two.
    rook=[{j for j in range(9) if i!=j and (i//3==j//3 or i%3==j%3)} for i in range(9)]
    assert verify(rook,4)
    outer=[{j-3 for j in rook[i] if j>=3} for i in range(3,9)]
    restored=recover(outer,3)
    assert restored is not None and len(restored)==9 and verify(restored,4)
    outer[0].remove(1);outer[1].remove(0)
    assert recover(outer,3) is None
    print("Nine-vertex positive control reconstructed; one-edge perturbation rejected.")
    print("Permitted arithmetical candidates before the trace filter:",order_candidates())


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('edges',nargs='?',help='JSON list of 0-based undirected edge pairs')
    p.add_argument('--output',help='optional output JSON for the verified 99-vertex graph')
    a=p.parse_args();controls()
    if a.edges:
        graph=[set() for _ in range(90)]
        with open(a.edges) as stream:
            for i,j in json.load(stream):
                if not(0<=i<90 and 0<=j<90 and i!=j) or j in graph[i]:raise ValueError("invalid edge")
                graph[i].add(j);graph[j].add(i)
        sol=recover(graph)
        if sol is None: print("Candidate fails the exact 90-vertex test.")
        else:
            assert len(sol)==99
            print("All 4,851 pairs and 99 degrees verified.")
            if a.output:
                with open(a.output,'w') as out:json.dump([[i,j] for i,j in combinations(range(99),2) if j in sol[i]],out)
