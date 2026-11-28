"""C++17 and Python 3.10+. Exact binary rank exclusion for the far incidence."""
from collections import Counter,deque
from itertools import combinations,permutations
from math import comb
from pathlib import Path
from tempfile import TemporaryDirectory
import json,subprocess

def parse_cases(raw):
    return [tuple(map(int,l.split())) for l in raw.splitlines() if l]
def code_classes(records):
    # Column vectors have odd parity, so projecting away their final bit is a bijection.
    by_hist={}
    for c in records:
        h=Counter(x&15 for x in c)
        by_hist[bytes(h[i] for i in range(16))]=c
    remaining=set(by_hist); representatives=[]
    # Affine generators: translation by first basis element, cyclic rotation of
    # four coordinates and a transvection. Conjugates give adjacent transvections,
    # and their commutators all elementary additions, hence GL(4,2).
    generators=[tuple(i^1 for i in range(16)),tuple((i>>1)|((i&1)<<3) for i in range(16)),tuple(i^(2*(i&1)) for i in range(16))]
    while remaining:
        seed=min(remaining); todo=deque([seed]);seen={seed}
        while todo:
            h=todo.popleft()
            for g in generators:
                j=bytes(h[i] for i in g)
                if j not in seen:seen.add(j);todo.append(j)
        representatives.append(by_hist[seed]);remaining-=seen
    return representatives

def symmetries(cols):
    # The sole surviving column multiset has no repeats. The first five columns are systematic.
    assert cols[:5]==(1,2,4,8,16) and len(set(cols))==12
    ix={c:i for i,c in enumerate(cols)}
    for images in permutations(cols,5):
        transform=[0]
        for q in images:
            if q in transform:break
            transform.extend([y^q for y in transform])
        else:
            if all(transform[c] in ix for c in cols):yield tuple(ix[transform[c]] for c in cols)

def conjugate(m,g):
    t=[0]*12
    for i,q in enumerate(g):t[q]=g[m[i]]
    return tuple(t)
def dual(h):
    u,v,f=h
    return v,u,tuple(f.index(i) for i in range(12))
def scaffold_classes(cols,raw):
    triples={tuple(tuple(map(int,s.split())) for s in l.split('/')[1:]) for l in raw.splitlines() if l.startswith('candidate')}
    left=set(triples); reps=[]
    if left:
        group=list(symmetries(cols))
        while left:
            x=min(left)
            orbit={tuple(conjugate(m,g) for m in x) for g in group};orbit|={dual(y) for y in orbit}
            assert orbit<=triples
            left-=orbit; reps.append(x)
            print('scaffold class size',len(orbit))
    return reps

def pair_match(cols,uvf):
    u,v,f=uvf
    target=[[2-(i==j)-(f[i]==j)-(f[u[i]]==j)-(v[f[i]]==j) for j in range(12)] for i in range(12)]
    if min(map(min,target))<0:return False,0
    edges=list(combinations(range(12),2))
    plus=[e for e in edges if u[e[0]]!=e[1]]
    minus=[e for e in edges if v[e[0]]!=e[1]]
    rows=[(x,y) for x in plus for y in minus if cols[x[0]]^cols[x[1]]==cols[y[0]]^cols[y[1]] and all(target[i][j] for i in x for j in y)]
    cons=[]
    for x in plus:cons.append((sum(1<<k for k,(a,b) in enumerate(rows) if a==x),1))
    for y in minus:cons.append((sum(1<<k for k,(a,b) in enumerate(rows) if b==y),1))
    for i in range(12):
        for j in range(12):cons.append((sum(1<<k for k,(a,b) in enumerate(rows) if i in a and j in b),target[i][j]))
    states=0
    def dfs(known,selected):
        nonlocal states
        states+=1
        while True:
            before=known;best=None;branches=10**20
            for mask,want in cons:
                avail=mask&~known;size=avail.bit_count();need=want-(mask&selected).bit_count()
                if not 0<=need<=size:return False
                if size==0:continue
                if need==0:known|=avail
                elif need==size:known|=avail;selected|=avail
                else:
                    ways=comb(size,need)
                    if ways<branches:best=avail,need;branches=ways
            if known==before:break
        if best is None:return True
        f,need=best; possible=[i for i in range(len(rows)) if f>>i&1]
        return any(dfs(known|f,selected|sum(1<<j for j in take)) for take in combinations(possible,need))
    return dfs(0,0),states

