"""Build an orbit-restricted integer system for a test of the triangle reconstruction."""
import itertools as it, sys, subprocess, collections, json, pathlib, re
from collections import Counter
C=it.combinations
V=[e for e in C(range(14),2) if e[0]//2!=e[1]//2]; vi={e:i for i,e in enumerate(V)}
mult=list(map(int,sys.argv[1].split(','))); flips=range(int(sys.argv[2]))
out=pathlib.Path(sys.argv[3])
G=[[(2*((a*(p//2)+b)%7)+((p%2)^f)) for p in range(14)] for a in mult for b in range(7) for f in flips]
act=[[vi[tuple(sorted((g[i],g[j])))] for i,j in V] for g in G]
T=[z for z in C(range(84),3) if len({p for i in z for p in V[i]})==6]
S=[z for z in C(range(84),2) if len(set(V[z[0]])&set(V[z[1]]))==1]
def orbits(what):
 seen=set()
 for t in what:
  if t in seen:continue
  orb={tuple(sorted(g[i] for i in t)) for g in act}; seen.update(orb)
  yield sorted(orb)
rows=collections.defaultdict(Counter)
costs=[]
orbs=[]
for flag,items in [(3,T),(2,S)]:
 for orbit in orbits(items):
  extra=Counter()
  for t in orbit:
   if flag==3:
    for i in t:extra[('tri',i)]+=1
   for i,j in C(t,2):
    if flag==3:extra[('ed',i,j)]+=1
    for x,y in [(i,j),(j,i)]:
     for p in V[y]:extra[('lab',x,p)]+=1
  def bound(row):
   if row[0]=='ed':return 1
   if row[0]=='tri':return 5
   _,x,p=row
   return 2-int(p//2 in {a//2 for a in V[x]})
  if any(k>bound(r) for r,k in extra.items()):continue
  idx=len(orbs);orbs.append(orbit);costs.append(flag)
  for r,k in extra.items():rows[r][idx]=k
eqs=set()
for i in range(84):
 rows['tri',i]
 for p in range(14):rows['lab',i,p]
for r,co in rows.items():
 hi=bound(r); ar=tuple(sorted(co.items())); op='<=' if r[0]=='ed' else '='
 eqs.add((op,hi,ar))
def add(co):
 if not co:return '0'
 vals=['(ite b%d %d 0)'%(i,k) for i,k in co]
 return vals[0] if len(vals)==1 else '(+ '+' '.join(vals)+')'
buf=['(set-option :produce-models true)','(set-option :timeout 90000)','(set-logic QF_LIA)']
buf+=['(declare-fun b%d () Bool)'%i for i in range(len(orbs))]
for op,n,co in sorted(eqs):buf.append('(assert (%s %s %d))'%(op,add(co),n))
buf+=['(check-sat)','(get-value ('+' '.join('b%d'%i for i in range(len(orbs)))+'))']
out.with_suffix('.smt2').write_text('\n'.join(buf))
print('group',len(G),'vars',len(orbs),'constraints',len(eqs),flush=True)
res=subprocess.run(['z3',str(out.with_suffix('.smt2'))],capture_output=True,text=True).stdout
out.with_suffix('.log').write_text(res)
print(res.splitlines()[0])
if res.startswith('sat'):
 chosen=[int(i) for i in re.findall(r'\(b(\d+) true\)',res)]
 tri=[[[*V[x]] for x in t] for i in chosen if costs[i]==3 for t in orbs[i]]
 star=[[list(V[x]) for x in s] for i in chosen if costs[i]==2 for s in orbs[i]]
 out.with_suffix('.json').write_text(json.dumps({'valency':14,'triangles':tri,'control_star_edges':star}))
 print('triangles',len(tri),'stars',len(star))
