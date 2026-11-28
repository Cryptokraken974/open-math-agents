"""Exact inverse spectral test for the Conway exterior, with a ternary control."""
import argparse
import json
import random
from itertools import combinations
from rooted_control import indices, mask, ternary_graph

CONWAY = {12: 1, 3: 40, 0: 7, -2: 6, -4: 30}
TERNARY = {20: 1, 4: 110, 0: 11, -2: 10, -5: 88}


def check_spectrum(adj, spectrum):
    n = len(adj)
    if n != sum(spectrum.values()):
        raise ValueError("wrong vertex count")
    neighbors = [list(indices(row)) for row in adj]
    roots = list(spectrum)
    # Polynomial annihilation gives only these five eigenvalues. Traces of
    # monic polynomial products of degrees 0..4 uniquely fix multiplicities.
    for vertex in range(n):
        column = [int(i == vertex) for i in range(n)]
        if vertex == 0:
            traces = [0] * len(roots)
        for j, root in enumerate(roots):
            traces[j] += column[vertex]
            column = [sum(column[k] for k in ns) - root * column[i]
                      for i, ns in enumerate(neighbors)]
        if any(column):
            raise ValueError("characteristic roots failed the annihilating polynomial")
    expected = dict(spectrum)
    for j, root in enumerate(roots):
        if traces[j] != sum(expected.values()):
            raise ValueError("incorrect spectral multiplicities")
        expected = {r: v * (r - root) for r, v in expected.items()}


def reconstruct(adj, degree, spectrum):
    n = len(adj)
    check_spectrum(adj, spectrum)
    line = [0] * n
    for x, y in combinations(range(n), 2):
        entry = 2 - ((adj[x] >> y) & 1) - (adj[x] & adj[y]).bit_count()
        assert entry in (0, 1)
        if entry:
            line[x] |= 1 << y
            line[y] |= 1 << x
    stars = set()
    for x, row in enumerate(line):
        for y in indices(row):
            if x >= y:
                continue
            common = row & line[y]
            # Edges of F at the same endpoint form a clique. The only
            # possible extra common neighbor is the opposite triangle edge,
            # which is isolated inside this common-neighbor subgraph.
            star = mask(z for z in indices(common) if line[z] & common)
            stars.add(star | (1 << x) | (1 << y))
    stars = sorted(stars)
    assert len(stars) == degree and all(s.bit_count() == degree - 2 for s in stars)
    full = list(adj) + [0] * (degree + 1)
    root = n + degree
    def connect(x, y):
        full[x] |= 1 << y
        full[y] |= 1 << x
    for i, star in enumerate(stars):
        connect(n + i, root)
        for v in indices(star):
            connect(n + i, v)
        for j, other in enumerate(stars[:i]):
            if not star & other:
                connect(n + i, n + j)
    assert all(row.bit_count() == degree for row in full)
    for x, y in combinations(range(len(full)), 2):
        assert (full[x] & full[y]).bit_count() == 2 - ((full[x] >> y) & 1)
    return full, stars


def control():
    graph = ternary_graph()
    for root in (0, 79, 201):
        outer = [i for i in range(len(graph)) if i != root and not graph[i] & (1 << root)]
        random.Random(812 + root).shuffle(outer)
        def restrict(row):
            return mask(i for i, x in enumerate(outer) if row & (1 << x))
        adj = [restrict(graph[x]) for x in outer]
        _, stars = reconstruct(adj, 22, TERNARY)
        assert set(stars) == {restrict(graph[y]) for y in indices(graph[root])}
        print(f"Recovered all 23 deleted vertices at root {root}; checked all 29,403 pairs.")
    adj[0] ^= 1 << 1
    adj[1] ^= 1
    try:
        check_spectrum(adj, TERNARY)
    except ValueError:
        print("A one-edge perturbation was rejected.")
    else:
        raise AssertionError("Negative control unexpectedly passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", nargs="?", help="JSON array of distinct 0-based edges on 84 vertices")
    parser.add_argument("--output", help="save reconstructed 99-vertex edge list")
    args = parser.parse_args()
    if args.candidate:
        rows = [0] * 84
        with open(args.candidate) as f:
            edges = json.load(f)
        for x, y in edges:
            if not (0 <= x < 84 and 0 <= y < 84 and x != y) or rows[x] & (1 << y):
                raise ValueError("bad or duplicated edge")
            rows[x] |= 1 << y
            rows[y] |= 1 << x
        result, _ = reconstruct(rows, 14, CONWAY)
        print("Spectrum verified. Reconstructed and checked all 4,851 pairs of the 99-vertex graph.")
        if args.output:
            with open(args.output, "w") as f:
                json.dump([[i, j] for i, j in combinations(range(99), 2) if result[i] & (1 << j)], f)
    else:
        control()
