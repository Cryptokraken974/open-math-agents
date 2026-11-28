import json,itertools,sys,functools,collections,time
V=[(a,b) for a,b in itertools.combinations(range(14),2) if a//2!=b//2];labels=[(1<<a)|(1<<b) for a,b in V]
A=[0]*84
for u,v in json.load(open(sys.argv[1])):A[u]|=1<<v;A[v]|=1<<u
def mul(v):return (v<<1)^(11 if v&4 else 0)
def sq(v):
 t=v;s=0
 for i in range(3):
  if (v>>i)&1:s^=t
  t=mul(t)
 return s
G=[]
for t in (mul,sq):
 def sign(e):return 2*(t(e//2+1)-1)+(e%2)
 G.append([V.index(tuple(sorted((sign(a),sign(b))))) for a,b in V])
assert all(all(bool(A[i]>>j&1)==bool(A[g[i]]>>g[j]&1) for i,j in itertools.combinations(range(84),2)) for g in G)
S=set(itertools.combinations(range(84),2));rep=[]
while S:
 t=next(iter(S));q=[t];o={t}
 while q:
  a,b=q.pop()
  for g in G:
   p=tuple(sorted((g[a],g[b])))
   if p not in o:o.add(p);q.append(p)
 S-=o;rep.append((*t,len(o)))
full=(1<<84)-1
def members(b):
 while b:
  v=b&-b;b^=v;yield v.bit_length()-1
def run(x,y):
 avail=full^(1<<x)^(1<<y);N=[(a&avail if avail>>i&1 else 0) for i,a in enumerate(A)];rows=[a|(1<<i) for i,a in enumerate(N)];pair=[0]*84
 for i,j in itertools.combinations(members(avail),2):
  if (N[i]&N[j]).bit_count()+(N[i]>>j&1)+bool(labels[i]&labels[j])<2:
   pair[i]|=1<<j;pair[j]|=1<<i
 def prep(z):
  p=pair.copy();ones=[rows[i] for i in members(avail) if labels[i]&labels[z]]
  for r in ones:
   for i in members(r):p[i]&=~r
  @functools.lru_cache(None)
  def solve(need):
   result=[]
   def dfs(v,num,cand):
    if num==need:
     if all((v&rows[i]).bit_count() <=2-bool(labels[i]&labels[z]) for i in members(avail)):result.append(v)
     return
    while num+cand.bit_count()>=need:
     k=cand&-cand;i=k.bit_length()-1;cand^=k;dfs(v|k,num+1,cand&p[i])
   dfs(0,0,avail);return result
  return solve
 sx,sy=prep(x),prep(y)
 old=(A[x]&avail).bit_count()+(A[y]&avail).bit_count()+int(A[x]>>y&1)
 maxima=[]
 for z,fn in ((x,sx),(y,sy)):
  k=(A[z]&avail).bit_count()
  while fn(k+1):k+=1
  maxima.append(k)
 def test(X,Y,e):
  c=X&Y
  if c.bit_count()+e+bool(labels[x]&labels[y])>2:return False
  for i,j in itertools.combinations(members(c),2):
   if (N[i]&N[j]).bit_count()+(N[i]>>j&1)+bool(labels[i]&labels[j])>0:return False
  if e:
   if any((N[i]&X).bit_count()+int(X>>i&1)+bool(labels[i]&labels[x])>1 for i in members(Y)):return False
   if any((N[i]&Y).bit_count()+int(Y>>i&1)+bool(labels[i]&labels[y])>1 for i in members(X)):return False
  return True
 old-=1
 for e in (1,0):
  for a in range(maxima[0],old-maxima[1]-e,-1):
   for b in range(maxima[1],old-a-e,-1):
    for X in sx(a):
     for Y in sy(b):
      if (X,Y,e)==(A[x]&avail,A[y]&avail,A[x]>>y&1):continue
      if test(X,Y,e):
       B=N.copy();B[x]=X|(e<<y);B[y]=Y|(e<<x)
       for i in members(X):B[i]|=1<<x
       for i in members(Y):B[i]|=1<<y
       raise AssertionError('unexpected improving two-vertex modification')
       return len(out)
 return 0
if __name__=='__main__':
 import concurrent.futures
 ct=0
 for x,y,w in rep:
  m=run(x,y);ct+=w
  if m:print('IMPROVE',x,y,w,m,flush=True);break
 print(ct,'labeled pairs checked')
