"""Certify a rational two-sided bound on the centered nonprincipal spectral radius.

Plain integer arithmetic, including singular endpoints. Python 3.8+.
Usage: python3 check.py EDGES LOWER UPPER [N] [DEGREE]
Each line has two zero-based vertex indices. LOWER and UPPER are fractions.
"""
from fractions import Fraction
from math import gcd
from pathlib import Path
import sys


def read_graph(path, n, degree):
    adjacency = [[0] * n for _ in range(n)]
    for line in Path(path).read_text().splitlines():
        i, j = map(int, line.split())
        if not (0 <= i < n and 0 <= j < n and i != j) or adjacency[i][j]:
            raise ValueError(f"invalid or repeated edge {i}, {j}")
        adjacency[i][j] = adjacency[j][i] = 1
    if any(sum(row) != degree for row in adjacency):
        raise ValueError("incorrect degree")
    return adjacency


def psd(matrix):
    """Apply exact Schur complements with Bareiss division; allow zero rows."""
    n = len(matrix)
    previous = 1
    for k in range(n):
        pivot = matrix[k][k]
        if pivot < 0:
            return False
        if pivot == 0:
            if any(matrix[k][k + 1:]):
                return False
            continue
        row = matrix[k]
        for i in range(k + 1, n):
            left = row[i]
            target = matrix[i]
            for j in range(i, n):
                numerator = pivot * target[j] - left * row[j]
                quotient, remainder = divmod(numerator, previous)
                if remainder:
                    raise ArithmeticError("inexact Bareiss division")
                target[j] = quotient
        previous = pivot
    return True


def in_band(adjacency, degree, threshold):
    n = len(adjacency)
    p, q = threshold.numerator, threshold.denominator
    for sign in (1, -1):
        scalar = 2 * n * p
        entry = sign * q * 2 * n
        diagonal = sign * q * n + scalar
        ones = -sign * q * (2 * degree + 1)
        divisor = gcd(gcd(diagonal, entry), ones)
        matrix = [[(entry * adjacency[i][j] + diagonal * (i == j) + ones) // divisor
                   for j in range(n)] for i in range(n)]
        if not psd(matrix):
            return False
    return True


if __name__ == "__main__":
    file, low, high, *options = sys.argv[1:]
    n, degree = map(int, options or [84, 12])
    adjacency = read_graph(file, n, degree)
    lo, hi = Fraction(low), Fraction(high)
    assert 0 <= lo < hi
    assert not in_band(adjacency, degree, lo), "candidate is already inside lower bound"
    assert in_band(adjacency, degree, hi), "candidate exceeds upper bound"
    print(f"{n} vertices, degree {degree}, {n * degree // 2} edges. Exact: {lo} < rho <= {hi}.")
