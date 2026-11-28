import json,itertools,collections
d=json.load(open('p0.json'));rows=list(dict.fromkeys(map(tuple,d['rows'])));rs=d['rows'];opts=d['sets']
sing={}
for g,oo in enumerate(opts):
 i,c=divmod(g,3)
 twins=[(r,s) for r,s in itertools.combinations(range(60),2) if rs[r][i]==c and rs[r]==rs[s]]
 sing[g]=next(o for o in oo if all(not(((o>>r)^(o>>s))&1) for r,s in twins))
def productspecial(i,j):
 x,y=divmod(i,3),divmod(j,3);I=sum(1<<k for k,r in enumerate(rs) if r[x[0]]==x[1] and r[y[0]]==y[1])
 return (sing[i]&sing[j]).bit_count()*4==I.bit_count()
def eqs(U):
 full=(1<<180)-1;basis={}
 for i,j in itertools.combinations(range(6),2):
  for a,b in itertools.product(range(3),repeat=2):
   if i*3+a in U or j*3+b in U:continue
   rr=[z for z,r in enumerate(rows) if r[i]==a and r[j]==b]
   x=sum((1<<(r*6+i))+(1<<(r*6+j)) for r in rr) + ((1<<180) if a==b else 0)
   while x&full:
    col=(x&-x).bit_length()
    if col not in basis:basis[col]=x;break
    x^=basis[col]
   else:
    if x:return False
 return True
out=[]
for y in itertools.product(range(7),repeat=3):
 U=[3*j+a for a,j in enumerate(y) if j!=6]
 if any(any(all(r[divmod(g,3)[0]]==g%3 for g in gs) for gs in itertools.combinations(U,3)) for r in rows):continue
 if any(not productspecial(i,j) for i,j in itertools.combinations(U,2) if i//3!=j//3):continue
 if eqs(U):out.append(tuple(U))
print(len(out),collections.Counter(map(len,out)),out[:10])
open('p0surv.json','w').write(json.dumps(out))
