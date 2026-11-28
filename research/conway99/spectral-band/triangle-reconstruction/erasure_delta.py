"""Exact differences for the two surviving three-triangle parity trades."""
from collections import Counter
from itertools import combinations

examples = [
    (((1,23,45),(1,24,36),(1,35,46)), ((1,23,46),(1,36,45),(1,24,35))),
    (((1,23,45),(2,14,35),(5,13,24)), ((1,24,35),(5,14,23),(2,13,45)))
]


def disjoint_edges(system):
    return {tuple(sorted((divmod(x,10),divmod(y,10)))) for triangle in system for x,y in combinations(triangle,2)}


def verify(old,new):
    old_edges, new_edges = map(disjoint_edges, (old,new))
    db = {p:int(p in new_edges)-int(p in old_edges) for p in old_edges | new_edges}
    def dr(x,k):
        return -sum(v for p,v in db.items() if x in p and k in p[1 if p[0]==x else 0])
    delta = {p:v for p,v in db.items() if v}
    for labels in combinations(range(7),3):
        points = list(combinations(labels,2))
        r = [dr(x,next(k for k in labels if k not in x)) for x in points]
        for i,j in combinations(range(3),2):
            doubled = r[i]+r[j]-r[3-i-j]
            assert doubled in (-2,0,2)
            if doubled:
                delta[points[i],points[j]] = doubled//2
    support = set().union(*(set(p) for p in delta))
    assert len(support)==9 and Counter(delta.values())=={-1:9,1:9}
    assert all(Counter(v for p,v in delta.items() if x in p)=={-1:2,1:2} for x in support)
    print('Nine points support the forced change; every changed row has two gains and two losses.')


for p,q in examples:
    verify(p,q)
