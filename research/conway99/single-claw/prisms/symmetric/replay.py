"""Enumerate all three S3-invariant color projections and verify the certificate."""
from pathlib import Path
from itertools import combinations
from collections import Counter
import json, os, subprocess, sys
from profiles import all_types
from tempfile import TemporaryDirectory

def main():
    source=Path(__file__).resolve().parent
    env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    total,reps=all_types()
    assert total==27 and [n for _,n in reps]==[6,15,6]
    print("27 admissible multiplicity profiles in three orbits of sizes 6, 15 and 6.",flush=True)
    with TemporaryDirectory() as work:
        def run(args,expect=None):
            result=subprocess.run(args,check=True,text=True,capture_output=True,cwd=work,env=env)
            print(result.stdout,flush=True)
            if expect:assert expect in result.stdout
        run(['c++','-O3','-std=c++17',str(source/'lift.cpp'),'-o','./lift'])
        for i in range(3):
            run([sys.executable,str(source/'make_domains.py'),str(i)])
            data=json.loads((Path(work)/f'p{i}.json').read_text())
            (Path(work)/'rows.txt').write_text(''.join(' '.join(map(str,r))+'\n' for r in data['rows']))
            if i==0:
                run([sys.executable,str(source/'doubled.py')])
                assert json.loads((Path(work)/'p0surv.json').read_text())==[]
            else:
                run(['./lift','rows.txt'],'UNSAT')
        rows=json.loads((source/'balanced-control.json').read_text())
        for i,j in combinations(range(6),2):
            pairs=Counter((r[i],r[j]) for r in rows)
            assert all(pairs[x,y]==(1 if x//2==y//2 else 2) for x in range(6) for y in range(6))
        assert all(sorted(Counter(x//2 for x in r).values())==[2,2,2] for r in rows)
        hist=Counter(sum(x==y for x,y in zip(a,b)) for a,b in combinations(rows,2))
        assert max(hist)>2
        print('Positive control: all inter-coordinate counts passed; distinct row agreement histogram:',dict(sorted(hist.items())))
if __name__=='__main__':main()
