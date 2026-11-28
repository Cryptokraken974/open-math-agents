"""Check the rank/PSD criterion on 92 vertices and recover the seven missing vertices."""
import argparse
from itertools import combinations, product
import json
import random


def is_psd_with_rank_at_most(matrix, limit):
    """Integer, fraction-free symmetric elimination. Positive pivots preserve inertia."""
    a=matrix
    for rank in range(limit+1):
        diag=[a[i][i] for i in range(len(a))]
        if min(diag)<0:
            return False
        if max(diag)==0:
            return all(x==0 for row in a for x in row)
        if rank==limit:
            return False
        p=diag.index(max(diag))
        remaining=[i for i in range(len(a)) if i!=p]
        a=[[a[p][p]*a[i][j]-a[i][p]*a[p][j] for j in remaining] for i in remaining]


def raw_gram(adj, degree, i, j):
    return 2 + (degree-2)*(i==j) - (adj[i]&adj[j]).bit_count() - ((adj[i]>>j)&1)


def complete(adj, degree, original_order):
    rows=list(adj)
    n=len(rows)
    k=original_order-n
    assert 1<=k<=7
    b=[degree-r.bit_count() for r in rows]
    c=[[k*raw_gram(rows,degree,i,j)-b[i]*b[j] for j in range(n)] for i in range(n)]
    if not is_psd_with_rank_at_most(c,k-1):
        return None
    while len(rows)<original_order:
        n=len(rows)
        pivot=next(i for i,r in enumerate(rows) if r.bit_count()==degree-1)
        column=[raw_gram(rows,degree,pivot,j) for j in range(n)]
        assert all(x in (0,1) for x in column) and column[pivot]==1
        for i,x in enumerate(column):
            rows[i]|=x<<n
        rows.append(sum(x<<i for i,x in enumerate(column)))
    assert all(row.bit_count()==degree and not (row>>i)&1 for i,row in enumerate(rows))
    assert all((rows[i]&rows[j]).bit_count()==2-((rows[i]>>j)&1)
               for i,j in combinations(range(len(rows)),2))
    return rows


def ternary_graph():
    points=list(product(range(3),repeat=5))
    ids={p:i for i,p in enumerate(points)}
    v=(1,0,0,0,0)
    directions=[]
    for _ in range(11):
        directions.extend((v,tuple(-x%3 for x in v)))
        v=tuple(((v[i-1] if i else 0)-v[-1]*a)%3 for i,a in enumerate((2,0,1,2,1)))
    return [sum(1<<ids[tuple((a+b)%3 for a,b in zip(v,p))] for v in directions) for p in points]


def control():
    graph=ternary_graph()
    for seed in (0,71,191,839,1944):
        vertices=list(range(243))
        random.Random(seed).shuffle(vertices)
        old=vertices[:-7]
        def restrict(row):
            return sum(1<<j for j,v in enumerate(old) if row>>v&1)
        sub=[restrict(graph[v]) for v in old]
        answer=complete(sub,22,243)
        assert answer is not None
        mask=(1<<len(old))-1
        assert {v&mask for v in answer[-7:]}=={restrict(graph[v]) for v in vertices[-7:]}
        print(f"Recovered all seven hidden neighborhoods for shuffle {seed}; all 29,403 pairs passed.")
    sub[0]^=2
    sub[1]^=1
    assert complete(sub,22,243) is None
    print("Rejected a one-edge perturbation by the PSD/rank check.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate",nargs="?",help="JSON array of edges on vertices 0..91")
    parser.add_argument("--output",help="optional output JSON edge list")
    args=parser.parse_args()
    if args.candidate:
        with open(args.candidate) as f:edges=json.load(f)
        rows=[0]*92
        for i,j in edges:
            if not(0<=i<92 and 0<=j<92) or i==j or rows[i]>>j&1:raise ValueError("invalid edge")
            rows[i]|=1<<j
            rows[j]|=1<<i
        answer=complete(rows,14,99)
        if answer is None:print("Failed PSD/rank criterion.")
        else:
            print("Reconstructed a Conway graph; all 4,851 pairs passed.")
            if args.output:
                with open(args.output,"w") as f:
                    json.dump([[i,j] for i,j in combinations(range(99),2) if answer[i]>>j&1],f)
    else:
        control()
