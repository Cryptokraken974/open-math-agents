"""GF(2) ranks for the disjoint-label edges and their triangle formulation."""
from itertools import combinations

def basis_insert(B,v):
    while v:
        j=v.bit_length()-1
        if j not in B:
            B[j]=v
            return
        v ^= B[j]

def run(n=14):
    labels=range(n)
    triples={t:i for i,t in enumerate(combinations(labels,3))}
    vertices=[frozenset(x) for x in combinations(labels,2) if x[1]!=x[0]^1]
    edges={}
    br={}; bc={}; bj={}
    for x,y in combinations(range(len(vertices)),2):
        if not vertices[x].isdisjoint(vertices[y]):continue
        t=tuple(sorted(vertices[x]|vertices[y]))
        v=sum(1<<triples[z] for z in combinations(t,3))
        w=1<<x|1<<y
        edges[x,y]=v
        for B, col in [(br,v),(bc,w),(bj,(v<<len(vertices))|w)]:basis_insert(B,col)
    print('pairwise-disjoint label edges',len(edges),'ranks for parity, graph degree, joint',len(br),len(bc),len(bj))
    br={};bc={};bj={};count=0
    for x,y,z in combinations(range(len(vertices)),3):
        if (x,y) not in edges or (x,z) not in edges or (y,z) not in edges: continue
        count+=1
        v=edges[x,y]^edges[x,z]^edges[y,z]
        w=(1<<x)|(1<<y)|(1<<z)
        for B,col in [(br,v),(bc,w),(bj,(v<<len(vertices))|w)]:basis_insert(B,col)
    print('disjoint triples',count,'ranks for parity, point use, joint',len(br),len(bc),len(bj))
    target=(1<<len(vertices))-1
    original=len(bj)
    basis_insert(bj,target)
    print('odd point uses and zero triple checksum consistent',len(bj)==original)

if __name__=='__main__':run()
