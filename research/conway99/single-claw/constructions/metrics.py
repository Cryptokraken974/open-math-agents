from pathlib import Path
from itertools import combinations
from collections import Counter
import sys
def metrics(file):
    rows=[set() for _ in range(84)]
    for l in Path(file).read_text().splitlines():
        i,j=map(int,l.split())
        assert i!=j and 0<=i<84 and 0<=j<84 and j not in rows[i]
        rows[i].add(j);rows[j].add(i)
    assert all(len(row)==12 for row in rows)
    c=Counter((j in rows[i])+len(rows[i]&rows[j]) for i,j in combinations(range(84),2))
    bad=sum(v for k,v in c.items() if k not in [1,2])
    return bad,dict(sorted(c.items()))
if __name__=='__main__':
    for f in sys.argv[1:]: print(f,*metrics(f))
