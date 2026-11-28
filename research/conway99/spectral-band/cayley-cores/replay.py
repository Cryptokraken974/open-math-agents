"""Run from this directory. Requires Python 3 and a C++17 compiler."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from zipfile import ZipFile
import subprocess
import tempfile
import argparse

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--jobs',type=int,default=2)
parser.add_argument('--degree',type=int,choices=(12,13,14),default=12)
args=parser.parse_args()
here=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as temp:
    scratch=Path(temp)
    with ZipFile(here/'group_tables.zip') as z:
        z.extractall(scratch)
    exe=scratch/'enumerate'
    subprocess.run(['c++','-O3','-std=c++17',str(here/'cayley_catalogue.cpp'),'-o',str(exe)],check=True)
    def run(p):
        order=int(p.stem.split('-')[0])
        out=subprocess.run([str(exe),str(p),str(order),str(args.degree)],check=True,capture_output=True,text=True)
        fields=out.stderr.split()
        assert fields[0]=='RESULT'
        return (p.stem,*map(int,fields[2:]))
    paths=sorted(scratch.glob('*.bin'))
    assert len(paths)==275
    with ThreadPoolExecutor(args.jobs) as pool:
        rows=list(pool.map(run,paths))
    if args.degree==12:
        expected={}
        for line in (here/'catalogue.tsv').read_text().splitlines()[1:]:
            n,i,*vals=map(int,line.split());expected[f'{n}-{i}']=tuple(vals)
        for row in rows:
            assert tuple(row[3:])==expected[row[0]],row
    for n in range(90,101):
        cases=[row for row in rows if row[0].startswith(f'{n}-')]
        print(n,'groups',len(cases),'admissible generating sets',sum(row[3] for row in cases),
              'inner conjugacy classes',sum(row[4] for row in cases),
              'max 99-edge upper bound',max(row[-1] for row in cases))
