"""Run the exact census using C++17 and Python 3.10+; longer part scans all regular group actions."""
from pathlib import Path
from collections import Counter
from zipfile import ZipFile
import subprocess,sys
def execute(args,**kw):
 return subprocess.run(args,check=True,**kw)
for name in ('cayley','general','orbital'):
 execute(['c++','-std=c++17','-O3',name+'.cpp','-o',name])
execute([sys.executable,'tables.py'])
execute([sys.executable,'run.py'])
execute([sys.executable,'replay_cross.py'])
with ZipFile('orbit-generators.zip') as z:Path('orbit-generators.txt').write_bytes(z.read('orbit-generators.txt'))
with open('transitive-check.log','w') as out:execute(['./orbital','orbit-generators.txt'],stdout=out)
res=Path('transitive-check.log').read_text();assert res==Path('allorb.log').read_text()
print('All',len(res.splitlines()),'coset and primitive actions replayed')
for i in range(1,16):
 r=execute(['./cayley',str(i),f'tables/84-{i}.bin','6'],capture_output=True,text=True)
 assert r.stdout==Path(f'tables/q6-{i}.log').read_text()
 cap=execute(['./cayley',str(i),f'tables/84-{i}.bin','0'],capture_output=True,text=True)
 assert cap.stdout.strip()==f'SUMMARY {i} 0 0 1000'
print('All 15 Cayley searches replayed')
execute([sys.executable,'metrics.py','partial-84.txt','cayley-84.txt','two-orbit-witness.txt'])
execute([sys.executable,'geometry.py'])
