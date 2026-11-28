"""Direct row intersections on actual 84-point graphs, independent of the orbit-bitmask test."""
from collections import Counter
from pathlib import Path
import itertools

groups=['D14xC3','S3xC7','F21xC2','F42','D42','cyclic']
total=0
minimum=42
for gp in groups:
    T=Path(gp+'.bin').read_bytes()
    def perm(mask,g):
        return sum(1<<T[42*g+h] for h in range(42) if mask >> h & 1)
    cache={}
    def orbit(mask):
        if mask not in cache: cache[mask]=[perm(mask,g) for g in range(42)]
        return cache[mask]
    for c in range(4,10):
        best=43
        for line in Path(f'{gp}-{c}.audit').read_text().splitlines():
            A,B,C=map(int,line.split())
            rev=sum(1<<g for g in range(42) if any((C>>h)&1 and T[42*g+h]==0 for h in range(42)))
            oA,oB,oC,oR=map(orbit,[A,B,C,rev])
            rows=[x|(y<<42) for x,y in zip(oA,oC)]+[x|(y<<42) for x,y in zip(oR,oB)]
            assert all(x.bit_count()==12 for x in rows)
            def val(i,j):return (rows[i]&rows[j]).bit_count()+((rows[i]>>j)&1)
            assert all(val(0,j) in (1,2) for j in range(1,42))
            assert all(val(42,j) in (1,2) for j in range(43,84))
            score=sum(val(0,j) not in (1,2) for j in range(42,84))
            best=min(best,score)
            if score<minimum:
                minimum=score
                assert sum(val(i,j) not in (1,2) for i,j in itertools.combinations(range(84),2))==score*42
                Path('two-orbit-witness.txt').write_text(''.join(f'{i} {j}\n' for i,j in itertools.combinations(range(84),2) if rows[i]>>j&1))
            total+=1
        stored=Path(f'{gp}-{c}.log').read_text().split()
        assert int(stored[-3])==best
    print(gp,"checked",flush=True)
print("All",total,"candidates. Minimum failing cross shifts:",minimum)
assert total==29340 and minimum==6
