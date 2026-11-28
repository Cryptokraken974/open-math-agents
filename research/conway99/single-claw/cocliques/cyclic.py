from collections import Counter, defaultdict
from itertools import combinations
from math import gcd
import json

def trans(B,k=1,d=0):
    return tuple(sorted((k*x+d)%22 for x in B))
def orbit(B):
    return sorted({trans(B,1,d) for d in range(22)})
def canon(B):
    return min(orbit(B))
def mask(B):return sum(1<<i for i in B)
def triples(blocks):
    L=[tuple(t) for b in blocks for t in combinations(b,3)]
    return set(L) if len(set(L))==len(L) else set()

def main():
    reps={canon(B) for B in combinations(range(22),4)}
    short=[]; full=[]
    for B in sorted(reps):
        O=orbit(B);T=triples(O)
        if not T:continue
        if len(O)==11:short.append(B);continue
        assert len(O)==22
        freq=Counter(min((y-x)%22,(x-y)%22) for x,y in combinations(B,2))
        if freq[11] or max(freq.values())>2:continue
        full.append(B)
    def frec(B):return tuple(sum(min((y-x)%22,(x-y)%22)==d for x,y in combinations(B,2)) for d in range(1,11))
    freq={b:frec(b) for b in full}
    trip={b:triples(orbit(b)) for b in full+short}
    byfreq=defaultdict(list)
    for b in full:byfreq[freq[b]].append(b)
    sols=[]
    for s in short:
        cnt=Counter(min((y-x)%22,(x-y)%22) for b in orbit(s) for x,y in combinations(b,2))
        assert cnt[11]==22
        target=[2-cnt[d]//22 for d in range(1,11)]
        compatible=[a for a in full if not trip[a]&trip[s]]
        for a,b in combinations(compatible,2):
            if trip[a]&trip[b]:continue
            f=tuple(i-j-k for i,j,k in zip(target,freq[a],freq[b]))
            for c in byfreq[f]:
                if c>b and not trip[c]&(trip[a]|trip[b]|trip[s]):
                    sols.append((s,a,b,c))
    def normal(row):
        return min((canon(trans(row[0],k)),*sorted(canon(trans(B,k)) for B in row[1:])) for k in range(1,22) if gcd(k,22)==1)
    normalized=sorted({normal(row) for row in sols})
    print('short and full candidate orbits',len(short),len(full))
    print('labelled by generator and cyclic translation',len(sols),'modulo multipliers',len(normalized))
    for row in normalized:
        L=sum((orbit(b) for b in row),[])
        assert len(L)==77 and len(triples(L))==308
        assert all(sum(i in b and j in b for b in L)==2 for i,j in combinations(range(22),2))
    open('designs.json','w').write(json.dumps(normalized))
if __name__=='__main__':main()
