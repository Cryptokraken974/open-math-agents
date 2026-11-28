"""Verify exact Farkas certificates for the maximum-degree bound at 687 to 689 edges.
Requires only the Python standard library; run in the directory containing degree_certificates.json.
"""
from fractions import Fraction
import json
from pathlib import Path


def systems():
    for h in (4, 5, 6):
        k = 54*h - 183
        for p in range(max(1, 14-2*h), 99):
            Q = p+2*h
            max_w = min(56*h-p, Q+k)
            if Q*Q > (99-p)*max_w:
                continue
            if p >= 15 and 15*Q > 840*h-198*p+2*p*p:
                continue
            split = min(13, (p+2)//2)
            for rmax in range(split, min(13,p)+1):
                kinds = [(q, r) for q in range(1, 15) if q*(q-1) <= k
                         for r in range(min(rmax, 14-q)+1)]
                conditions = []

                def le(f, limit):
                    conditions.append(([f(q, r) for q, r in kinds], limit))

                le(lambda q,r: q, Q)
                le(lambda q,r: -q, -Q)
                le(lambda q,r: q*q, max_w)
                le(lambda q,r: 1, 99-p)
                le(lambda q,r: -1, -8)
                le(lambda q,r: -q*r, -14*p)
                le(lambda q,r: r*(r-1), 2*p*(p-1))
                le(lambda q,r: r, 15*p)
                le(lambda q,r: (p-r)*max(0, 14*q-r)+p*q*(q-1), p*k)
                if p >= 15:
                    le(lambda q,r: 15*q*q, 840*h-198*p+2*p*p)
                if rmax > split:
                    le(lambda q,r: int(r > p+2-rmax), 1)
                    le(lambda q,r: -int(r == rmax), -1)
                yield f'{h},{p},{rmax}', conditions


def verify(path):
    certs = json.loads(path.read_text())
    count = 0
    for key, constraints in systems():
        weights = list(map(Fraction, certs.pop(key)))
        if len(weights) != len(constraints) or min(weights) < 0:
            raise ValueError(f'{key}: invalid multipliers')
        if sum(a*b for a, (_,b) in zip(weights,constraints)) >= 0:
            raise ValueError(f'{key}: right hand side is nonnegative')
        for i in range(len(constraints[0][0])):
            if sum(a*row[i] for a,(row,_) in zip(weights,constraints)) < 0:
                raise ValueError(f'{key}: coefficient {i} is negative')
        count += 1
    if certs:
        raise ValueError('unused certificates')
    return count


if __name__ == '__main__':
    count = verify(Path(__file__).with_name('degree_certificates.json'))
    print(f'Verified {count} exact rational certificates for h=4,5,6.')
