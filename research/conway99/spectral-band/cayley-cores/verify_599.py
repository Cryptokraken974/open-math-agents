from itertools import combinations
from zipfile import ZipFile
from pathlib import Path
import json,random
p=Path(__file__).resolve().parent
def main():
    n=100
    with ZipFile(p/'group_tables.zip') as z: table=z.read('100-14.bin')
    steps=(6,45,11,94,26,75,47,65,68,71,81,91)
    base=[{table[x*n+i] for i in steps} - {0} for x in range(n)]
    base[0]=set()
    def insertable(G,u,v):
        def slack(i,j):
            return 2 - int(j in G[i]) - len(G[i]&G[j])
        return (v not in G[u] and slack(u,v)>0 and
                all(slack(x,v)>0 for x in G[u]) and all(slack(y,u)>0 for y in G[v]))
    opts=[(u,v) for u,v in combinations(range(1,n),2) if insertable(base,u,v)]
    assert len(opts)==49
    rng=random.Random(9663)
    for _ in range(250):
        G=[row.copy() for row in base]
        rng.shuffle(opts)
        for u,v in opts:
            if insertable(G,u,v): G[u].add(v);G[v].add(u)
        E=[[x-1,y-1] for x,y in combinations(range(1,n),2) if y in G[x]]
        if len(E)==599:
            assert all(len(G[x]&G[y])+int(y in G[x])<=2 for x,y in combinations(range(1,n),2))
            expected=p/'packing-599.json'
            if expected.exists(): assert json.loads(expected.read_text())==E
            else: expected.write_text(json.dumps(E))
            print('599-edge equality witness checked on all 4,851 pairs');return
    raise AssertionError('witness missing')
if __name__=='__main__':main()
