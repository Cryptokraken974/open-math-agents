"""Independently verify every normalized two-orbit design and count its entire orbit."""
from itertools import combinations, product
from collections import Counter
from pathlib import Path

def permute(b,k,off,ex,t=0):
    return sum(1<<(11*(c^ex)+(k*x+(off if c else 0)+t)%11) for p in b for c,x in [divmod(p,11)])
def members(m):
    return tuple(i for i in range(22) if m>>i&1)
def main():
    tuples=list(combinations(range(22),4))
    mask={b:sum(1<<i for i in b) for b in tuples}
    base={mask[b]:min(permute(b,1,0,0,t) for t in range(11)) for b in tuples}
    bs=sorted(set(base.values()))
    maps=[{a:base[permute(members(a),k,off,ex)] for a in bs} for k,off,ex in product(range(1,11),range(11),range(2))]
    sets=set();orbitcount=0
    for line in Path('order11-reps.txt').read_text().splitlines():
        r=tuple(map(int,line.split()))
        orbit={tuple(sorted(d[i] for i in r)) for d in maps}
        signature=min(orbit)
        assert signature not in sets
        sets.add(signature); orbitcount+=len(orbit)
        blocks=[members(permute(members(a),1,0,0,t)) for a in r for t in range(11)]
        pairs=Counter(e for b in blocks for e in combinations(b,2))
        triples={e for b in blocks for e in combinations(b,3)}
        assert len(pairs)==231 and set(pairs.values())=={2} and len(triples)==308
    print('distinct normalizer classes',len(sets),'sum of orbit sizes',orbitcount)
    assert (len(sets),orbitcount)==(5908,1295470)
if __name__=='__main__':main()
