"""Exact ternary fiber and incidence rank certificate, Python 3.8+."""
from math import comb
from refine import get,fil

def k(j,w):
    return sum((-1)**i * 2**(j-i) * comb(w,i) * comb(99-w,j-i)
               for i in range(max(0, j+w-99),min(w,j)+1))

m={2:0,4:4158,6:97944,7:1663200}
mult={2:4474,4:571,6:7,7:11}
def p(w):
    return sum(mult[j]*(k(j,w)-m[j]) for j in m)

profiles={}
for a in range(1,34):
    for b in range(a, (99-a)//2+1):
        c=99-a-b
        ts=[t for t in get(a,b,c) if fil(a,b,c,t)]
        if ts: profiles[(a,b,c)]=ts
assert len(profiles)==12 and sum(map(len,profiles.values()))==107
for f,ts in profiles.items():
    print(f, 'rainbow triangles:', min(ts), 'through', max(ts), 'in steps of 3')
    assert ts==list(range(min(ts), max(ts)+1, 3))
base=p(0)+2*p(99)
worst=max(2*sum(p(99-a) for a in f) for f in profiles)
assert (base,worst)==(21189866647950,-101024982)
assert 3*(-worst)+6*base < 3**13*(-worst)
print('Projective profile counting:',base,worst,'implies |kernel| < 3^13.')
