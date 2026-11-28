from aux_matchings import M
from aux_incidence import edges
from itertools import permutations,combinations
from collections import Counter
from pathlib import Path
inc=[(e,m) for e in edges for m in M if e in m]
trans=[]
for p in permutations(range(6)):
 def re(e):return tuple(sorted(p[k] for k in e))
 def rm(m):return tuple(sorted(re(e) for e in m))
 trans.append(([M.index(rm(m)) for m in M],[inc.index((re(e),rm(m))) for e,m in inc]))
T=[list(map(int,s.split())) for s in Path('transdata').read_text().splitlines()[15:]]
out=Path('treps.txt').open('w')
for n,t in enumerate(T):
 ts=[v for p,v in trans if [t[i] for i in p]==t]
 v=set(tuple(int(i) for i in s) for s in Path('traw%d.txt'%n).read_text().splitlines())
 nraw=len(v);ct=0
 while v:
  x=min(v); orb={tuple(x[i] for i in p) for p in ts}
  assert orb<=v;v-=orb;ct+=1
  out.write(str(n)+' '+str(len(orb))+' '+''.join(map(str,min(orb)))+'\n')
 print(n,nraw,ct,flush=True)
out.close()
