"""Point-transitive supersimple 2-(22,4,2) designs, sorted by the GAP degree-22 IDs."""
from itertools import combinations
from collections import Counter
from pathlib import Path
import sys
def gens():
 lines=iter(Path('generators.txt').read_text().splitlines())
 for line in lines:
  i,n,h=map(int,line.split());yield i,n,[tuple(map(int,next(lines).split())) for _ in range(h)]
def orbits(items,gs):
 left=set(items);o=[]
 while left:
  x=next(iter(left));arr=[x];left.remove(x)
  for y in arr:
   for s in gs:
    z=tuple(sorted(s[j] for j in y))
    if z in left:left.remove(z);arr.append(z)
  o.append(sorted(arr))
 return sorted(o)
def run(i,n,gs):
 pairs=orbits(combinations(range(22),2),gs)
 index={e:p for p,P in enumerate(pairs) for e in P}
 ti={e:k for k,e in enumerate(combinations(range(22),3))}
 rows=[]
 for orb in orbits(combinations(range(22),4),gs):
  if len(orb)>77:continue
  trip=[ti[t] for b in orb for t in combinations(b,3)]
  if len(set(trip))!=len(trip):continue
  cnt=Counter(index[t] for b in orb for t in combinations(b,2))
  v=[cnt[j]//len(pairs[j]) for j in range(len(pairs))]
  if max(v)>2:continue
  rows.append((v,sum(1<<j for j in trip),tuple(sum(1<<j for j in b) for b in orb)))
 sol=0
 v0=sum(1<<j for j in range(len(pairs)))
 sums=[sum(1<<j for j,a in enumerate(v) if a) for v,t,b in rows]
 twos=[sum(1<<j for j,a in enumerate(v) if a==2) for v,t,b in rows]
 tr=[t for v,t,b in rows]
 if not rows:return print(i,n,len(rows),0,flush=True)
 at=[sum(1<<j for j,S in enumerate(sums) if S&(1<<k)) for k in range(len(pairs))]
 def ids(s):
  while s:
   b=s&-s; yield b.bit_length()-1;s^=b
 compat=[sum(1<<j for j,u in enumerate(tr) if not t&u) for t in tr]
 # Remaining capacities as masks lo,hi. Select a target cell and exhaust ways to fill it.
 def rec(once,twice,active,chosen):
  nonlocal sol
  if not (once|twice):
   sol+=1; f.write(' '.join(str(z) for j in chosen for z in rows[j][2])+'\n');return
  # Remove all rows that overshoot an entry already filled or that need 2 of a 1.
  bad=0
  for j in ids(v0^(once|twice)):bad|=at[j]
  for j in ids(once):bad|=twoat[j]
  active&=~bad
  if not active:return
  k=min(ids(once|twice),key=lambda j: (at[j]&active).bit_count() if once>>j&1 else (at[j]&active).bit_count()**2)
  opt=at[k]&active
  if not opt:return
  pool=active&~at[k]
  def add(l,h,s):
   return (l&~sums[s])|(h&sums[s]&~twos[s]),h&~sums[s]
  for a in ids(opt):
   l,h=add(once,twice,a)
   if not l>>k&1:rec(l,h,pool&compat[a],chosen+[a]);continue
   z=(opt&compat[a])&~((1<<(a+1))-1)&~twoat[k]
   for b in ids(z):
    if sums[b]&~(l|h) or twos[b]&l:continue
    l2,h2=add(l,h,b);rec(l2,h2,pool&compat[a]&compat[b],chosen+[a,b])
 twoat=[sum(1<<j for j,S in enumerate(twos) if S&(1<<k)) for k in range(len(pairs))]
 with open(f'trans{i}.txt','w') as f:rec(0,v0,(1<<len(rows))-1,[])
 print(i,n,len(rows),sol,flush=True)
if __name__=='__main__':
 for i,n,g in gens():
  if len(sys.argv)==1 or str(i) in sys.argv[1:]:run(i,n,g)
