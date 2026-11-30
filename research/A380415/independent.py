from math import gcd
from functools import cache

@cache
def phi(n):
    m, ans, p = n, n, 2
    while p*p <= m:
        if m % p == 0:
            ans -= ans//p
            while m % p == 0:
                m //= p
        p = 3 if p == 2 else p+2
    return ans if m == 1 else ans-ans//m

def fold(depth,seed):
    for i in range(depth,0,-1):
        seed=phi(2*i-1+seed)
    return seed

allowed={1,2,6,12,18,20,22,36,42,48,72,96,108}
for n in range(1,400):
    v=fold(n,0)
    assert v in allowed and (n<320 or v==20)
assert fold(320,62)==48
# Independent backward propagation for every horizon. The set union adds
# the shorter horizon that starts at this level with inner value zero.
states={0}
for i in range(100000,400,-1):
    states={phi(2*i-1+s) for s in states} | {0}
assert len(states)==29 and max(states)==6828
assert all(fold(400,s)==20 for s in states)
print('Checked both conjectures for every horizon through 100000.')
print('At level 400:',sorted(states))
