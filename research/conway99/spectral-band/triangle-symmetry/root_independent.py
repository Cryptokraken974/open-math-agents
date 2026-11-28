"""Independently enumerate invariant neighborhoods from stabilizers and transporters."""
import sys
from collections import Counter

def compose(a,b):
    return tuple(a[k] for k in b)

def indices(mask):
    while mask:
        z=mask&-mask
        yield z.bit_length()-1
        mask-=z

def bitset(values):return sum(1<<x for x in values)

def modrank(rows,eig):
    p=103
    # Separate routine, eliminate columns successively by sparse dictionaries.
    # Rank(A) = rank(A^T); after each nonzero pivot, clear its first coordinate.
    basis={}
    for i,row in enumerate(rows):
        v=[(int(bool(row & (1<<j)))-eig*(i==j))%p for j in range(60)]
        for j in range(60):
            if not v[j]:continue
            if j in basis:
                w=basis[j];factor=v[j]
                for k in range(j,60):v[k]=(v[k]-factor*w[k])%p
            else:
                inverse=pow(v[j],-1,p)
                basis[j]=[z*inverse%p for z in v]
                break
    return len(basis)

def check_action(gens):
    id=tuple(range(60));trans=[None]*60;trans[0]=id;queue=[0]
    for i in queue:
        for g in gens:
            j=g[i]
            if trans[j] is None:
                trans[j]=compose(g,trans[i]);queue.append(j)
    assert len(queue)==60
    inv=[tuple(g.index(i) for i in range(60)) for g in trans]
    stabilizer={compose(inv[g[x]],compose(g,t)) for x,t in enumerate(trans) for g in gens}
    stabilizer.discard(id)
    # An invariant undirected neighborhood is closed both under its stabilizer
    # and under reversing an arc. The reverse of the base arc 0->x is represented
    # at 0 by trans[x]^{-1}(0).
    todo=set(range(3,60));pieces=[]
    while todo:
        orb=[min(todo)];todo.remove(orb[0])
        for x in orb:
            for y in [inv[x][0],*(g[x] for g in stabilizer)]:
                if y in todo:todo.remove(y);orb.append(y)
        labels={i//3 for i in orb}
        if len(labels)==len(orb)<=6:
            pieces.append((tuple(orb),bitset(labels)))
    counts=Counter()
    def visit(start, chosen, touched):
        if len(chosen)<6:
            for k in range(start,len(pieces)):
                o,bs=pieces[k]
                if not touched&bs and len(chosen)+len(o)<=6:visit(k+1,chosen+o,touched|bs)
            return
        ns=(1,2)+chosen
        # For local conditions compare only existing neighbors of vertex zero and
        # then all other points. Compute other rows lazily.
        s=set(ns)
        rowbits=[bitset(ns)]+[0]*59
        for j in ns:
            neighbors=[trans[j][k] for k in ns]
            c=sum(k in s for k in neighbors)
            if c!=int(j in (1,2)):return
            rowbits[j]=bitset(neighbors)
        for j in range(1,60):
            if not rowbits[j]:
                r=bitset(trans[j][k] for k in ns)
                if (r&rowbits[0]).bit_count()>2:return
                rowbits[j]=r
        counts['local']+=1
        # First test -4, independent of the order and primes in the C++ census.
        # Fast binary rank.
        basis={}
        for v in rowbits:
            while v:
                k=v.bit_length()-1
                if k not in basis:basis[k]=v;break
                v^=basis[k]
        if len(basis)>52:return
        counts['bin_m4']+=1
        if modrank(rowbits,-4)>52:return
        counts['p_m4']+=1
        if modrank(rowbits,3)>42:return
        counts['survivor']+=1
    visit(0,(),0)
    return counts

def main(path):
    sums=Counter()
    with open(path) as f:
        while header:=f.readline():
            group,idx,n=map(int,header.split())
            gs=[tuple(map(int,f.readline().split())) for i in range(n)]
            sums.update(check_action(gs))
    print(dict(sums))
    assert not sums['survivor']
if __name__=='__main__':main(sys.argv[1])
