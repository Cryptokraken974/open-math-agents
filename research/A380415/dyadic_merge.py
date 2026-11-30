"""Count the deepest cut shared by all horizons in [N,2N]."""
from ratio_cover import phi
import sys
def cover(N):
    values=set()
    half_count=None
    for b in range(2*N,-1,-1):
        if b>=N:values.add(0)
        if b==N//2:half_count=len(values)
        if b<N and len(values)==1:
            return b,next(iter(values)),half_count
        values={phi(2*b-1+s) for s in values} if b else values
    return None,None,half_count
for k in range(int(sys.argv[1])):
    N=400*2**k
    print(N,*cover(N),flush=True)
