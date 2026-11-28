"""Usage: python3 verify.py packing.txt. Uses only the standard library."""
from itertools import combinations
from pathlib import Path
import sys
def check(path):
    lines=Path(path).read_text().splitlines(); tags=list(map(int,lines[0].split()))
    assert len(tags)==90 and all(0<=t<512 and all(((t>>i)&7).bit_count()<=1 for i in (0,3,6)) for t in tags)
    assert all(sum((t>>i)&1 for t in tags)==12 for i in range(9))
    assert all(sum((t>>i)&(t>>j)&1 for t in tags)==(0 if i//3==j//3 else 2) for i,j in combinations(range(9),2))
    A=[set() for _ in tags];r=[x.bit_count() for x in tags]
    for row in lines[1:]:
        i,j=map(int,row.split());assert 0<=i<j<90 and j not in A[i]
        A[i].add(j);A[j].add(i)
    gap=0;score=0;bad=0
    for i,j in combinations(range(90),2):
        edge=int(j in A[i]);d=2-edge-len(A[i]&A[j])-(tags[i]&tags[j]).bit_count()
        assert d>=0
        gap+=2*d;bad+=int(d!=0); score+=edge*(28-r[i]-r[j])
    err=sum((len(A[i])+r[i]-14)**2 for i in range(90))
    assert 2*(14832-score)==gap+err
    if score==14832:
        G=[{j for j in range(9) if i//3==j//3 and i!=j}|{9+j for j,t in enumerate(tags) if t>>i&1} for i in range(9)]
        G+=[{j for j in range(9) if t>>j&1}|{9+j for j in A[i]} for i,t in enumerate(tags)]
        assert all(len(v)==14 for v in G)
        assert all(len(G[i]&G[j])==2-int(j in G[i]) for i,j in combinations(range(99),2))
    print('Exterior edges',len(lines)-1,'score',score,'of 14832; degree squared error',err,'ordered-pair deficit',gap,'unsaturated unordered pairs',bad)
if __name__=='__main__':check(sys.argv[1])
