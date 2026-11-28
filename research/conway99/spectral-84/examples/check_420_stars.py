import itertools,json,sys,collections
V=[frozenset((i,j)) for i,j in itertools.combinations(range(14),2) if i//2!=j//2]
E=json.load(open(sys.argv[1]));A=[set() for _ in V]
for i,j in E:A[i].add(j);A[j].add(i)
def run(x):
 n=len(V);N=[z-{x} for z in A];N[x]=set();xs=[i for i in range(n) if i!=x]
 t=[2-len(V[x]&V[y]) if y!=x else 0 for y in range(n)]
 rows=[{y}|N[y] for y in range(n)];both=[r for r,c in zip(rows,t) if c==1]
 pair=[0]*n
 for y,z in itertools.combinations(xs,2):
  if len(N[y]&N[z])+(y in N[z])+len(V[y]&V[z])>=2:continue
  if any(y in r and z in r for r in both):continue
  pair[y]|=1<<z;pair[z]|=1<<y
 possible=[];need=len(A[x]);candidates=sum(1<<i for i in xs)
 def visit(p,avail):
  if len(p)==need:
   if all(sum(i in row for i in p)<=c for row,c in zip(rows,t)):possible.append(frozenset(p))
   return
  while len(p)+avail.bit_count()>=need:
   bit=avail&-avail;i=bit.bit_length()-1;avail-=bit
   visit(p+[i],avail&pair[i])
 visit([],candidates)
 # Unique size-10 set also rules out larger sets, by heredity.
 assert possible==[frozenset(A[x])],(x,len(possible))
for x in range(84):run(x)
print('84 of 84 old stars are the unique feasible 10-sets, and no star can grow')
