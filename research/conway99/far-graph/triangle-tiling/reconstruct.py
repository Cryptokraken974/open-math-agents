"""Complete the 140 exterior triangles and test only disjoint-label nonedges.

Usage: python3 reconstruct.py prospective-triangles.json
Input JSON has integer "valency" (14 for Conway) and "triangles", a list of triples
of label pairs [[i,j],[p,q],[a,b]]. Mate labels are 2r and 2r+1. The
output is a verified full edge list on success (root 0, then k labels, then
the lexicographically ordered exterior label pairs). No third-party packages.
"""
from itertools import combinations
import json, sys


def check(condition, message):
    if not condition:
        raise ValueError(message)


def endpoints(k):
    return [tuple(t) for t in combinations(range(k),2) if t[1] != (t[0]^1)]


def complete(k, triangles, output=True):
    check(k >= 4 and k % 2 == 0, 'valency must be even and at least four')
    vertices=endpoints(k)
    vset=set(vertices)
    n=len(vertices)
    idx={x:i for i,x in enumerate(vertices)}
    K=[set() for x in vertices]
    used=[0]*n
    triangle_count=0
    for tri in triangles:
        tri=[tuple(sorted(x)) for x in tri]
        check(len(tri)==3 and all(x in vset for x in tri), 'bad triangle labels')
        check(len(set(t for x in tri for t in x))==6,'triangle label pairs must be disjoint')
        a,b,c=[idx[x] for x in tri]
        for p,q in combinations((a,b,c),2):
            check(q not in K[p], 'an exterior edge is used twice')
            K[p].add(q)
            K[q].add(p)
        for p in (a,b,c): used[p]+=1
        triangle_count+=1
    check(all(a==(k-4)//2 for a in used),'wrong triangle degree')
    counts=[[0]*k for x in vertices]
    for x in range(n):
        for y in K[x]:
            for a in vertices[y]: counts[x][a]+=1
    H=[set(row) for row in K]
    for tr in combinations(range(k),3):
        sides=[tuple(a for a in tr if a!=p) for p in tr]
        row=[idx.get(e) for e in sides]
        h=[0 if r is None else 2-int((p^1) in s)-counts[r][p] for p,s,r in zip(tr,sides,row)]
        for a,b,c in ((0,1,2),(0,2,1),(1,2,0)):
            double=h[a]+h[b]-h[c]
            check(double in (0,2),'triple fails parity or degree test: '+str(tr))
            if double:
                x,y=row[a],row[b]
                check(x is not None and y is not None,'edge incident to absent side')
                H[x].add(y)
                H[y].add(x)
    for x,(i,j) in enumerate(vertices):
        for t in (i,j):
            check(sum(t in vertices[y] for y in H[x])==1,'a label star fails the matching test')
    tested=0
    for x,y in combinations(range(n),2):
        if x in K[y] or not set(vertices[x]).isdisjoint(vertices[y]):
            continue
        tested+=1
        check(len(H[x] & H[y])>=2,'disjoint nonedge has too few common neighbors')
    result=dict(valency=k,exterior_vertices=n,triangles=triangle_count,
                triangle_edges=sum(len(r) for r in K)//2,
                recovered_edges=sum(len(h)-len(r) for h,r in zip(H,K))//2,
                disjoint_nonedges_tested=tested)
    if output:
        edges=[(0,1+i) for i in range(k)]
        edges += [(1+i,1+(i^1)) for i in range(0,k,2)]
        edges += [(1+i,1+k+x) for x,vs in enumerate(vertices) for i in vs]
        edges += [(1+k+x,1+k+y) for x in range(n) for y in H[x] if x<y]
        result['edges']=sorted(edges)
    return result


if __name__=='__main__':
    with open(sys.argv[1]) as f: data=json.load(f)
    print(json.dumps(complete(data['valency'],data['triangles'])))
