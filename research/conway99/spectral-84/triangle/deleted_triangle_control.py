"""Stdlib exact controls for triangle-deletion spectral reconstruction."""
from itertools import combinations
from pathlib import Path
import runpy

control = runpy.run_path(str(Path(__file__).resolve().parents[1] / "rooted_control.py"))


def traces():
    # Power sums of the roots of x²−11x−36.
    q=[2, 11]
    for _ in range(2,5):
        q.append(11*q[-1]+36*q[-2])
    trace=[q[i]+51*3**i+41*(-4)**i+2*int(i==0) for i in range(5)]
    assert trace[0]==96 and trace[1]==0 and trace[2]==1308
    # (x²+x−12)^2 = x^4+2x^3−23x^2−24x+144.
    assert sum(x*y for x,y in zip(trace,[144,-24,-23,2,1]))==35568
    print("96-vertex target power sums through 4:",trace)


def reconstruct_triangles(graph):
    v=len(graph);k=graph[0].bit_count()
    triangles=[(a,b,c) for a,b in combinations(range(v),2) if (graph[a]>>b)&1
               for c in control['indices'](graph[a]&graph[b]) if c>b]
    for tri in triangles:
        lost=control['mask'](tri)
        old=[x for x in range(v) if not ((lost>>x)&1)]
        adj={x:graph[x]&~lost for x in old}
        low=[x for x in old if adj[x].bit_count()<k]
        expected={graph[t]&~lost for t in tri}
        fibers=set()
        for i in low:
            fiber=0
            for j in low:
                # R=2J+(k−2)I-B²−B.
                value=2+(k-2)*int(i==j)-(adj[i]&adj[j]).bit_count()-((adj[i]>>j)&1)
                assert value in (0,1)
                fiber|=value<<j
            fibers.add(fiber)
        assert fibers==expected
        for i in old:
            near=i in low
            assert all((adj[i]&f).bit_count()==(1 if near else 2) for f in fibers)
    print(f"{v}-vertex graph: all {len(triangles)} triangle deletions reconstructed")


if __name__=='__main__':
    traces()
    reconstruct_triangles(control['rook']())
    reconstruct_triangles(control['ternary_graph']())
