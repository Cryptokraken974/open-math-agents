"""Enumerate all odd levels C <= 20*3200^2 using CRT and modular roots."""
from math import isqrt

def primes():
    p = 3
    while True:
        if all(p % d for d in range(3, isqrt(p) + 1, 2)):
            yield p
        p += 2

def roots(p):
    return {j * (j - 1) % p for j in range(p)}

def main():
    limit = 20 * 3200**2
    wheel, residues = 2, [1]
    ps = primes()
    for p in ps:
        excluded = roots(p)
        residues = [r + t * wheel for r in residues for t in range(p)
                    if (r + t * wheel) % p not in excluded]
        wheel *= p
        if p == 17:
            break
    levels = [c for r in residues for c in range(r, limit + 1, wheel)]
    for p in ps:
        previous = levels
        excluded = roots(p)
        levels = [c for c in previous if c % p not in excluded]
        if not levels:
            print("limit", limit, "maximum least root prime", p,
                  "attainers", sorted(previous))
            return

if __name__ == "__main__":
    main()
