"""Exact checks of the local switch bounds and the transposition/3-cycle formula."""
from itertools import combinations, permutations, product

def rows(k):
    if k==4:
        return [{j for j in range(9) if i!=j and (i//3==j//3 or i%3==j%3)} for i in range(9)]
    pts=list(product(range(3),repeat=5)); ids={p:i for i,p in enumerate(pts)}
    poly=(2,0,1,2,1); v=(1,0,0,0,0); steps=set()
    for _ in range(11):
        steps.update((v,tuple(-x%3 for x in v)))
        v=tuple(((v[i-1] if i else 0)-v[-1]*poly[i])%3 for i in range(5))
    return [{ids[tuple((x+y)%3 for x,y in zip(p,w))] for w in steps} for p in pts]

def compare(graph,perm,full):
    n=len(graph);k=len(graph[0]);changed=[set() for x in graph]
    for u,ns in enumerate(graph):
        changed[perm[u]]={perm[v] for v in ns}
    red=[graph[i]-changed[i] for i in range(n)]
    blue=[changed[i]-graph[i] for i in range(n)]
    support={i for i in range(n) if red[i]}
    cost=sum(map(len,red))//2
    for i in support:
        j=len(red[i])
        assert len(blue[i])==j
        assert len(support)>=2*j*(k+1-3*j)
        if full:
            assert all(len(graph[v]&support)>=k-2*j for v in red[i]|blue[i])
    return cost

def main():
    small=rows(4); n=len(small)
    # Use canonical edge masks to cover every labeled version just once.
    seen=set();pairs=list(combinations(range(n),2))
    for perm in permutations(range(n)):
        code=sum(1<<i for i,(a,b) in enumerate(pairs) if perm[b] in small[perm[a]])
        if code in seen:continue
        seen.add(code)
        inverse=[0]*n
        for i,j in enumerate(perm):inverse[j]=i
        compare(small,inverse,True)
    assert len(seen)==5040
    print('9-point control: all 5,040 distinct labeled copies passed the signed-neighborhood bounds.')
    for k in (4,22):
        graph=rows(k);n=len(graph)
        assert all(len(graph[i]&graph[j])==2-int(j in graph[i]) for i,j in combinations(range(n),2))
        # A Cayley model is vertex-transitive, so one distinguished point
        # checks all transposition types. Sample all induced 3-point edge counts.
        for j in range(1,n):
            perm=list(range(n));perm[0],perm[j]=j,0
            assert compare(graph,perm,False)==2*(k-2)
        done=set()
        for j,l in combinations(range(1,n),2):
            e=int(j in graph[0])+int(l in graph[0])+int(l in graph[j])
            if e in done:continue
            perm=list(range(n));perm[0],perm[j],perm[l]=j,l,0
            assert compare(graph,perm,False)==3*(k-2)
            done.add(e)
        assert done=={0,1,2,3}
        print(f'{n}-point control: {n-1} swaps and all four internal edge counts for 3-cycles checked.')
if __name__=='__main__':main()
