from itertools import combinations, product

def ternary_graph():
    reduction = (2, 0, 1, 2, 1)
    pts = list(product(range(3),repeat=5))
    lookup = {p:i for i,p in enumerate(pts)}
    v = (1,0,0,0,0)
    steps = []
    for _ in range(11):
        steps.extend([v,tuple(-x % 3 for x in v)])
        v = tuple(((v[j-1] if j else 0)-v[-1]*reduction[j])%3 for j in range(5))
    return [sum(1 << lookup[tuple((x+y)%3 for x,y in zip(p,s))] for s in steps) for p in pts]

