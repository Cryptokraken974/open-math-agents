"""Independent replay of the prime windows and both finite exhaustive outputs."""
from ast import literal_eval
from math import isqrt
from pathlib import Path
def factors(n):
    parts=[]
    p=2
    while p*p<=n:
        while n%p==0:
            parts.append(p)
            n//=p
        p=3 if p==2 else p+2
    return parts+([n] if n>1 else [])
def phi(n):
    r=n
    for p in set(factors(n)):r-=r//p
    return r
for line in Path('crossing-witnesses.log').read_text().splitlines():
    before,rest=line.split('[',1)
    arr,last=rest.split(']',1)
    L,b,c,s=map(int,before.split())
    xs=literal_eval('['+arr+']')
    assert c-b==L and 216*L**3<=b and s<=4*c*c
    assert factors(s+1)==[s+1]
    for cut,x in zip(range(c-1,b-1,-1),xs,strict=True):
        assert x==2*cut+1+s and factors(x)==[x]
        s=phi(x)
        if cut>b:assert s<=4*cut*cut
    assert s==int(last) and s>4*b*b
    print('verified seeded prime-only crossing',L,b,s)
for left,right in [('high-window.log','high-window-replay.log'),('dyadic-high.log','dyadic-high-replay.log')]:
    rows=[list(map(int,l.split())) for l in Path(left).read_text().splitlines()]
    other=[list(map(int,l.split())) for l in Path(right).read_text().splitlines()]
    assert len(rows)==len(other)==3 and [r[0] for r in rows]==[400,800,1600]
    for r,z in zip(rows,other,strict=True):
        assert z[:-1]==r
        b,c,cnt,wait,length=r
        assert cnt==2*c*c+1 and wait<length==c-b
        s=z[-1]
        for k in range(c,c-wait,-1):
            x=2*k-1+s
            assert x>(1 if c==2*b else 3)*b*b
            s=phi(x)
        assert s+2*(c-wait)-1<=(1 if c==2*b else 3)*b*b
    print('verified exhaustive outputs and extremal seeds',left,sum(r[2] for r in rows))
