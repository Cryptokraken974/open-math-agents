from cubic_stats import *
from itertools import combinations
import subprocess,sys
from propagate18 import solve
def cover(line, idx):
 s,t,u,count=line.split();A0=load(s)
 H=[bits for bits in A0]
 for tt in (int(t),int(u)):
  for i in range(18):
   if (tt>>i)&1:H[i]|=tt^(1<<i)
 T=tri(A0);R=[0]*18
 for tri0 in T:
  for i,j in combinations(tri0,2):R[i]|=1<<j;R[j]|=1<<i
 ns=[set(i for i in range(18) if b>>i&1) for b in H]
 red=[set(i for i in range(18) if b>>i&1) for b in R]
 def fits(F):
  for x in F:
   if len(ns[x]&F)>1:return False
   for y in ns[x]&F:
    if ns[x]&ns[y]:return False
  for x,y in combinations(F,2):
   common=ns[x]&ns[y]
   if len(common)+(y in ns[x])>=2:return False
   if common:
    z=next(iter(common))
    if (z in red[x])!=bool(ns[y]&F) or (z in red[y])!=bool(ns[x]&F):return False
  return True
 Fs=[frozenset(c) for l in (2,4) for c in combinations(range(18),l) if fits(set(c))]
 assert len(Fs)==int(count)
 ask=['(set-logic QF_LIA)','(set-option :timeout 15000)']
 for n,F in enumerate(Fs):
  ask+=[f'(declare-const n{n} Int)',f'(assert (and (>= n{n} 0) (<= n{n} {1 if len(F)==4 else 2})))']
 def eq(indices,val):
  var=['n'+str(j) for j in indices]
  lhs='(+ '+' '.join(var)+')' if var else '0'
  ask.append(f'(assert (= {lhs} {val}))')
 for x in range(18):
  eq((j for j,F in enumerate(Fs) if x in F),14-len(ns[x]))
 for x,y in combinations(range(18),2):
  eq((j for j,F in enumerate(Fs) if x in F and y in F),2-int(y in ns[x])-len(ns[x]&ns[y]))
 for i,F in enumerate(Fs):
  for j,G in enumerate(Fs[:i]):
   meet=F&G
   if len(meet)<2:continue
   bad=len(meet)>2
   if len(meet)==2:
    x,y=meet
    if bool(ns[x]&F)!=bool(ns[y]&G) or bool(ns[y]&F)!=bool(ns[x]&G):bad=True
   if bad:ask.append(f'(assert (or (= n{i} 0) (= n{j} 0)))')
 ask+=['(check-sat)']
 s='\n'.join(ask)
 decision,nodes=solve(s)
 assert not decision
 print('Description',idx,'footprints',len(Fs),'independent exact recursion nodes',nodes,flush=True)
 if '--z3' in sys.argv:
  z=subprocess.run(['z3','-in'],input=s,capture_output=True,text=True,check=True)
  assert z.stdout.strip()=='unsat'
for i,line in enumerate((root/'low-passes.txt').read_text().splitlines()):cover(line,i)
