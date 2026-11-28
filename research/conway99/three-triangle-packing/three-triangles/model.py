"""Generate an exact satisfiability instance for one anchor template. Standard Python 3."""
from itertools import combinations
from pathlib import Path
import sys

def tags(mask):
    if not 0<=mask<2**27:raise ValueError('invalid mask')
    triples=[(i%3,3+i//3%3,6+i//9) for i in range(27) if (mask>>i)&1]
    result=[sum(1<<c for c in t) for t in triples]
    for c in range(9):result.extend([1<<c]*sum(c in t for t in triples))
    for i,j in combinations(range(9),2):
        if i//3==j//3:continue
        n=2-sum(i in t and j in t for t in triples)
        if n<0:raise ValueError('line exceeds two')
        result.extend([(1<<i)|(1<<j)]*n)
    result.extend([0]*(36-len(triples)));assert len(result)==90
    return result

def make(mask,p):
    T=tags(mask); ids=range(90)
    def edge(i,j):return 'x%d_%d'%(min(i,j),max(i,j))
    possible={(i,j) for i,j in combinations(ids,2) if (T[i]&T[j]).bit_count()<2}
    def ok(i,j):return (min(i,j),max(i,j)) in possible
    def bound(out,expr,k,upper=True):
        if upper and len(expr)<=k:return
        if not upper and k==0:return
        if k<0 or (not upper and k>len(expr)):out.write('(assert false)\n');return
        if k==0:
            for a in expr:out.write('(assert (not '+a+'))\n')
            return
        out.write('(assert ((_ '+('at-most' if upper else 'at-least')+' '+str(k)+') '+' '.join(expr)+'))\n')
    with Path(p).open('w') as out:
        out.write('(set-logic ALL)\n')
        for i,j in sorted(possible):out.write(f'(declare-const {edge(i,j)} Bool)\n')
        for i in ids:
            inc=[edge(i,j) for j in ids if ok(i,j)];d=14-T[i].bit_count()
            bound(out,inc,d);bound(out,inc,d,False)
        for i,j in combinations(ids,2):
            terms=([edge(i,j)] if ok(i,j) else [])+[f'(and {edge(i,k)} {edge(j,k)})' for k in ids if ok(i,k) and ok(j,k)]
            bound(out,terms,2-(T[i]&T[j]).bit_count())
        out.write('(check-sat)\n')
        out.write('(get-value ('+' '.join(edge(i,j) for i,j in sorted(possible))+'))\n')
    return len(possible)
if __name__=='__main__':
    if len(sys.argv)!=3:raise SystemExit('Usage: python3 model.py HEXMASK output.smt2')
    print('exterior edge variables',make(int(sys.argv[1],16),sys.argv[2]))
