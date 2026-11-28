"""Recognize the three forbidden induced patterns on the auxiliary graph."""
from itertools import combinations
from check import read_graph
import sys


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def edge_in(rows, mask):
    for i in indices(mask):
        common = mask & rows[i]
        if common:
            return i, (common & -common).bit_length() - 1
    return None


def pattern(rows):
    n = len(rows)
    full = (1 << n) - 1
    for center, neighbors in enumerate(rows):
        for i in indices(neighbors):
            rest = neighbors & ~rows[i] & ~(1 << i)
            for j in indices(rest):
                possible = rest & ~rows[j] & ~(1 << j)
                if possible:
                    return "claw", (center, i, j, next(indices(possible)))
    for i, j in combinations(range(n), 2):
        if rows[i] >> j & 1:
            continue
        common = rows[i] & rows[j]
        for k in indices(common):
            pair = edge_in(rows, common & rows[k])
            if pair:
                return "K5 minus one edge", (i, j, k, *pair)
    for t, neighbors in enumerate(rows):
        for leaf in indices(neighbors):
            allowed = full & ~rows[leaf] & ~(1 << leaf) & ~(1 << t)
            adjacent = allowed & neighbors
            for i in indices(adjacent):
                for j in indices(adjacent & rows[i]):
                    pair = edge_in(rows, allowed & ~neighbors & rows[i] & rows[j])
                    if pair:
                        return "G3", (leaf, t, i, j, *pair)
    return None


def check_counts(adjacency):
    n = len(adjacency)
    rows = [sum(a << j for j, a in enumerate(row)) for row in adjacency]
    derived = [0] * n
    for i, j in combinations(range(n), 2):
        score = adjacency[i][j] + (rows[i] & rows[j]).bit_count()
        if score not in (1, 2):
            return f"Pair {i},{j} has adjacency plus common-neighbor count {score}"
        if score == 1:
            derived[i] |= 1 << j
            derived[j] |= 1 << i
    return pattern(derived)


def bits(n, edges):
    rows = [0]*n
    for u,v in edges:
        rows[u] |= 1 << v
        rows[v] |= 1 << u
    return rows


def controls():
    assert pattern(bits(4, [(0,1),(0,2),(0,3)]))[0] == "claw"
    assert pattern(bits(5, set(combinations(range(5),2)) - {(0,1)}))[0] == "K5 minus one edge"
    g3 = [(0,1),(1,2),(1,3), *combinations([2,3,4,5],2)]
    assert pattern(bits(6, g3))[0] == "G3"
    outer = [set((i,j)) for i,j in combinations(range(14),2) if j != i^1]
    rows = bits(84, [(i,j) for i,j in combinations(range(84),2) if outer[i]&outer[j]])
    assert all(r.bit_count()==22 for r in rows) and pattern(rows) is None
    print("All three positive pattern controls and the 84-vertex cocktail-party line graph passed.")


if __name__ == "__main__":
    controls()
    if sys.argv[1:]:
        print(check_counts(read_graph(sys.argv[1],84,12)) or "Conway completion certified.")
