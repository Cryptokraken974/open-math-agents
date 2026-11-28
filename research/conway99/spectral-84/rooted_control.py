"""Exact, standard-library controls for the 84-label packing reduction."""
from itertools import combinations, product


def mask(indices):
    return sum(1 << i for i in indices)


def indices(bits):
    while bits:
        bit = bits & -bits
        yield bit.bit_length() - 1
        bits -= bit


def rook():
    return [mask(j for j in range(9) if i != j and
                 (i // 3 == j // 3 or i % 3 == j % 3)) for i in range(9)]


def ternary_graph():
    # Cayley graph on (Z/3)^5 from a known pentad and its eleven directions.
    pts = list(product(range(3), repeat=5))
    lookup = {p: i for i, p in enumerate(pts)}
    directions = []
    v = (1, 0, 0, 0, 0)
    polynomial = (2, 0, 1, 2, 1)
    for _ in range(11):
        directions.extend([v, tuple((-a) % 3 for a in v)])
        v = tuple(((v[i - 1] if i else 0) - v[-1] * polynomial[i]) % 3
                  for i in range(5))
    assert len(set(directions)) == 22
    return [mask(lookup[tuple((a + b) % 3 for a, b in zip(p, v))]
                 for v in directions) for p in pts]


def verify_rooted(graph):
    v = len(graph)
    k = graph[0].bit_count()
    assert all(row.bit_count() == k for row in graph)
    assert all((graph[i] & graph[j]).bit_count() == 2 - ((graph[i] >> j) & 1)
               for i, j in combinations(range(v), 2))
    checks = 0
    for root, near in enumerate(graph):
        outer = ((1 << v) - 1) ^ near ^ (1 << root)
        exterior = list(indices(outer))
        endpoints = {x: graph[x] & near for x in exterior}
        mates = {i: graph[i] & near for i in indices(near)}
        assert all(pair.bit_count() == 2 for pair in endpoints.values())
        assert len(set(endpoints.values())) == k * (k - 2) // 2
        assert all(mate.bit_count() == 1 for mate in mates.values())
        assert all(pair != (1 << i) + mates[i]
                   for pair in endpoints.values() for i in indices(pair))
        exterior_adj = {x: graph[x] & outer for x in exterior}
        assert all(row.bit_count() == k - 2 for row in exterior_adj.values())
        for x, y in combinations(exterior, 2):
            assert ((exterior_adj[x] & exterior_adj[y]).bit_count()
                    + ((graph[x] >> y) & 1)
                    + (endpoints[x] & endpoints[y]).bit_count() == 2)
            checks += 1
        for x in exterior:
            for i in mates:
                incidence = int(bool(endpoints[x] & (1 << i)))
                mate_incidence = int(bool(endpoints[x] & mates[i]))
                assert ((exterior_adj[x] & graph[i]).bit_count()
                        == 2 - incidence - mate_incidence)
    print(f"{v}-vertex positive control: all {v} roots, {checks} outer pairs, mixed block recovered")


def nine_placement_count():
    labels = list(product(range(2), range(2, 4)))
    pairs = list(combinations(range(4), 2))
    found = 0
    for four in combinations(pairs, 4):
        adj = [0] * 4
        for i, j in four:
            adj[i] |= 1 << j
            adj[j] |= 1 << i
        if all((adj[i] & adj[j]).bit_count() + int((i, j) in four)
               + len(set(labels[i]) & set(labels[j])) <= 2 for i, j in pairs):
            found += 1
            assert set(four) == {(i, j) for i, j in pairs
                                 if set(labels[i]) & set(labels[j])}
    assert found == 1
    print("4-label low-rank control: exactly one of 15 four-edge exterior graphs survives")


def local_integral_rigidity():
    # Independently enumerate each possible row. The projection diagonal-square
    # identities imply |offdiagonal E| <= 1 and offdiagonal T = 0.
    assert [(d, -d - d*d) for d in range(-4, 5) if -d - d*d >= 0] == [(-1, 0), (0, 0)]
    possible = set()
    for fractional_part_doubled, e, t in product(range(2), range(4), (-1, 0)):
        for offdiag in product(range(-1, 2), repeat=6):
            if sum(x*x for x in offdiag) != 3*e - e*e:
                continue
            if e + sum(offdiag) != 0:
                continue
            if (e-t) % 2 != fractional_part_doubled:
                continue
            if all(x % 2 == fractional_part_doubled for x in offdiag):
                possible.add((fractional_part_doubled, e, t, offdiag))
    assert possible == {(0, 0, 0, (0,)*6)}
    assert 2 * (84*83//2) - 14*(12*11//2) - 504 == 84 * (12*11//2)
    print("7-coordinate integral projection: zero is the unique possible common-parity row")


if __name__ == "__main__":
    local_integral_rigidity()
    nine_placement_count()
    verify_rooted(rook())
    verify_rooted(ternary_graph())
