"""Exact controls for square-only.md. Run with Python 3.9+; no dependencies."""
from itertools import combinations
from math import gcd, lcm


def twice_chebyshev_laplacian(n, kind, steps):
    edges = [(j, j + 1) for j in range(n - 1)]
    if kind == "cycle":
        edges.append((0, n - 1))
    # C = 2I - L. R_k = 2 T_k(C/2), via an integer recurrence.
    c = [[2 * int(i == j) for j in range(n)] for i in range(n)]
    for i, j in edges:
        c[i][i] -= 1
        c[j][j] -= 1
        c[i][j] += 1
        c[j][i] += 1
    previous = [[2 * int(i == j) for j in range(n)] for i in range(n)]
    current = c
    for _ in range(1, steps):
        successor = [[sum(c[i][k] * current[k][j] for k in range(n)) - previous[i][j]
                      for j in range(n)] for i in range(n)]
        previous, current = current, successor
    return current


def component_check(components):
    steps = lcm(*(n if kind == "path" else n // gcd(n, 2) for kind, n in components))
    nonidentity = False
    for kind, n in components:
        if kind == "path" and (steps // n) % 2:
            permutation = list(range(n - 1, -1, -1))
        elif kind == "cycle" and steps % n:
            permutation = [(i + n // 2) % n for i in range(n)]
        else:
            permutation = list(range(n))
        expected = [[2 * int(j == permutation[i]) for j in range(n)] for i in range(n)]
        assert twice_chebyshev_laplacian(n, kind, steps) == expected
        nonidentity |= permutation != list(range(n))
    assert nonidentity


def vertex_count_check():
    admissible = []
    for maximum in range(3, 15):
        # Degree range <= 2. Let top,middle,bottom count these three levels.
        for top in range(max(1, 9 * (11 - maximum)), 100):
            for bottom in range(100 - top):
                if maximum == 3 and bottom > 2:
                    continue
                middle = 99 - top - bottom
                twice_edges = maximum * top + (maximum - 1) * middle + (maximum - 2) * bottom
                if twice_edges % 14 == 0:
                    admissible.append(twice_edges // 2)
    assert min(admissible) == 140
    assert 693 // min(admissible) == 4


if __name__ == "__main__":
    for n in range(2, 9):
        component_check([("path", n), ("path", 1)])
    for path, cycle in combinations(range(3, 9), 2):
        component_check([("path", path), ("cycle", cycle), ("path", 1)])
        component_check([("path", cycle), ("cycle", path), ("path", 1)])
    component_check([("path", 2), ("path", 3), ("cycle", 8), ("cycle", 5)])
    print("38 path/cycle controls: exact Chebyshev matrices are involutory permutations.")
    vertex_count_check()
    print("Integer degree profiles: minimum 140 edges, at most four disjoint classes.")
