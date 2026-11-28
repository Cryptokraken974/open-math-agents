"""Classify cyclically invariant projections using exact arithmetic in the standard library."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product

def perfect_matchings(values):
    if not values:
        yield ()
        return
    a,*rest=values
    for i,b in enumerate(rest):
        for tail in perfect_matchings(rest[:i]+rest[i+1:]):
            yield ((a,b),)+tail

MATCHINGS=list(perfect_matchings(range(6)))
EDGES=list(combinations(range(6),2))

def totals():
    matchings=[set(EDGES.index(e) for e in m) for m in MATCHINGS]
    def visit(k,remaining,chosen):
        if k==15:
            if not any(remaining):
                yield chosen
            return
        for n in range(1+min(remaining[e] for e in matchings[k])):
            new=tuple(x-n*(e in matchings[k]) for e,x in enumerate(remaining))
            if any(new[e] and not any(e in m for m in matchings[k+1:]) for e in range(15)):
                continue
            yield from visit(k+1,new,chosen+(n,))
    return list(visit(0,(4,)*15,()))

def orientation_basis():
    labels=[{a:j for j,e in enumerate(m) for a in e} for m in MATCHINGS]
    A=[[Fraction((0,1,-1)[(x[i]-x[j])%3]) for x in labels] for i,j in EDGES]
    used=[]
    for col in range(15):
        pivot=next((r for r in range(len(used),15) if A[r][col]),None)
        if pivot is None:continue
        row=len(used)
        A[row],A[pivot]=A[pivot],A[row]
        A[row]=[x/A[row][col] for x in A[row]]
        for r in range(15):
            if r!=row:A[r]=[a-A[r][col]*b for a,b in zip(A[r],A[row])]
        used.append(col)
    basis=[]
    for col in range(15):
        if col not in used:
            v=[0]*15
            v[col]=1
            for row,pivot in enumerate(used):
                val=-A[row][col]
                assert val.denominator==1
                v[pivot]=val.numerator
            basis.append(v)
    assert len(basis)==5
    return basis

def enumerate_profiles():
    T=totals()
    B=orientation_basis()
    byparity=defaultdict(list)
    for t in T:byparity[tuple(x%2 for x in t)].append(t)
    out=set()
    for coeff in product(range(-4,5),repeat=5):
        d=tuple(sum(a*b for a,b in zip(coeff,k)) for k in zip(*B))
        for t in byparity.get(tuple(x%2 for x in d),[]):
            if all(abs(x)<=y for x,y in zip(d,t)):
                out.add(tuple(z for a,b in zip(t,d) for z in ((a+b)//2,(a-b)//2)))
    assert len(T)==228 and len(out)==1371
    return out

def distinct_profiles():
    raw=enumerate_profiles()
    relabelings=[]
    for perm in permutations(range(6)):
        p=[]
        for m in MATCHINGS:
            im=[tuple(sorted((perm[a],perm[b]))) for a,b in m]
            order=[sorted(im).index(e) for e in im]
            flip=sum(a>b for a,b in combinations(order,2))%2
            j=MATCHINGS.index(tuple(sorted(im)))
            p.extend((2*j+flip,2*j+1-flip))
        relabelings.append(p)
    reps=[]
    while raw:
        z=min(raw); orbit=set()
        for p in relabelings:
            v=tuple(z[i] for i in p)
            orbit.add(v)
            orbit.add(tuple(v[i^1] for i in range(30)))
        assert orbit<=raw
        raw-=orbit
        reps.append((z,len(orbit)))
    assert len(reps)==20
    return reps

def color_rows(profile):
    rows=[]
    for q,m in enumerate(MATCHINGS):
        pair_index=[next(i for i,e in enumerate(m) if c in e) for c in range(6)]
        for inv in range(2):
            for _ in range(profile[2*q+inv]):
                for k in range(3):rows.append(tuple((k+(1-2*inv)*i)%3 for i in pair_index))
    assert len(rows)==60
    return rows
