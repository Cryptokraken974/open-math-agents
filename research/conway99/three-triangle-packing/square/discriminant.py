from itertools import combinations
from math import isqrt
from pathlib import Path
from norm import bareiss

base=Path(__file__).resolve().parent
g=list(map(int,(base/'square-rejected.txt').read_text().split()))
orig=list(map(int,(base/'cyclic.txt').read_text().split()))
for i,j in ((8,25),(13,21),(8,21),(13,25)):
    orig[i]^=1<<j;orig[j]^=1<<i
assert g==orig
for i in range(48):
    assert not (g[i]>>i&1)
    if i<4:assert g[i].bit_count()==14
for i,j in combinations(range(48),2):
    assert g[i]>>j&1==g[j]>>i&1
    k=(g[i]&g[j]).bit_count()+((g[i]>>j)&1)
    assert k<=2
    if i<4:assert k==2
B=range(4,48)
minus=[[27*(i==j)-9*(g[i]>>j&1)+1 for j in B] for i in B]
plus=[[44*(i==j)+11*(g[i]>>j&1)-2 for j in B] for i in B]
d=bareiss(minus);e=bareiss(plus)
assert min(d,e)>0 and isqrt(d)**2<d<(isqrt(d)+1)**2
print('Both 44-point Gram matrices positive definite. Minus-four determinant',d,'between consecutive squares at',isqrt(d))
