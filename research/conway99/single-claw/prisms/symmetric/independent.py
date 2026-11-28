import sys,json,time
from pathlib import Path
from itertools import combinations
from functools import lru_cache
k=int(sys.argv[1]);mode=int(sys.argv[2]) if len(sys.argv)>2 else 1
d=json.loads(Path(f'p{k}.json').read_text())
sets=d['sets'];rows=d['rows']
def bits(s):return sum(1<<i for i in s)
def ix(s):
 while s:
  bit=s&-s;s^=bit;yield bit.bit_length()-1
groups=[bits(i for i,r in enumerate(rows) if r[g//3]==g%3) for g in range(18)]
equals=[]
for g,opts in enumerate(sets):
 idx=list(ix(groups[g]))
 masks=[]
 for o in opts:
  masks.append(bits(i*(i-1)//2+j for j,i in combinations(idx,2) if not 1&((o>>i)^(o>>j))))
 equals.append(masks)
@lru_cache(None)
def valid(i,ii,j):
 h=groups[i]&groups[j]
 if not h:return (1<<len(sets[j]))-1
 t=h.bit_count()//4;o=sets[i][ii]
 return bits(v for v,p in enumerate(sets[j]) if (p&o).bit_count()==t)
print('begin',k,flush=True)
nodes=0
def dfs(dom,done,once,twice):
 global nodes
 nodes+=1
 if nodes%100000==0:print('nodes',nodes,'depth',len(done),flush=True)
 if not dom:return dict(done)
 _,i=min((xs.bit_count(),g) for g,xs in dom.items())
 for ii in ix(dom[i]):
  eq=equals[i][ii]
  if mode and eq&twice:continue
  twice2=twice|(once&eq);once2=once|eq
  new={}
  for j,vs in dom.items():
   if j==i:continue
   vs&=valid(i,ii,j)
   if mode and len(done)>=1:
    vs=bits(z for z in ix(vs) if not (equals[j][z]&twice2))
   if not vs:break
   new[j]=vs
  else:
   ret=dfs(new,done+[(i,ii)],once2,twice2)
   if ret:return ret
 return None
ret=dfs({i:(1<<len(opts))-1 for i,opts in enumerate(sets)},[],0,0)
print('result',ret,nodes,valid.cache_info(),flush=True)
if ret is not None:
 packed=[[2*c+((sets[3*j+c][ret[3*j+c]]>>r)&1) for j,c in enumerate(row)] for r,row in enumerate(rows)]
 Path(f'witness{k}_{mode}.json').write_text(json.dumps(packed))
