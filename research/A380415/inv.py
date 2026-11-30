from sympy import divisors, isprime
from functools import cache
@cache
def inv(t,least=3):
    if t==1:return (1,)
    out=[]
    for d in divisors(t):
        p=d+1
        if p<least or not isprime(p):continue
        q=p
        rem=t//d
        while True:
            out.extend(q*x for x in inv(rem,p+1))
            if rem%p:break
            q*=p;rem//=p
    return tuple(out)

for out in (1,2,6,12,18,22,36,42,48,72,96,108):
    S={out}
    for i in range(1,1001):
        S={m-(2*i-1) for t in S if t>0 for m in inv(t) if m>=2*i-1}
        if i%25==0:print(out,i,len(S),max(S,default=0),flush=True)
        if not S or len(S)>30000:print('END',out,i,len(S),flush=True);break
