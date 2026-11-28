"""Exact independent enumeration for the square-opposition bound. Python 3."""
from itertools import combinations_with_replacement
from math import comb
from collections import Counter

profiles = []
for degrees in combinations_with_replacement(range(2, 15, 2), 17):
    if sum(k*(k-3) for k in degrees) != 76:
        continue
    edges = sum(degrees)//2
    if edges > 41 or (edges+4) % 3:
        continue
    profiles.append(degrees)
    triangles = (edges-17)//3
    incidence = [(k-2)//2 for k in degrees]
    assert sum(incidence) == 3*triangles
    assert sum(comb(a,2) for a in incidence) > comb(triangles,2)
assert len(profiles) == 2
for profile in profiles:
    print('Low degrees', sorted(Counter(profile).items()), 'cannot be triangular incidences.')
sizes = []
for m in range(4,15):
    for top in range(max(1, 9*(11-m)),100):
        for bottom in range(100-top):
            if m==4 and bottom>3: continue
            red_ends=99*(m-1)+top-bottom
            if red_ends % 14 == 0: sizes.append(red_ends//2)
assert min(sizes)==182
print('Minimum marking size',min(sizes),'maximum number of disjoint square classes',693//min(sizes))
from fractions import Fraction
for m in (6,7,8):
    t=9*(m-5)
    assert Fraction(98*t,6+t)>9*m
print('Two-level theorem: all width-two cases m=4,..,8 and complementary cases excluded.')
