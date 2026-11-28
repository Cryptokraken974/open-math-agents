"""Extract an inclusion-minimal non-PSD principal submatrix of the defect Gram matrix."""
import sys
from pathlib import Path
from check import psd, read_graph


def defect(adjacency):
    rows = [sum(value << j for j, value in enumerate(row)) for row in adjacency]
    return [[12 * (i == j) + 2 - (rows[i] & rows[j]).bit_count() - adjacency[i][j]
             for j in range(84)] for i in range(84)]


def principal(matrix, vertices):
    return [[matrix[i][j] for j in vertices] for i in vertices]


def determinant(matrix):
    # Laplace expansion with memoization on at most ten columns.
    from functools import lru_cache
    @lru_cache(None)
    def recurse(columns):
        if not columns:
            return 1
        row = len(matrix) - len(columns)
        return sum((-1)**position * matrix[row][j] *
                   recurse(columns[:position] + columns[position + 1:])
                   for position, j in enumerate(columns))
    return recurse(tuple(range(len(matrix))))


def obstruction(matrix):
    vertices = list(range(len(matrix)))
    if psd(principal(matrix, vertices)):
        return []
    for i in tuple(vertices):
        trial = [j for j in vertices if j != i]
        if not psd(principal(matrix, trial)):
            vertices = trial
    submatrix = principal(matrix, vertices)
    assert len(vertices) <= 10 and determinant(submatrix) < 0
    assert all(psd(principal(matrix, [j for j in vertices if j != i])) for i in vertices)
    return vertices


if __name__ == "__main__":
    graph = read_graph(sys.argv[1], 84, 12)
    matrix = defect(graph)
    vertices = obstruction(matrix)
    if not vertices:
        print("All defect principal submatrices are positive semidefinite.")
    else:
        witness = principal(matrix, vertices)
        print("Vertices:", *vertices)
        for row in witness:
            print(*row)
        print("Determinant:", determinant(witness))
