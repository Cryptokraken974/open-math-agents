"""Check either a 99-point packing or a labelled 84-point outer packing."""
import argparse
import collections
import itertools
import json
from pathlib import Path


def check(path, n):
    edges = json.loads(path.read_text())
    labels = [set(p) for p in itertools.combinations(range(14), 2) if p[0] // 2 != p[1] // 2]
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)
    def cap(i, j):
        return 2 - (j in adj[i]) - (len(labels[i] & labels[j]) if n == 84 else 0)
    eligible = 0
    for u, v in itertools.combinations(range(n), 2):
        c = len(adj[u] & adj[v])
        assert c <= cap(u, v)
        if v in adj[u] or c >= cap(u, v):
            continue
        if all(len(adj[v] & adj[w]) < cap(v, w) for w in adj[u]) and all(
            len(adj[u] & adj[w]) < cap(u, w) for w in adj[v]):
            eligible += 1
    print(f"{path.name}: {n} vertices, {len(edges)} edges, all {n*(n-1)//2} pairs passed; "
          f"{eligible} single edges can be added; degree counts {dict(sorted(collections.Counter(map(len, adj)).items()))}")
    if n == 84:
        violations = sum(sum(i in labels[y] for y in adj[x]) + (i in labels[x])
                         + ((i ^ 1) in labels[x]) > 2 for x in range(n) for i in range(14))
        print(f"{violations} mixed caps already fail in the canonical 99-vertex extension.")
    return eligible


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vertices", type=int, choices=(84, 99))
    parser.add_argument("path", type=Path)
    a = parser.parse_args()
    check(a.path, a.vertices)
