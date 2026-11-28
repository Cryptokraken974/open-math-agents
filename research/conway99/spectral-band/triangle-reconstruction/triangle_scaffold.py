"""Exact reconstruction and parity rank for the rooted Conway triangle model.

An optional JSON candidate is a list of triples. Each member of a triple is
a pair of integer labels 0..13; mates have labels 2i,2i+1.
"""
import argparse
import json
from itertools import combinations, product


def assign_mates(k):
    return [i ^ 1 for i in range(k)]


def reconstruct(mate, triples):
    """Return adjacency indexed by sorted allowed pairs; raise on invalid input."""
    k = len(mate)
    pairs = [x for x in combinations(range(k), 2) if x[1] != mate[x[0]]]
    vertices = set(pairs)
    b = {x: set() for x in pairs}
    times = {x: 0 for x in pairs}
    for triple in triples:
        edges = [tuple(sorted(z)) for z in triple]
        if len(edges) != 3 or len(set().union(*map(set, edges))) != 6 or not set(edges) <= vertices:
            raise ValueError('each triangle must consist of three disjoint allowed pairs')
        for x, y in combinations(edges, 2):
            if y in b[x]:
                raise ValueError('a triangle edge is repeated')
            b[x].add(y)
            b[y].add(x)
        for x in edges:
            times[x] += 1
    if set(times.values()) != {(k-4)//2}:
        raise ValueError('incorrect number of triangles on an exterior vertex')
    h = {x: set(b[x]) for x in pairs}
    for labels in combinations(range(k), 3):
        xy = list(combinations(labels, 2))
        degrees = []
        for x in xy:
            z, = set(labels) - set(x)
            if x not in vertices:
                degrees.append(0)
                continue
            count = sum(z in y for y in b[x])
            degrees.append(2 - int(mate[z] in x) - count)
        for i, j in combinations(range(3), 2):
            value = degrees[i] + degrees[j] - degrees[3-i-j]
            if value not in (0, 2):
                raise ValueError(f'nonbinary or half-integral transition on {labels}')
            if value:
                x, y = xy[i], xy[j]
                if x not in vertices or y not in vertices:
                    raise ValueError('transition through missing exterior vertex')
                h[x].add(y)
                h[y].add(x)
    if any(len(n) != k - 2 for n in h.values()):
        raise ValueError('wrong exterior degree')
    if any(sum(i in y for y in h[x]) != 2 - int(i in x) - int(mate[i] in x)
           for x in pairs for i in range(k)):
        raise ValueError('missing mixed equation')
    if any(len(h[x] & h[y]) + (y in h[x]) + len(set(x) & set(y)) != 2
           for x, y in combinations(pairs, 2)):
        raise ValueError('outer common-neighbor equation')
    return h


def restore_up_to_three(mate, known):
    """Enumerate exact completions from zero to three erased exterior triangles."""
    k = len(mate)
    points = [e for e in combinations(range(k), 2) if e[1] != mate[e[0]]]
    counts = {e:(k-4)//2 for e in points}
    for t in known:
        for e in t:
            x = tuple(sorted(e))
            if x not in counts:
                raise ValueError('invalid point')
            counts[x] -= 1
    if any(c < 0 for c in counts.values()):
        raise ValueError('too many triangles at a point')
    missing = [e for e in points for _ in range(counts[e])]
    if len(missing) not in (0, 3, 6, 9):
        raise ValueError('expected zero to three missing triangles')
    def partitions(xs):
        if not xs:
            yield ()
            return
        for i,j in combinations(range(1,len(xs)),2):
            t = tuple(sorted((xs[0],xs[i],xs[j])))
            if len(set().union(*map(set,t))) != 6:
                continue
            rest = [v for h,v in enumerate(xs) if h not in (0,i,j)]
            for more in partitions(rest):
                yield tuple(sorted((t,)+more))
    valid = []
    for extra in sorted(set(partitions(missing))):
        try:
            h = reconstruct(mate, list(known)+list(extra))
        except ValueError:
            continue
        valid.append((extra,h))
    return valid


def finite_controls():
    poly = (2, 0, 1, 2, 1)
    points = list(product(range(3), repeat=5))
    lookup = {p: i for i, p in enumerate(points)}
    directions = []
    v = (1, 0, 0, 0, 0)
    for _ in range(11):
        directions.extend([v, tuple(-z % 3 for z in v)])
        v = tuple(((v[i-1] if i else 0)-v[-1]*poly[i]) % 3 for i in range(5))
    graphs = [[sum(1 << j for j in range(9)
                   if i != j and (i//3 == j//3 or i%3 == j%3)) for i in range(9)],
              [sum(1 << lookup[tuple((x+y) % 3 for x,y in zip(p,t))] for t in directions)
               for p in points]]
    for rows in graphs:
        n = len(rows)
        adj = [{j for j in range(n) if row & (1<<j)} for row in rows]
        assert all(len(adj[x] & adj[y]) == 2-int(y in adj[x]) for x,y in combinations(range(n),2))
        roots = range(n) if n == 9 else (0,1,34,197)
        for root in roots:
            near = sorted(adj[root])
            idx = {v:i for i,v in enumerate(near)}
            mate = [idx[next(iter(adj[v]&adj[root]))] for v in near]
            outer = set(range(n)) - set(near) - {root}
            label = {x:tuple(sorted(idx[v] for v in adj[x]&adj[root])) for x in outer}
            triples = [(label[x],label[y],label[z]) for x in outer for y in adj[x]&outer
                       if y>x for z in adj[x]&adj[y]&outer if z>y]
            h = reconstruct(mate, triples)
            assert all(h[label[x]] == {label[y] for y in adj[x]&outer} for x in outer)
            if triples:
                short = triples[3:]
                restores = restore_up_to_three(mate,short)
                assert len(restores)==1 and restores[0][1]==h
        print(f'{n} points: restored the entire exterior from {len(triples)} triangles, {len(roots)} rootings.')


def parity_ranks():
    point = list(range(14))
    edges = [e for e in combinations(point,2) if e[0]//2 != e[1]//2]
    trit = {t:i for i,t in enumerate(combinations(point,3))}
    ranks = [{}, {}, {}]
    def add_basis(basis, v):
        while v:
            i = v.bit_length()-1
            if i not in basis:
                basis[i] = v
                return
            v ^= basis[i]
    count = 0
    for ijk in combinations(range(84),3):
        es = [edges[i] for i in ijk]
        if len(set().union(*map(set,es))) < 6:
            continue
        count += 1
        d = sum(1<<i for i in ijk)
        z = 0
        for x, y in combinations(es,2):
            for t in combinations(sorted(x+y),3):
                z ^= 1 << trit[t]
        for basis, v in zip(ranks, (d,z,(z<<84)|d)):
            add_basis(basis,v)
    assert (count,*map(len,ranks)) == (35560,84,273,357)
    print(f'{count} candidate triples; GF(2) ranks for degrees, parities, stacked: 84, 273, 357.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('candidate',nargs='?')
    args=parser.parse_args()
    if args.candidate:
        with open(args.candidate) as f:
            restores = restore_up_to_three(assign_mates(14),json.load(f))
        if not restores:
            raise SystemExit('No exact completion.')
        assert len(restores)==1
        missing, result = restores[0]
        print(f'Exact rooted Conway construction on {1+14+len(result)} vertices verified.')
        print('Restored exterior triangles:', json.dumps(missing))
    else:
        finite_controls()
        parity_ranks()
