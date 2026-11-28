from itertools import permutations,product,combinations
from collections import Counter,defaultdict
from functools import cache

n=4; points=tuple(range(n)); S=list(permutations(points)); M=[p for p in S if all(p[i]!=i and p[p[i]]==i for i in points)]; ID=points
@cache
def mul(f,g):return tuple(g[x] for x in f)
@cache
def inv(p):return tuple(p.index(i) for i in points)

def mats(t):
 a,b,c,q=t
 return ((a,q,ID),(inv(q),b,ID),(ID,ID,c))
def key(t):
 p=mats(t); out=[]
 for a,b,c in permutations(range(3)):
  for r in S:
   f=[None]*3; f[c]=r;f[a]=mul(p[a][c],r);f[b]=mul(p[b][c],r)
   temp=lambda i,j:mul(mul(inv(f[i]),p[i][j]),f[j])
   out.append((temp(a,a),temp(b,b),temp(c,c),temp(a,b)))
 return min(out)
def check(t):
 p=mats(t)
 adj=[sum(1<<(j*n+p[i][j][x]) for j in range(3)) for i in range(3) for x in points]
 comp=1
 for _ in range(12):
  ext=comp
  for i in range(12):
   if comp>>i&1: ext|=adj[i]
  comp=ext
 if comp.bit_count()<12:return 'disconnected',None
 f=[[0]*12 for _ in range(12)]; edges=[]
 for i,j in combinations(range(12),2):
  f[i][j]=f[j][i]=2-int(i//4==j//4)-((adj[i]&adj[j]).bit_count())-((adj[i]>>j)&1)
  if f[i][j]<0:return 'cap',None
  edges.extend([(i,j)]*f[i][j])
 assert len(edges)==60
 # every far point selects 2 in this component. For each resulting edge, its
 # eight far neighbors supply the following degree sequence on the same 12.
 for i,j in sorted(set(edges)):
  v=tuple(2-int(k in (i,j))-((adj[k]>>i)&1)-((adj[k]>>j)&1) for k in range(12))
  if min(v)<0:return 'negative mixed demand',None
 return 'partial',(adj,edges)
if __name__=='__main__':
 cnt=Counter(); valid=[]
 for t in sorted({key((*abc,q)) for abc in product(M,repeat=3) for q in S}):
  status,ret=check(t);cnt[status]+=1
  if ret:valid.append(t)
 print(cnt)
 for t in valid:
  adj,edges=check(t)[1]
  print(' '.join(''.join(map(str,p)) for p in t), 'triangle',sum((adj[x]&adj[y]).bit_count() for x,y in combinations(range(12),2) if adj[x]>>y&1)//3,'double',sum(x==2 for x in Counter(edges).values()))

def local_witnesses(t):
 from itertools import combinations_with_replacement
 adj,edges=check(t)[1]; multiplicity=Counter(edges)
 def find(d,cap):
  if not any(d): return Counter()
  options=[]
  for k in range(12):
   if d[k]==0:continue
   inc=[e for e,num in cap.items() if num and k in e and all(d[v] for v in e)]
   av=sum(min(cap[e],d[(e[0] if e[1]==k else e[1])]) for e in inc)
   if av<d[k]:return None
   options.append((av-d[k],k,inc))
  _,k,inc=min(options)
  for selected in combinations_with_replacement(inc,d[k]):
   mult=Counter(selected)
   if any(num>cap[e] for e,num in mult.items()):continue
   nd=d.copy(); nc=cap.copy()
   for (a,b),num in mult.items():
    nd[a]-=num;nd[b]-=num;nc[a,b]-=num
   if min(nd)<0:continue
   rem=find(nd,nc)
   if rem is not None:return mult+rem
  return None
 for i,j in multiplicity:
  d=[2-int(v in (i,j))-((adj[v]>>i)&1)-((adj[v]>>j)&1) for v in range(12)]
  cap=multiplicity.copy();cap[i,j]=0
  for _ in range(multiplicity[i,j]):
   found=find(d,cap)
   if found is None: return False
   assert sum(found.values())==8 and all(sum(s for e,s in found.items() if k in e)==d[k] for k in range(12))
   cap.subtract(found)
 return True

if __name__=='__main__':
 passed=sum(local_witnesses(t) for t in valid)
 print('complete one-row constraints, including disjoint options for parallel far points:',passed,'of',len(valid))
