"""All possible induced graphs on an uncompleted eight-point rook patch and the six forced witnesses."""
from itertools import combinations
from collections import Counter
from functools import lru_cache

def setup():
    base=[(i,j) for i in range(3) for j in range(3) if (i,j)!=(2,2)]
    aux=[i for i,(r,c) in enumerate(base) if r==2 or c==2]
    lines=list(combinations(aux,2))
    g=[0]*14
    def add(i,j):g[i]|=1<<j;g[j]|=1<<i
    for i,j in combinations(range(8),2):
        if base[i][0]==base[j][0] or base[i][1]==base[j][1]:add(i,j)
    for k,p in enumerate(lines):
        for i in p:add(i,k+8)
    return g,base,lines

def enumerate8():
    g,b,lines=setup()
    pairs=list(combinations(range(14),2))
    scope=[(i,j) for i,j in pairs if i>=8]
    # Degree-2 witnesses may be adjacent only if the cap w.r.t. the old vertices permits it.
    def cap():return all((g[i]&g[j]).bit_count()+((g[i]>>j)&1)<=2 for i,j in pairs)
    cnt=Counter();sols=[]
    def run(k,edges):
        if k==len(scope):
            cnt['raw']+=1;sols.append(edges);return
        u,v=scope[k];run(k+1,edges)
        g[u]^=1<<v;g[v]^=1<<u
        if cap():run(k+1,edges+(1<<k))
        g[u]^=1<<v;g[v]^=1<<u
    run(0,0)
    print('patch and six witnesses, pair-compatible induced edge lists:',len(sols))
    print('histogram:',dict(sorted(Counter(mask.bit_count() for mask in sols).items())))
    return sols

if __name__=='__main__':enumerate8()
