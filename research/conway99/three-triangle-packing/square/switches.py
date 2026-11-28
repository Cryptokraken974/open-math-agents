from norm import bareiss
from itertools import combinations
from pathlib import Path
from math import isqrt
import sys
g=list(map(int,Path('cyclic.txt').read_text().split()))
B=range(4,48)
def forms(h):
 return ([[27*(i==j)-9*(h[i]>>j&1)+1 for j in B] for i in B],[[44*(i==j)+11*(h[i]>>j&1)-2 for j in B] for i in B])
from collections import Counter
C=Counter()
for i,j in combinations(range(4),2):
 e=[(a,b) for a in range(8+10*i,18+10*i) for b in range(8+10*j,18+10*j) if g[a]>>b&1]
 for (a,b),(c,d) in combinations(e,2):
  if a==c or b==d or g[a]>>d&1 or g[c]>>b&1:continue
  C["simple switches"]+=1
  h=g[:]
  for u,v in [(a,b),(c,d),(a,d),(c,b)]:h[u]^=1<<v;h[v]^=1<<u
  if any((h[u]&h[v]).bit_count()+(h[u]>>v&1)>2 for u,v in combinations(range(48),2)):continue
  C["pair caps"]+=1
  P,Q=forms(h);t=bareiss(P)
  if t>0 and bareiss(Q)>0:
   C["both positive definite"]+=1
   C["square" if isqrt(t)**2==t else "nonsquare"]+=1
print(dict(C))
assert dict(C)=={"simple switches":480,"pair caps":155,"both positive definite":25,"nonsquare":25}
