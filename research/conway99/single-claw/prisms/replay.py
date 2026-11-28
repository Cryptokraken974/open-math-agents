"""Compile the checker and replay all twenty cyclic profile exclusions."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
from profiles import color_rows, distinct_profiles

def main():
    source=Path(__file__).resolve().parent
    profiles=distinct_profiles()
    print('228 matching totals, 1,371 cyclic color projections, 20 orbits.',flush=True)
    with TemporaryDirectory() as out:
        exe=Path(out)/'check'
        subprocess.run(['c++','-O3','-std=c++17',str(source/'lift.cpp'),'-o',str(exe)],check=True)
        for n,(p,count) in enumerate(profiles):
            rows=color_rows(p)
            f=Path(out)/'rows.txt'
            f.write_text(''.join(' '.join(map(str,r))+'\n' for r in rows))
            result=subprocess.run([str(exe),str(f)],capture_output=True,text=True,check=True)
            line=result.stdout.splitlines()[-1]
            assert line.startswith('UNSAT nodes ')
            print('case',n+1,'orbit size',count,line,flush=True)
    w=json.loads((source/'balanced-control.json').read_text())
    for i,j in combinations(range(6),2):
        counts=Counter((r[i],r[j]) for r in w)
        assert all(counts[x,y]==(1 if x//2==y//2 else 2) for x in range(6) for y in range(6))
    assert all(sorted(Counter(x//2 for x in r).values())==[2,2,2] for r in w)
    hist=Counter(sum(x==y for x,y in zip(a,b)) for a,b in combinations(w,2))
    assert hist=={0:474,1:1008,2:252,3:36}
    print('Pair-frequency positive control: all symbol distributions passed; exactly 36 word pairs agree in three positions.')
    w=json.loads((source/'control-15.json').read_text())
    assert len(w)==60 and all(sorted(Counter(x//2 for x in r).values())==[2,2,2] for r in w)
    for i,j in combinations(range(6),2):
        counts=Counter((r[i],r[j]) for r in w)
        assert all(counts[x,y]==(1 if x//2==y//2 else 2) for x in range(6) for y in range(6))
    hist=Counter(sum(x==y for x,y in zip(a,b)) for a,b in combinations(w,2))
    assert hist[3]==15 and max(hist)==3
    print('Second control: all 540 signed frequencies passed and exactly 15 row pairs have three agreements.')
if __name__=='__main__':main()
