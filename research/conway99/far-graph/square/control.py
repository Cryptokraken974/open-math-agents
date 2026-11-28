"""Square-seed counts and boundary-only decoder. Python 3.10+, no dependencies."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import random


def check_srg(graph, degree):
    assert all(len(row) == degree for row in graph)
    for i, j in combinations(range(len(graph)), 2):
        assert (i in graph[j]) == (j in graph[i])
        assert len(graph[i] & graph[j]) == 2 - (j in graph[i])


def rook():
    cells = list(product(range(3), repeat=2))
    return [{j for j, q in enumerate(cells) if p != q and (p[0] == q[0] or p[1] == q[1])}
            for p in cells]


def ternary():
    # Cayley connection set of 11 vectors and their negatives in F_3^5.
    directions = set()
    v = (1, 0, 0, 0, 0)
    for _ in range(11):
        directions.update((v, tuple(-a % 3 for a in v)))
        v = tuple(((v[i-1] if i else 0) - v[-1]*c) % 3
                  for i, c in enumerate((2, 0, 1, 2, 1)))
    vertices = list(product(range(3), repeat=5))
    indices = {p: i for i, p in enumerate(vertices)}
    return [{indices[tuple((a+b) % 3 for a,b in zip(v, d))] for d in directions}
            for v in vertices]


def square_at_zero(graph):
    a = 0
    for b, d in combinations(sorted(graph[a]), 2):
        if b in graph[d]:
            continue
        for c in sorted((graph[b] & graph[d]) - {a} - graph[a]):
            return (a, b, c, d)
    raise AssertionError("No induced square found")


def analyze_seed(graph, corners):
    tips = tuple(next(iter(graph[x] & graph[y]))
                 for x,y in zip(corners, corners[1:] + corners[:1]))
    assert len(set(corners + tips)) == 8
    k, n = len(graph[0]), len(graph)
    outside = set(range(n)) - set(corners + tips)
    h = sum(tips[i+2] in graph[tips[i]] for i in (0,1))
    c = {u: len(graph[u] & set(corners)) for u in outside}
    t = {u: len(graph[u] & set(tips)) for u in outside}
    assert max(c.values(),default=0) <= 1
    near = {u for u in outside if c[u]}
    far = outside - near
    dark = {u for u in far if t[u] == 0}
    assert len(near) == 4 * (k-4)
    assert sum(t[u] for u in near) == 8-4*h
    assert sum(t[u] for u in far) == 4*k-16+2*h
    assert sum(t[u]*(t[u]-1)//2 for u in outside) == 8-h
    assert len(dark) <= n-8*k+32-3*h
    return tips,h,near,far,dark


def decode(boundary, hidden, degree):
    """Read only supplied edges. All edges (and nonedges) inside hidden are unknown."""
    graph = [set(row) for row in boundary]
    remaining = set(hidden)
    assert all(not (graph[v] & remaining) for v in remaining)
    trace = []
    while remaining:
        size = len(remaining)
        outside = sorted(set(range(len(graph))) - remaining)
        v = min(remaining, key=lambda u: (degree-len(graph[u]),u))
        k = degree - len(graph[v])
        if k < 0 or k > min(4,size-1):
            raise ValueError("No valid low-degree step")
        demand = [2 - (u in graph[v]) - len(graph[v] & graph[u]) for u in outside]
        if any(t < 0 or t > k for t in demand):
            raise ValueError("Invalid outside row equation")
        # Encode a count vector as an integer in base eight; a sum of at
        # most four zero-one columns cannot carry into another position.
        target = sum(t << (3*i) for i,t in enumerate(demand))
        columns = {x: sum(1 << (3*i) for i,u in enumerate(outside) if u in graph[x])
                   for x in remaining - {v}}
        rows = [q for q in combinations(sorted(columns), k)
                if sum(columns[x] for x in q) == target]
        if len(rows) != 1:
            raise ValueError(f"Expected one row, found {len(rows)}")
        for w in rows[0]:
            graph[w].add(v)
            graph[v].add(w)
        remaining.remove(v)
        trace.append(k)
    check_srg(graph, degree)
    return graph, trace


def verify_degeneracy_bounds():
    # Integral finite arithmetic for every allowed size and edge count.
    counts = Counter()
    for s in range(1,20):
        for e in range(s*(s-1)//2+1):
            d = Fraction(2*e,s)
            if d < 5:
                continue
            if d > 3 + Fraction(s,9):
                counts["spectral mean"] += 1
                continue
            L = 21 + 2*s - 7*d
            lower = (d-3)**2 + s*(14-d)**2 / (91-s)
            assert L < lower, (s,e,d,L,lower)
            counts["eight outside zeros"] += 1
    return dict(counts)


def main():
    print("99-vertex exact scalar eliminations", verify_degeneracy_bounds())
    for k,graph in ((4,rook()), (22,ternary())):
        check_srg(graph,k)
        corners=square_at_zero(graph)
        tips,h,near,far,dark=analyze_seed(graph,corners)
        print("SRG",len(graph),k,"square",corners,"tips",tips,"h",h,
              "near",len(near),"far",len(far),"hidden",len(dark))
        if k==22:
            rng=random.Random(99)
            # Among small subsets of this larger analogue's hidden core, choose
            # the densest sampled 19-point set to exercise a nonempty decode.
            sets = [tuple(sorted(rng.sample(sorted(dark),19))) for _ in range(500)]
            R=set(max(sets,key=lambda q:sum(j in graph[i] for i,j in combinations(q,2))))
            hidden_edges=sum(i < j for i in R for j in graph[i] & R)
            boundary=[row-R if i in R else set(row) for i,row in enumerate(graph)]
            decoded,trace=decode(boundary,R,k)
            assert decoded==graph and sum(trace)==hidden_edges
            print("Recovered",hidden_edges,"hidden edges on",len(R),"vertices","degree sequence while peeling",trace)
            print("The other core vertices of the 243-point control were supplied in the boundary.")


if __name__ == "__main__":
    main()
