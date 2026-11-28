"""Replay finite exclusion certificates without an LP solver. Run in this directory."""
from pathlib import Path
from itertools import chain
from collections import Counter
import json, subprocess, tempfile
from weight import bounds, full
from systems import general_system, rooted_system

def certificate(system, rec, multipliers):
    rows, rhs = system(rec)
    assert len(rhs) == len(multipliers)
    assert sum(x*y for x,y in zip(rhs,multipliers)) < 0
    assert all(sum(x*y for x,y in zip(column,multipliers)) >= 0 for column in zip(*rows))

def read(c):
    return dict(json.loads(Path(c).read_text()))

# Every labeling has support >=53 by the two energy inequalities.
for size in range(53,59):
    assert not bounds(size)
print('Aggregate spectral constraints exclude every weight 53 through 58.')
for size in (59,60,61):
    cert = read(f'g{size}.json'); count=0
    for i, rec in enumerate(full(size)):
        certificate(general_system,rec,cert.pop(i)); count+=1
    assert not cert
    print(f'Weight {size}: {count} count assignments excluded by integer Farkas vectors.')
# For the rooted subcode, use the computed integer Farkas vectors only where needed.
for size in (62,64):
    cert=read(f'r{size}.json'); rejected=0; omitted=0
    for i,rec in enumerate(full(size)):
        n=rec[0]
        if n[0]!=n[2] or n[1]!=n[3]:continue
        if i in cert:
            certificate(rooted_system,rec,cert.pop(i)); rejected+=1
        else:
            assert size==64 and n[:4]==[16]*4
            omitted+=1
    assert not cert
    print(f'Rooted weight {size}: {rejected} certified exclusions; {omitted} permitted aggregate assignments.')
sig=set()
for size in range(64,85,2):
    for a,b,u,v,e,o in bounds(size):
        if a%2 or b%2 or u%2 or v%2:continue
        if size==64 and a!=b:continue
        sig.add((size,b-a))
pairs={tuple(map(int,l.split())) for l in Path('sig.txt').read_text().splitlines()}
assert sig==pairs
print('Verified all',len(pairs),'permitted frequency signatures for the projective search.')
with tempfile.TemporaryDirectory() as temp:
    for prog in ('plane','audit'):
        out=Path(temp)/prog
        subprocess.run(['c++','-std=c++17','-O3',prog+'.cpp','-o',str(out)],check=True)
        p=subprocess.run([str(out)],input=Path('sig.txt').read_text(),text=True,capture_output=True,check=True)
        print(p.stdout,end='')
        reports=[l for l in p.stdout.splitlines() if l.startswith('  layouts')]
        assert len(reports)==3 and all('signatures accepted 0 ' in l for l in reports)
        assert [int(l.split()[1]) for l in reports]==([81,0,1] if prog=='plane' else [288,0,28])
        assert [int(l.split()[7]) for l in reports]==([1301,0,8] if prog=='plane' else [4848,0,224])
print('All arithmetic and finite projective certificates passed.')
