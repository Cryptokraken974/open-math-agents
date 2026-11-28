"""Exact counts for bilinear, sign-quotient incidence graphs over F_13."""
from collections import Counter
from itertools import combinations, product
P = sorted({min((x,y),((-x)%13,(-y)%13)) for x,y in product(range(13),repeat=2) if x or y})
assert len(P)==84
forms={"alternating": lambda x,y:x[0]*y[1]-x[1]*y[0],
       "split": lambda x,y:x[0]*y[1]+x[1]*y[0],
       "nonsplit": lambda x,y:x[0]*y[0]-2*x[1]*y[1]}
for name,B in forms.items():
    edges=[(i,j) for i,j in combinations(range(84),2) if B(P[i],P[j])%13 in (1,12)]
    adj=[set() for p in P]
    for i,j in edges:adj[i].add(j);adj[j].add(i)
    hist=Counter(len(adj[i]&adj[j]) for i,j in edges)
    assert max(len(adj[i]&adj[j]) for i,j in combinations(range(84),2))==2
    tri=sum(a*b for a,b in hist.items())//3
    p=(hist[2]+4)//5
    x=max(p,(tri-140+1)//2)
    print(name,len(edges),sorted(hist.items()),tri,"pair-cap deletions",max(p,(tri-168+1)//2),
          "Conway-exterior deletions",x,"insertions",x-(len(edges)-504))
