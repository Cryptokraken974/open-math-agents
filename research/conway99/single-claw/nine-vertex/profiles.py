from itertools import combinations,permutations,product
from collections import Counter
from rook8quot import quotient
from rook8 import setup

def gen(e):
    g,b,lines=setup()
    for i,(u,v) in enumerate(combinations(range(8,14),2)):
        if e>>i&1:g[u]|=1<<v;g[v]|=1<<u;active=tuple(i for i in range(8,14) if i not in [u,v])
    sizes,B,*_=quotient(e,True)
    triangles=Counter()
    pairings=[]
    for a,b,c,d in permutations(active):
        pairings.append(tuple(sorted([tuple(sorted(p)) for p in [(a,b),(b,c),(c,d),(d,a)]])))
        pairings.append(tuple(sorted([tuple(sorted(p)) for p in [(a,b),(a,b),(c,d),(c,d)]])))
    for pairs in sorted(set(pairings)):
        roof={p:2-(g[p[0]]&g[p[1]]).bit_count()-int(g[p[0]]>>p[1]&1)-pairs.count(p) for p in combinations(range(8,14),2)}
        if min(roof.values())<0:continue
        poss=[[a for a in range(8) if B[14+a][i]>0 and B[14+a][j]>0] for i,j in pairs]
        for locations in product(*poss):
            if any(locations[i]>locations[i+1] for i in range(3) if pairs[i]==pairs[i+1]):continue
            counts=Counter({(1<<i)+(1<<j):v for (i,j),v in roof.items() if v})
            for i in range(8):
                counts[1<<i]=sizes[14+i]-sum(B[14+i][8:14])
                for j in range(8,14):counts[(1<<i)+(1<<j)]=B[14+i][j]
            for (p,q),i in zip(pairs,locations):
                counts[(1<<i)+(1<<p)+(1<<q)]+=1
                counts[(1<<i)+(1<<p)]-=1;counts[(1<<i)+(1<<q)]-=1;counts[1<<i]+=1
            if min(counts.values())<0:continue
            if any((g[i]&t).bit_count()+int(t>>i&1)>2 for t,v in counts.items() if v for i in range(14)):continue
            yield +counts

if __name__=='__main__':
    for e in (16,32,128):print(e,sum(1 for p in gen(e)))
