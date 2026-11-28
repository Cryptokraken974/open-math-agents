"""Independent exact reconstruction of the two incidence arrays from a labeled far graph.

Run without arguments for the ternary control; no code from the primary decoder is used.
"""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def balanced_column_signs(rows):
    """The kernel must be one-dimensional with a vector of signs."""
    width = len(rows[0])
    pivots = {}
    for row in rows:
        r = list(map(Fraction, row))
        for p in sorted(pivots):
            if r[p]:
                coeff = r[p]
                r = [v - coeff * a for v, a in zip(r, pivots[p])]
        if not any(r):
            continue
        p = next(i for i, v in enumerate(r) if v)
        pivots[p] = [v / r[p] for v in r]
    free = sorted(set(range(width)) - set(pivots))
    require(len(free) == 1, 'column-sign kernel does not have dimension one')
    signs = [Fraction(0)] * width
    signs[free[0]] = Fraction(1)
    for p in sorted(pivots, reverse=True):
        signs[p] = -sum(v * a for v, a in zip(pivots[p], signs))
    require(all(abs(s) == 1 for s in signs), 'column-sign kernel does not give signs')
    return [int(s) for s in signs]


class SignedUnion:
    def __init__(self, points):
        self.parent = {x: x for x in points}
        self.phase = {x: 1 for x in points}

    def root(self, x):
        y = self.parent[x]
        if y != x:
            r, t = self.root(y)
            self.parent[x] = r
            self.phase[x] *= t
        return self.parent[x], self.phase[x]

    def impose(self, x, y, sign):
        p, a = self.root(x)
        q, b = self.root(y)
        if p == q:
            require(a * b == sign, 'inconsistent saturated sign cycle')
        else:
            self.parent[p] = q
            self.phase[p] = sign * a * b