def binary_rank(rows):
    basis={}
    for row in rows:
        while row and row.bit_length() in basis:row^=basis[row.bit_length()]
        if row:basis[row.bit_length()]=row
    return len(basis)
def partial_control(root):
    data=json.loads((root/'weaker-control.json').read_text())
    rows=data['rows'];cols=data['cols']
    assert len(rows)==len({tuple(x) for x,y in rows})==len({tuple(y) for x,y in rows})==60
    assert all(sum(p in x for x,y in rows)==sum(p in y for x,y in rows)==10 for p in range(12))
    assert all(sum(i in x and j in y for x,y in rows)<=2-(i==j) for i in range(12) for j in range(12))
    assert all(cols[x[0]]^cols[x[1]]==cols[y[0]]^cols[y[1]] for x,y in rows)
    r=binary_rank([sum(1<<p for p in set(x)^set(y)) for x,y in rows])
    assert r==7;print('weaker relaxation has a rank-seven witness')
def run():
    root=Path(__file__).resolve().parent
    partial_control(root)
    with TemporaryDirectory() as tmp:
        ex={}
        for name in ['codes','scaffolds']:
            ex[name]=str(Path(tmp)/name)
            subprocess.run(['c++','-O3','-std=c++17',str(root/(name+'.cpp')),'-o',ex[name]],check=True)
        raw=subprocess.check_output([ex['codes']],text=True)
        representatives=code_classes(parse_cases(raw))
        print('five-dimensional codes up to coordinate relabeling',len(representatives))
        assert len(representatives)==3
        total=0
        for c in representatives:
            r=subprocess.check_output([ex['scaffolds'],*map(str,c)],text=True)
            print(r.splitlines()[-1])
            for x in scaffold_classes(c,r):
                ok,nodes=pair_match(c,x)
                assert not ok;total+=1;print('no pair assignment; recursive calls',nodes)
        assert total==2
        # Distinct affine lifts of the eight points of F2^3; an affine frame is doubled.
        points=list(range(8))+[0,1,2,4]
        four_cols=tuple(p^(8 if p.bit_count()%2==0 else 0) for p in points)
        unblocked=subprocess.check_output([ex['scaffolds'],*map(str,four_cols)],text=True)
        print('four-dimensional code with no weight-four relation:',unblocked.splitlines()[-1])
        assert not any(l.startswith('candidate') for l in unblocked.splitlines())
    full=json.loads((root/'rank-eight-control.json').read_text())
    rows=full['rows']; u,v,f=(full[k] for k in ('u','v','f'))
    assert len(rows)==60 and sorted(f)==list(range(12))
    for mm,offset in [(u,0),(v,1)]:
        assert all(mm[mm[j]]==j!=mm[j] for j in range(12))
        expected={tuple(e) for e in combinations(range(12),2) if mm[e[0]]!=e[1]}
        assert {tuple(row[offset]) for row in rows}==expected
    for p in range(12):
        for q in range(12):
            c=sum(p in a and q in b for a,b in rows)
            assert c==2-(p==q)-(f[p]==q)-(f[u[p]]==q)-(v[f[p]]==q)
    assert binary_rank([sum(1<<p for p in set(x)^set(y)) for x,y in rows])==8
    print('rank-eight positive control satisfies every two-fiber pair assignment and exact near matching count')
    with TemporaryDirectory() as tmp:
        binary=Path(tmp)/'third_fiber'
        subprocess.run(['c++','-O3','-std=c++17',str(root/'third_fiber.cpp'),'-o',str(binary)],check=True)
        data=' '.join(str(i) for labels in [u,v,f]+[pair for row in rows for pair in row] for i in labels)
        summary=subprocess.check_output([str(binary)],input=data,text=True).strip()
        print('third fiber on this rank-eight control:',summary)
        assert summary=='984 single-column options, 198 matching-search nodes, 0 completions'

if __name__=='__main__':run()
