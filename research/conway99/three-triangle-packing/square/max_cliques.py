from pathlib import Path
from norm import check,bits,inverse
from collections import Counter
from itertools import combinations
import sys
for name in sys.argv[1:]:
 g=list(map(int,Path(name).read_text().split()));p=1000000007
 d,local,v=check(g,p,True);print(name,'local',local,'norm survivors',len(v),flush=True)
 K=[[27*(i==j)-9*(g[i]>>j&1)+1 for j in range(4,48)] for i in range(4,48)]
 I=inverse(K,p)
 bs=[[1-9*((s>>i)&1) for i in range(4,48)] for s in v]
 dual=[[sum(i*j for i,j in zip(row,w))%p for row in I] for w in bs]
 possible=[set() for _ in v]
 for i,j in combinations(range(len(v)),2):
  z=sum(a*b for a,b in zip(dual[i],bs[j]))%p
  if z not in [1,p-8]:continue
  if any((g[c]&v[i])==(g[c]&v[j]) for c in range(4)):continue
  possible[i].add(j);possible[j].add(i)
 print('max degree',max(map(len,possible)),'initial possible >=50',sum(len(x)>=50 for x in possible),flush=True)
 adj=[sum(1<<j for j in row) for row in possible]
 best=[];nodes=[0]
 def clique(V,chosen):
     nodes[0]+=1
     if not V:
         if len(chosen)>len(best):best[:]=chosen
         return
     order=[];color=[];k=0;untouched=V
     while untouched:
         k+=1;rem=untouched
         while rem:
             u=rem&-rem;idx=u.bit_length()-1;order.append(idx);color.append(k)
             untouched^=u;rem=(rem^u)&~adj[idx]
     for idx,k in reversed(list(zip(order,color))):
         if len(chosen)+k<=len(best):return
         clique(V&adj[idx],chosen+[idx]);V^=1<<idx
 clique((1<<len(v))-1,[])
 assert all(j in possible[i] for i,j in combinations(best,2))
 print('exact maximum clique',len(best),'nodes',nodes[0],flush=True)
 w=set(range(len(v)))
 while True:
  h={i for i in w if len(w&possible[i])>=50}
  print('clique-51 core',len(w),'to',len(h),flush=True)
  if w==h:break
  w=h
 assert not w
 for c in range(4):print('remaining label counts',c,Counter(Counter(v[i]&g[c] for i in w).values()))