def decode(far_graph, valency):
    d = valency - 2
    labels = [frozenset((a,b)) for a,b in combinations(range(d),2) if (a ^ 1) != b]
    n = len(labels)
    require(len(far_graph) == n, 'wrong number of far labels')
    require(all(len(ns) == valency - 6 and i not in ns and
                all(0 <= j < n and i in far_graph[j] for j in ns)
                for i, ns in enumerate(far_graph)), 'invalid far graph')
    combined = []
    for i, x in enumerate(labels):
        residual = [2 - int(any(p//2 == q//2 for q in x)) for p in range(d)]
        for j in far_graph[i]:
            for label in labels[j]:
                residual[label] -= 1
        require(set(residual) <= {0,1,2} and sum(residual) == 4, 'invalid incidence residual')
        combined.append(residual)
    supports = [{p for p, c in enumerate(crow) if c == 1} for crow in combined]
    columns = [{i for i, s in enumerate(supports) if p in s} for p in range(d)]
    for col in columns:
        require(len(col) in (2*(valency-4), 2*(valency-4)-2), 'wrong signed support size')
    unions = [SignedUnion(col) for col in columns]
    degree = [{i:0 for i in col} for col in columns]
    gram = {}
    for i,j in combinations(range(n), 2):
        common = len(far_graph[i] & far_graph[j])
        raw = 2 - common - int(j in far_graph[i]) - len(labels[i] & labels[j])
        g = 2*raw - sum(a*b for a,b in zip(combined[i],combined[j]))
        gram[i,j] = g
        overlap = supports[i] & supports[j]
        require(abs(g) <= len(overlap) and (g-len(overlap)) % 2 == 0,
                'signed Gram incompatible with overlap size')
        if overlap and abs(g) == len(overlap):
            for p in overlap:
                degree[p][i] += 1
                degree[p][j] += 1
                unions[p].impose(i,j,1 if g > 0 else -1)
    Z = [[0]*d for _ in range(n)]
    for p, col in enumerate(columns):
        relations = {i:unions[p].root(i) for i in col}
        require(len({r for r, t in relations.values()}) == 1, 'saturated graph disconnected')
        for i, (_, sign) in relations.items():
            require(len(col) - 1 - degree[p][i] <= (8 if len(supports[i]) == 4 else 2),
                    'too many unsaturated overlaps')
            Z[i][p] = sign
    signs = balanced_column_signs(Z)
    W = [[a*b for a,b in zip(row, signs)] for row in Z]
    require(all(sum(row) == 0 for row in W), 'unbalanced recovered signs')
    require(all(sum(a*b for a,b in zip(W[i],W[j])) == g for (i,j),g in gram.items()),
            'signed Gram check failed')
    plus = [{p for p in range(d) if combined[i][p] + W[i][p] == 2} for i in range(n)]
    minus = [{p for p in range(d) if combined[i][p] - W[i][p] == 2} for i in range(n)]
    require(all(len(t)==2 for t in plus+minus), 'wrong number of near incidences')
    min_degree = min(min(scores.values()) for scores in degree)
    max_missing = max(len(col)-1-scores[i] for col,scores in zip(columns,degree) for i in col)
    return plus,minus,min_degree,max_missing

def integer_completion(far_graph, valency, plus, minus):
    """Build and independently check the entire graph using only shared-far counts."""
    d = valency - 2
    pairs = [frozenset((a,b)) for a,b in combinations(range(d),2) if (a ^ 1) != b]
    fibers = [pairs,plus,minus]
    by_label = [[{x for x, pair in enumerate(points) if p in pair} for p in range(d)]
                for points in fibers]
    n = 3 + 3*d + len(far_graph)
    graph = [set() for _ in range(n)]
    def join(i,j):
        require(i != j, 'loop in completed graph')
        graph[i].add(j)
        graph[j].add(i)
    def near(f,p):
        return 3 + f*d + p
    for f,g in combinations(range(3),2):
        join(f,g)
    mates = []
    for f,points in enumerate(fibers):
        matching = {}
        for p in range(d):
            join(f,near(f,p))
        for p,q in combinations(range(d),2):
            a = 1-len(by_label[f][p] & by_label[f][q])
            require(a in (0,1), 'overfull same-color pair')
            if a:
                require(p not in matching and q not in matching, 'same-color matching fails')
                matching[p]=q
                matching[q]=p
                join(near(f,p),near(f,q))
        require(len(matching)==d,'incomplete same-color matching')
        mates.append(matching)
        for x,row in enumerate(points):
            for p in row:
                join(near(f,p),3+3*d+x)
    for p in range(d):
        join(near(0,p),near(1,p))
        join(near(0,p),near(2,p))
    cross = {}
    for p in range(d):
        for q in range(d):
            a = 2-int(p==q)-int(mates[0][p]==q)-int(mates[1][q]==p)
            a -= len(by_label[0][p] & by_label[1][q])
            require(a in (0,1), 'invalid crossing-matching value')
            if a:
                require(q not in cross, 'crossing repeats a source')
                cross[q] = p
                join(near(1,q),near(2,p))
    require(len(cross)==d and len(set(cross.values()))==d,'crossing fails to be a permutation')
    for p in range(d):
        for q in range(d):
            edge_count = sum(len(far_graph[x] & by_label[0][q]) for x in by_label[0][p])
            aggregate = edge_count + (valency-8)*int(q in (p,mates[0][p])) - (2*valency-14)
            factors = int(mates[1][p]==q)+int(mates[2][p]==q)+int(cross[q]==p)+int(cross[p]==q)
            require(aggregate == factors, 'aggregate 4-regular factor identity failed')
    for i, adjacent in enumerate(far_graph):
        for j in adjacent:
            if i<j:
                join(3+3*d+i,3+3*d+j)
    require(all(len(adj)==valency for adj in graph), 'completed degree mismatch')
    for i,j in combinations(range(n),2):
        require(len(graph[i]&graph[j])==2-int(j in graph[i]), 'completed common-neighbor mismatch')
    return graph

def control():
    sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
    from controls import ternary,verify_graph
    graph = ternary()
    k = verify_graph(graph)
    origin = 0
    central = []
    for v in sorted(graph[origin]):
        if v not in central:
            mate, = graph[v] & graph[origin]
            central.extend([v,mate])
    outer = {}
    for x in set(range(len(graph))) - {origin} - graph[origin]:
        key = tuple(i for i,p in enumerate(central) if p in graph[x])
        require(len(key)==2 and key not in outer, 'control exterior')
        outer[key] = x
    far = [v for key,v in sorted(outer.items()) if key[0]>=2]
    nb = [{j for j,u in enumerate(far) if u in graph[v]} for v in far]
    expected = [[{p-2 for p in range(2,k) if outer[c,p] in graph[x]} for x in far] for c in [0,1]]
    plus,minus,min_degree,max_missing = decode(nb,k)
    require([plus,minus] == expected or [minus,plus] == expected, 'wrong recovered incidences')
    print(f'Independent saturated-overlap decoder: k={k}, {len(far)} labeled far points, '
          f'{k-2} saturated graphs, minimum degree {min_degree}, maximum missing degree {max_missing}.')
    print(f'Restored both original 180-by-20 incidence arrays up to one global interchange.')
    full = integer_completion(nb,k,plus,minus)
    c,d = (0,1) if [plus,minus] == expected else (1,0)
    original_order = [origin,central[c],central[d]] + central[2:]
    original_order += [outer[c,p] for p in range(2,k)] + [outer[d,p] for p in range(2,k)] + far
    require(all({original_order[j] for j in adj}==graph[original_order[i]]
                for i,adj in enumerate(full)), 'wrong labeled graph')
    print('Elementary integer near completion restored every edge and verified all 29,403 pairs.')
    print('The ordered label-star edge counts satisfy the 4-regular matching and crossing identity.')
    changed = [x.copy() for x in nb]
    switched = False
    for i,j in combinations(range(len(changed)),2):
        if j not in changed[i]:
            continue
        for a,b in combinations(range(len(changed)),2):
            if b not in changed[a] or len({i,j,a,b})!=4 or a in changed[i] or b in changed[j]:
                continue
            for u,v in [(i,j),(a,b)]:
                changed[u].remove(v)
                changed[v].remove(u)
            for u,v in [(i,a),(j,b)]:
                changed[u].add(v)
                changed[v].add(u)
            switched = True
            break
        if switched:
            break
    try:
        decode(changed,k)
    except ValueError as e:
        print(f'The independent decoder rejects the degree-preserving two-edge switch ({e}).')
    else:
        raise AssertionError('negative control unexpectedly passed')

if __name__ == '__main__':
    control()
