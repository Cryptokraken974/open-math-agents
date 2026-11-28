"""Sharp upper bound around the specified 96-point Cayley subgraph.
Run with the optional verification of the 615-edge example by supplying its JSON.
Uses stdlib only.
"""
from itertools import combinations, product
import json
from pathlib import Path
import sys

def cayley_core():
    coords = list(product(range(2), range(2), range(2), range(3)))
    index = {p:i for i,p in enumerate(coords)}
    def multiply(x,y):
        j,i = divmod(x,24)
        k,l = divmod(y,24)
        a,b,c,d = coords[i]
        A,B,C,D = coords[l]
        if j % 2:
            A,B,C,D = (B+C)%2,(A+C)%2,C,(-D)%3
        carry = int(j+k >= 4)
        return 24*((j+k)%4)+index[((a+A)%2,(b+B+carry)%2,(c+C+carry)%2,(d+D)%3)]
    generators = (37,76,47,80,41,92,60,69,13,14,24,81)
    return [{multiply(x,s) for s in generators} for x in range(96)]

def max_clique(adj):
    best, nodes = [],0
    def visit(vs, clique):
        nonlocal best,nodes
        nodes += 1
        if len(clique)>len(best): best=clique
        # For every prefix generated here, an upper bound on its clique size
        # is the number of independent color classes used by the prefix.
        seq, cols, color, left = [],[],0,vs
        while left:
            color += 1
            free = left
            while free:
                bit=free & -free
                u=bit.bit_length()-1
                seq.append(u)
                cols.append(color)
                left ^= bit
                free &= ~(bit | adj[u])
        for i in range(len(seq)-1,-1,-1):
            if len(clique)+cols[i] <= len(best):return
            u=seq[i]
            visit(vs & adj[u],clique+[u])
            vs ^= 1<<u
    visit((1<<len(adj))-1,[])
    assert all((adj[u]>>v)&1 for u,v in combinations(best,2))
    return len(best),nodes

def main():
    g=cayley_core()
    assert all(len(row)==12 and i not in row and all(i in g[j] for j in row) for i,row in enumerate(g))
    def slack(x,y):
        return 2 - int(y in g[x]) - len(g[x]&g[y])
    assert all(slack(i,j)>=0 for i,j in combinations(range(96),2))
    def can_add(u,v):
        return (v not in g[u] and slack(u,v)>0 and
                all(slack(x,v)>0 for x in g[u]) and all(slack(y,u)>0 for y in g[v]))
    # Every old neighbor of a new point must form a clique here: the new
    # point is a new common neighbor of every pair in its neighborhood.
    can_share=[sum(1<<j for j in range(96) if j!=i and slack(i,j)>0) for i in range(96)]
    star, star_nodes=max_clique(can_share)
    assert star==8
    # Every set of induced edge additions must form a clique here.
    opts=[(u,v) for u,v in combinations(range(96),2) if can_add(u,v)]
    compatible=[0]*len(opts)
    for i,(u,v) in enumerate(opts):
        g[u].add(v); g[v].add(u)
        for j,(x,y) in enumerate(opts[:i]):
            if can_add(x,y):
                compatible[i]|=1<<j; compatible[j]|=1<<i
        g[u].remove(v); g[v].remove(u)
    inside, edge_nodes=max_clique(compatible)
    assert len(opts)==48 and inside==12
    assert 576+inside+3*star+3==615
    print(f"inside: {len(opts)} possible edges, clique number {inside}, {edge_nodes} search nodes")
    print(f"outside: clique number {star} for each new neighborhood, {star_nodes} search nodes")
    print("upper bound: 576+12+3*8+3=615")
    if len(sys.argv)>1:
        edges=json.loads(Path(sys.argv[1]).read_text())
        assert len(edges)==615
        graph=[set() for _ in range(99)]
        for u,v in edges:
            assert 0<=u<99 and 0<=v<99 and u!=v and v not in graph[u]
            graph[u].add(v); graph[v].add(u)
        assert all(row<=graph[i] for i,row in enumerate(g))
        assert all(len(graph[i]&graph[j])+int(j in graph[i])<=2 for i,j in combinations(range(99),2))
        print("witness verified: the upper bound is attained")

if __name__=="__main__":main()
