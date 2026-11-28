from fractions import Fraction as F
from math import isqrt
for n in range(85,144):
    q=2*n-144
    a=(q-F(49,4))/(n*q)
    assert a<=F(1,128) and F(49,4)+a*196<14 and q<n
    if q==26: assert 2*n%13
    else: assert q>26
Q=[q for q in range(1,13) if 144%q==0 and (144+q-(144+q)//q)%7==0]
assert Q==[1,3,8] and all(isqrt(49-4*q)**2!=49-4*q and 144//q!=24 for q in Q)
T=[(a,b,c) for a in range(0,25,5) for b in range(0,15,3) for c in range(13) if (not a or a>=7) and (a+b+c)%7==0 and 6*a+10*b+12*c==144]
assert T==[(0,12,2)]
print('85–143 height inequalities checked; 145–156 survivors before trace:',Q,'order-144 profiles:',T)
