"""Enumerate every signed quotient eigenvector and every equitable 4-color partition."""
from pathlib import Path
from itertools import combinations
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent));from unsplit import eliminate
m=40;full=(1<<40)-1
def signs(H,a):
    R,cols=eliminate([[int(j in H[i])-a*int(i==j) for j in range(m)] for i in range(m)],m,101)
    free=sorted(set(range(m))-set(cols));out=set()
    for mask in range(1<<(len(free)-1)):
        z=[1]*m
        for j,k in enumerate(free[1:]):z[k]=-1 if mask>>j&1 else 1
        for r,p in zip(R,cols):z[p]=-sum(r[j]*z[j] for j in free)%101
        if any(v not in (100,1,-1) for v in z):continue
        z=[1 if v==1 else -1 for v in z]
        if not all(sum(z[j] for j in N)==a*z[i] for i,N in enumerate(H)):continue
        s=sum(1<<j for j,v in enumerate(z) if v==1);out.add(min(s,full^s))
    return out
def graph(g,S):
    table=Path(f'tables/{g}.bin').read_bytes()
    return [{table[40*i+s] for s in S} for i in range(40)]
def partitions(H):
    pos=signs(H,1);neg=signs(H,-1);groups=set()
    for u,v in combinations(neg,2):
        a=u^v
        if min(a,full^a) not in pos:continue
        C=tuple(sorted([u&v,(full^u)&v,u&(full^v),(full^u)&(full^v)]))
        assert all(c.bit_count()==10 for c in C)
        members={j:y for y,c in enumerate(C) for j in range(40) if c>>j&1}
        if all(sum(members[j]==members[i] for j in H[i])==1 for i in range(40)):groups.add(C)
    return groups
if __name__=='__main__':
    out=[]
    for row in Path('survivors.txt').read_text().splitlines():
        g,*S=map(int,row.split());G=graph(g,S);P=partitions(G)
        print(g,S,len(P),flush=True)
        for pp in P:out.append((g,*S,*pp))
    Path('colored.txt').write_text(''.join(' '.join(map(str,ix))+'\n' for ix in out))
