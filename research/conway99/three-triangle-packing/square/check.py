"""Check the graph and signed-vector certificates without using either search program."""
from gzip import open as gzopen
from itertools import combinations, zip_longest
from pathlib import Path

base=Path(__file__).resolve().parent
rows=base.joinpath('first-rows.txt').read_text().splitlines()
labels=[(i,j) for i,j in combinations(range(12),2) if i//2!=j//2 and (i,j)!=(0,2)]
basis=[i for i in range(48) if i not in (0,1,2,4)]
assert len(rows)==17792
with gzopen(base/'squares.txt.gz','rt') as graphs, gzopen(base/'negative.txt.gz','rt') as vectors:
    done=0
    for index,(graph,witness,row) in enumerate(zip_longest(graphs,vectors,rows)):
        id_,*g=map(int,graph.split());id2,*v=map(int,witness.split())
        assert id_==id2==index and len(g)==48 and len(v)==44
        assert all(0<=m<1<<48 and not (m>>i&1) and m.bit_count()<=14 for i,m in enumerate(g))
        assert all(g[i].bit_count()==14 for i in [0,1,2,4])
        for i,j in combinations(range(48),2):
            a=g[i]>>j&1
            assert a==(g[j]>>i&1)
            count=(g[i]&g[j]).bit_count()+a
            assert count<=2
            if i in (0,1,2,4) or j in (0,1,2,4):assert count==2
        assert [i for i in range(48) if g[0]>>i&1]==list(range(2,16))
        assert [i for i in range(48) if g[1]>>i&1]==[2,4]+list(range(16,28))
        assert [i for i in range(48) if (g[0]&g[1])>>i&1]==[2,4]
        assert all(g[i+2]>>(2+(i^1))&1 for i in range(14))
        rowmask=[]
        for i in range(16,28):
            p,q=[j for j in range(14) if g[i]>>(2+j)&1]
            if q<12:rowmask.append(labels.index((p,q)))
        assert sorted(rowmask)==sorted(map(int,row.split()[1:]))
        quadratic=27*sum(t*t for t in v)+sum(v)**2-18*sum(v[s]*v[t] for s,t in combinations(range(44),2) if g[basis[s]]>>basis[t]&1)
        assert quadratic<0
        done+=1
print('Verified',done,'first rows, fully saturated four-corner neighborhoods, graphs and negative integer certificates.')
