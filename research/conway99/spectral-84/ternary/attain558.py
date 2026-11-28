"""Verify the 558-edge extremizer independently using only Python 3."""
from itertools import combinations, product
from collections import Counter
from pathlib import Path
from argparse import ArgumentParser

parser=ArgumentParser()
parser.add_argument("--export",metavar="FILE",help="optional path for the 558 relabeled edges")
args=parser.parse_args()
P=list(product(range(3),repeat=5))
# Directions are the powers 1,t,...,t^10 with both signs, modulo
# t^5+t^4+2t^3+t^2+2 over F_3. Polynomial arithmetic is ascending.
f=[2,0,1,2,1,1]
ds=set()
for i in range(11):
    c=[0]*i+[1]
    while len(c)>5:
        lead=c[-1];off=len(c)-6
        for j,a in enumerate(f): c[off+j]=(c[off+j]-lead*a)%3
        c.pop()
    c+= [0]*(5-len(c))
    ds.update(tuple(sign*k%3 for k in c) for sign in [-1,1])
D=[set() for _ in P]
for i,j in combinations(range(len(P)),2):
    if tuple((a-b)%3 for a,b in zip(P[i],P[j])) in ds:
        D[i].add(j);D[j].add(i)
assert all(len(a)==22 for a in D)
assert all(len(D[i]&D[j])==2-(j in D[i]) for i,j in combinations(range(243),2))
M=[(0,1,1,2,1),(2,1,1,0,0),(1,0,1,2,2)]
B={0,3,5,7,8,10,13,14,15,16,17}
def block(x):
   z=[sum(v*w for v,w in zip(x,row))%3 for row in M]
   return 9*z[0]+3*z[1]+z[2]
S={i for i,p in enumerate(P) if block(p) in B}
s=sorted(S); E=[(i,j) for i,j in combinations(range(len(s)),2) if s[i] in D[s[j]]]
assert len(S)==99 and len(E)==558
t=[len(N&S)-4*(i in S) for i,N in enumerate(D)]
assert Counter(t)=={7:162,8:81}
T={i for i,v in enumerate(t) if v==8}
assert len(S&T)==27 and all(len(N&T)+5*(i in T)==9 for i,N in enumerate(D))
print(len(E),Counter(len(D[i]&S) for i in S),Counter(len(D[i]&S) for i in set(range(243))-S))
if args.export: Path(args.export).write_text("".join(f"{i} {j}\n" for i,j in E))
