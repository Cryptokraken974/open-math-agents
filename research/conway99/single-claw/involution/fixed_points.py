"""Arithmetic closure of the involution fixed-point identities."""
from math import comb
answers=[]
for f in range(1,99,2):
    ds=[d for d in range(0,15,2) if 1+d*d//2<=f<=8+comb(d,2)]
    if not ds:continue
    assert len(ds)<=2
    for k in ([f] if len(ds)==1 else range(f+1)):
        degrees=[ds[0]]*k+[ds[-1]]*(f-k)
        e=f*(8-f)+sum(comb(d,2) for d in degrees)
        if not (0<=2*e<=99-f):continue
        if sum(degrees)%6 or (2*e+4*f-18)%7:continue
        answers.append((f,e,tuple(degrees)))
assert answers==[(1,7,(0,))]
print(answers)
