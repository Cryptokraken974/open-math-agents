"""Exact controls for the spectral and obstruction checkers."""
from fractions import Fraction
from itertools import product
from check import in_band, psd
from local_obstruction import obstruction


def ternary_exterior():
    points = list(product(range(3), repeat=5))
    directions = set()
    v = (1, 0, 0, 0, 0)
    for _ in range(11):
        directions.update([v, tuple((-x) % 3 for x in v)])
        v = tuple(((v[i - 1] if i else 0) - v[-1] * (2,0,1,2,1)[i]) % 3
                  for i in range(5))
    outside = [x for x in points if x not in directions and any(x)]
    return [[int(tuple((a-b) % 3 for a,b in zip(x,y)) in directions)
             for y in outside] for x in outside]


assert psd([[2, 0, 1], [0, 0, 0], [1, 0, 1]])
assert not psd([[2, 0, 1], [0, 0, 1], [1, 1, 1]])
assert obstruction([[2,0,0,0],[0,2,2,0],[0,2,2,1],[0,0,1,2]]) == [1,2,3]
g = ternary_exterior()
assert len(g) == 220 and all(sum(row) == 20 for row in g)
assert in_band(g, 20, Fraction(9, 2))
assert not in_band(g, 20, Fraction(4))
print("Singular pivots and a three-coordinate negative minor passed.")
print("Known 243-point graph, 220-point exterior: rho <= 9/2 and rho > 4.")
