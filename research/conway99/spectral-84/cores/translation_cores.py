"""Enumerate all eligible five-direction Cayley subgraphs on groups of order 99."""
from collections import Counter


def enumerate_cores(m, n):
    vertices = range(m * n)
    def add(x, y):
        return ((x // n + y // n) % m) * n + (x % n + y % n) % n
    minus = [(-(x // n)) % m * n + (-(x % n)) % n for x in vertices]
    table = [[add(x, y) for y in vertices] for x in vertices]
    choices = [x for x in vertices if x < minus[x]]
    levels, eligible = Counter(), Counter()
    def visit(steps, counts, start):
        levels[len(steps) // 2] += 1
        if len(steps) == 10:
            possible = 0
            for x in choices:
                if x in steps or counts[x] > 1:
                    continue
                if all(counts[z] < 2 - (z in steps) for z in (table[x][s] for s in steps)):
                    possible += 1
            eligible[possible] += 1
        for i in range(start, len(choices)):
            x = choices[i]
            y = minus[x]
            if counts[x] > 1:
                continue
            enlarged = steps | {x,y}
            new = counts.copy()
            # In an abelian Cayley graph codegrees count ordered sums of steps.
            # Ignore the zero displacement (the diagonal).
            new[table[x][x]] += 1
            new[table[y][y]] += 1
            for s in steps:
                new[table[s][x]] += 2
                new[table[s][y]] += 2
            if all(new[z] <= 2 - (z in enlarged) for z in vertices if z):
                visit(enlarged, new, i + 1)
    visit(set(), [0]*len(vertices), 0)
    print((m,n), sorted(levels.items()), sorted(eligible.items()))
    return levels, eligible


if __name__ == '__main__':
    for m, n, expected in [(99,1,{0:15525,1:2040}), (33,3,{0:28140,1:3480,2:240})]:
        levels, data = enumerate_cores(m,n)
        assert max(levels) == 5 and data == expected
