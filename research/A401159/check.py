from itertools import product
from math import comb

def literal(n,m):
    count = 0
    for cols in product(range(1<<n), repeat=m):
        if any(c.bit_count()>2 for c in cols):
            continue
        if any(sum((c>>i)&1 for c in cols)>2 for i in range(n)):
            continue
        count += 1
    return count

for n in range(7):
    b = 1+n+comb(n,2)
    assert literal(n,2) == b**2
    assert literal(n,3) == b**3-n**4+comb(n,2)
print('All binary matrices checked for n=0..6 and m=2,3.')
