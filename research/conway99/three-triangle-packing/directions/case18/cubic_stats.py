import gzip
from collections import Counter
from itertools import combinations
from pathlib import Path
root=Path(__file__).parent
def load(s,n=18):
 A=[0]*n
 for k,(i,j) in enumerate((i,j) for j in range(n) for i in range(j)):
  if (ord(s[1+k//6])-63)>>(5-k%6)&1:A[i]|=1<<j;A[j]|=1<<i
 return A
def pairs(n):return combinations(range(n),2)
def tri(A):return [(i,j,k) for i in range(len(A)) for j in range(i) if A[i]>>j&1 for k in range(j) if A[i]&A[j]&(1<<k)]
if __name__=='__main__':
 stats=Counter();dest=[]
 for s in gzip.decompress((root/'cubic18.g6.gz').read_bytes()).decode().splitlines():
  A=load(s);T=tri(A);stats[len(T)]+=1
  if len(T)!=4 or len(set().union(*map(set,T)))<12:continue
  if any((A[i]&A[j]).bit_count()+(A[i]>>j&1)>2 for i,j in pairs(18)):continue
  ok=True
  for i,j in pairs(18):
   if (A[i]&A[j]).bit_count()!=2:continue
   p,q=[k for k in range(18) if A[i]&A[j]&(1<<k)]
   red=lambda a,b:any(a in t and b in t for t in T)
   if red(i,p)!=red(j,q) or red(i,q)!=red(j,p):ok=False;break
  if ok:dest.append(s)
 print(stats,'surviving',len(dest));(root/'baselines.g6').write_text('\n'.join(dest)+'\n')
