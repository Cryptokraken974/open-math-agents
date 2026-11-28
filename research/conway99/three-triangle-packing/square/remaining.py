from itertools import combinations,product
from pathlib import Path
from norm import bareiss,inverse
samples=list(map(int,Path('cyclic.txt').read_text().split()))
def links():
 for a,b,c,d in product(range(5),repeat=4):yield ((0,0,a),(0,1,b),(1,0,c),(1,1,d))
 for s in range(2):
  for a,b in combinations(range(5),2):
   for c,d in combinations(range(5),2):yield ((0,s,a),(0,s,b),(1,1-s,c),(1,1-s,d))
def make(k,l):
 g=samples[:];es=list(links())
 for i,n in ((0,k),(1,l)):
  L=8+10*i;R=L+20
  for p in range(L,L+10):g[p]&=~(1023<<R)
  for p in range(R,R+10):g[p]&=~(1023<<L)
  for a,b,s in es[n]:
   for j in range(5):
    u=L+5*a+j;v=R+5*b+(j+s)%5;g[u]|=1<<v;g[v]|=1<<u
 return g
for line in Path('family-left.txt').read_text().splitlines():
 a,b,_=line.split();g=make(int(a),int(b));B=range(4,48)
 K=[[27*(i==j)-9*(g[i]>>j&1)+1 for j in B] for i in B]
 E=[[44*(i==j)+11*(g[i]>>j&1)-2 for j in B] for i in B]
 d=bareiss(K);e=bareiss(E)
 assert (d>0 and e>0)==((int(a),int(b)) in {(204,86),(584,222)})
 print(a,b,'both noncentral PD',d>0,e>0,'Kdet',d)
 if d>0 and e>0:Path('candidate_'+a+'_'+b+'.txt').write_text(' '.join(map(str,g))+'\n')
