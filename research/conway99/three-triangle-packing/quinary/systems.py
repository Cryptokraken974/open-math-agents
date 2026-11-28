"""Moment systems for quinary labelings. Columns are possible local vertex types."""
from itertools import combinations_with_replacement

def types(ns,t,q):
 for i,ni in enumerate(ns):
  if ni==0:continue
  for a in range(8):
   for b in range(8-a):
    c=7-a-b; d=[0]*5
    if i==4:d=[a,b,a,b,2*c]
    else:
     d[4]=a;d[i]=b;d[(i+1)%4]=b;d[(i+2)%4]=a;d[(i-1)%4]=2*c
    if any(d[j]>ns[j]-(i==j) for j in range(5)):continue
    yield i,d

def general_system(inst):
 ns,t,q,Q=inst;cols=list(types(ns,t,q));rows=[];rhs=[]
 def eq(coefs,z):
  rows.append(coefs);rhs.append(z)
 for i,ni in enumerate(ns):
  eq([int(i==k) for k,d in cols],ni)
  for j in range(5):eq([d[j] if i==k else 0 for k,d in cols],Q[i][j])
 for i,j in combinations_with_replacement(range(5),2):
  eq([d[i]*d[j] for k,d in cols],12*ns[i]*(i==j)+2*ns[i]*ns[j]-Q[i][j])
 return rows,rhs

def rooted_system(inst):
 ns,t,q,Q=inst
 cols=[]
 names=[0,1,2,3,4,5,6]  # 4=root;5=boundary;6=zero exterior
 for cls in names:
  row=[]
  for a in range(8):
   for b in range(8-a):
    c=7-a-b; d=[0]*5
    if cls>=4:
     d=[a,b,a,b,2*c]
     if cls==4 and (a or b):continue
     if cls in [5,6] and c<1:continue
    else:
     if a<2:continue
     d[4]=a;d[cls]=b;d[(cls+1)%4]=b;d[(cls+2)%4]=a;d[(cls-1)%4]=2*c
    if any(d[j]>ns[j]-(min(cls,4)==j) for j in range(5)):continue
    cols.append((cls,d))
 rows=[]; rhs=[];rnames=[]
 def eq(coefs,z,name):
  rows.append(coefs);rhs.append(z);rnames.append(name)
 for i in range(7):
  eq([int(i==k) for k,d in cols],(ns[:4]+[1,14,ns[4]-15])[i],'count'+str(i))
 for i in range(4):
  for j in range(5):
   eq([d[j] if i==k else 0 for k,d in cols],Q[i][j],'sum%d,%d'%(i,j))
 for i in [5,6]:
  for j in range(4):
   n=2*ns[j] if i==5 else Q[4][j]-2*ns[j]
   eq([d[j] if i==k else 0 for k,d in cols],n,'sum%d,%d'%(i,j))
 for i,j in combinations_with_replacement(range(5),2):
  z=12*ns[i]*(i==j)+2*ns[i]*ns[j]-Q[i][j]
  eq([d[i]*d[j] for k,d in cols],z,'square%d,%d'%(i,j))
 return rows,rhs
