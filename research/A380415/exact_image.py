"""Exhaustive image certificate for the finite A380415 hypothesis H2."""
from array import array
from math import isqrt

BOUND = 2_000_000
DEPTH = 400
# Each step increases a seed by at most its addend. Sum of all addends is DEPTH².
limit = BOUND + DEPTH**2
spf = array("I", range(limit + 1))
for p in range(2, isqrt(limit) + 1):
    if spf[p] == p:
        for k in range(p*p, limit+1, p):
            if spf[k] == k:
                spf[k] = p

def phi(n):
    result = n
    while n > 1:
        p = spf[n]
        result -= result // p
        while n % p == 0:
            n //= p
    return result

states = range(BOUND + 1)
for i in range(DEPTH, 0, -1):
    states = {phi(x + 2*i - 1) for x in states}
    if i in [400,399,395,390,375,350,300,250,200,150,100,50,1] or len(states)==1:
        print(i-1, len(states), min(states), max(states))
assert states == {20}
