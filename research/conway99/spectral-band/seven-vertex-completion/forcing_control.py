"""Check the forcing estimate exactly and decode a known graph after an arbitrary admissible ordering."""
from fractions import Fraction
from math import comb
import itertools
import random
from restore import ternary_graph


def recover(induced,degree,order):
    rows=list(induced)
    while len(rows)<order:
        pivot=next((i for i,r in enumerate(rows) if r.bit_count()==degree-1),None)
        if pivot is None:
            return None
        new=1<<pivot
        for i,r in enumerate(rows):
            if i==pivot:continue
            a=2-((rows[pivot]>>i)&1)-(rows[pivot]&r).bit_count()
            if a not in (0,1):return None
            if a:new|=1<<i
        k=len(rows)
        for i in range(k):
            if new>>i&1:rows[i]|=1<<k
        rows.append(new)
    if any(row.bit_count()!=degree for row in rows):return None
    if not all((rows[i]&rows[j]).bit_count()==2-(rows[i]>>j&1)
               for i,j in itertools.combinations(range(order),2)):return None
    return rows


def main():
    total=Fraction(0)
    for j in range(1,15):
        for q in range(max(0,j-7),j//2+1):
            choices=comb(7,q)*comb(7-q,j-2*q)*2**(j-2*q)
            union=14*j-comb(j,2)-q
            total+=(-1)**(j+1)*Fraction(99*choices,1+union)
    assert total==Fraction(898417354501307048866933,45586407197340928261980)
    print("Expected recoverable vertices on 99:",total)
    full=ternary_graph()
    for seed in (47,112,900):
        order=list(range(len(full)))
        random.Random(seed).shuffle(order)
        marked=set()
        for x,r in enumerate(full):
            y=next(i for i in reversed(order) if i==x or r>>i&1)
            if y!=x:marked.add(y)
        old=[i for i in order if i not in marked]
        sub=[sum(1<<j for j,y in enumerate(old) if full[x]>>y&1) for x in old]
        assert recover(sub,22,len(full)) is not None
        print("Reconstructed",len(marked),"deleted ternary vertices for shuffle",seed)

if __name__=="__main__":main()
