"""Recover the actual inputs at the last merger of each full dyadic band."""
from math import gcd
from functools import reduce
from ratio_cover import phi
import sys
def check(N):
    states=set()
    for b in range(2*N,0,-1):
        if b>=N:states.add(0)
        inputs=sorted(2*b-1+s for s in states)
        outputs={phi(x) for x in inputs}
        if b<=N and len(outputs)==1:
            g=reduce(gcd,inputs)
            return b-1,outputs.pop(),g,[x//g for x in inputs]
        states=outputs
    raise ValueError(N)
if __name__=='__main__':
    for j in range(int(sys.argv[1])):
        N=400*2**j
        print(N,*check(N),flush=True)
