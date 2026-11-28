"""Extract only D and the pivot signed rows from a verified 243-vertex graph.
Check all other signs and the ultimately reconstructed original graph independently."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from controls import ternary,verify_graph
from parity_lift import parity_lift
from solve import initial,complete_signs,near_and_full,propagation,solve,column_solution

def run():
    A=ternary(); k=verify_graph(A); near=A[0]
    rel=[]
    for a in sorted(near):
        if a in rel:continue
        mate,=near&A[a]
        rel.extend([a,mate])
    labs={v:i for i,v in enumerate(rel)}
    xmap={tuple(sorted(labs[p] for p in near&A[x])):x for x in range(1,len(A)) if x not in near}
    pairs=sorted(p for p in xmap if p[0]>=2)
    far=[xmap[p] for p in pairs]
    D=[{j for j,v in enumerate(far) if v in A[x]} for x in far]
    gg=solve(k,D); assert gg and verify_graph(gg)==k; print("Unseeded far-only reconstruction accepted with all pairs verified",flush=True)
    data=initial(k,D)
    E,C,G,choices,S,coeff=data
    e,r=parity_lift(C,G)
    print("Global signed-pair mod-four system: variables",sum(c==1 for row in C for c in row),"nullity",e)
    propagated,deg=propagation(k,data)
    print("Minimum saturated-overlap degree in each label column:",deg)
    determined=column_solution(data)
    print("All signed columns forced up to one overall sign by complementary ranks:",determined is not None)
    d=k-2
    N=rel[2:]+[xmap[(0,p)] for p in range(2,k)]+[xmap[(1,p)] for p in range(2,k)]
    truth=[[int(y in A[x]) for y in N] for x in far]
    anchors=[tuple(truth[i][d+j]-truth[i][2*d+j] for j in range(d)) for i in S]
    T=complete_signs(k,D,data,anchors)
    assert T==truth
    full=near_and_full(k,D,T)
    ids=[0,rel[0],rel[1]]+N+far
    assert all({ids[j] for j in full[i]}==A[x] for i,x in enumerate(ids))
    swapped=[0,rel[1],rel[0]]+N[:d]+N[2*d:]+N[d:2*d]+far
    assert any(all({mapping[j] for j in gg[i]}==A[x] for i,x in enumerate(mapping)) for mapping in (ids,swapped))
    print('Unseeded graph agrees edge-for-edge with the input up to the stated global interchange.')
    print('k',k,'far',len(far),'signed rank',len(S),'pivot domain sizes',
          [len(choices[s]) for s in S])
    print('All',len(far)-len(S),'remaining signed rows forced correctly. All',len(A),
          'vertices reconstructed, every edge and every pair checked.')
if __name__=='__main__':run()
