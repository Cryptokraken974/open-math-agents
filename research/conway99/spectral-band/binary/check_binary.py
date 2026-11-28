"""Binary parity and finite-field rank certificate on an 84-vertex edge list.
Accepts the text format (rank line then pairs) or JSON pairs.
"""
import argparse, collections, itertools, json
from pathlib import Path

def mask(iterable):
    return sum(1 << i for i in iterable)

def apply(rows, v):
    s=0
    while v:
        bit=v&-v
        s^=rows[bit.bit_length()-1]
        v^=bit
    return s

def rank(rows):
    piv={}
    for x in rows:
        while x:
            i=x.bit_length()
            if i not in piv:
                piv[i]=x;break
            x^=piv[i]
    return len(piv)

def analyze(p):
    F=[set(e) for e in itertools.combinations(range(14),2) if e[0]//2!=e[1]//2]
    Opp=[{j^1 for j in x} for x in F]
    text=Path(p).read_text().strip()
    edges=json.loads(text) if text.startswith('[') else [tuple(map(int,line.split())) for line in text.splitlines()[1:]]
    H=[0]*84
    for i,j in edges:
        assert i!=j and 0<=i<84 and 0<=j<84 and not H[i]&(1<<j)
        H[i]^=1<<j;H[j]^=1<<i
    T=[mask(j for j,y in enumerate(F) if len(y&m)%2) for m in Opp]
    E=[a^b for a,b in zip(T,H)]
    D=[mask(j for j,y in enumerate(F) if len(y&x)%2) for x in F]
    pairs=list(itertools.combinations(range(84),2))
    syndrome=rank([apply(H,row)^row^d for row,d in zip(H,D)])
    inc=[mask(x for x,e in enumerate(F) if i in e) for i in range(14)]
    eu=rank([apply(E,k) for k in inc])
    idem=rank([apply(E,row)^row for row in E])
    missing=sum((not H[i]&(1<<j)) and not (H[i]&H[j]) for i,j in pairs)
    print(Path(p).name,'edges',len(edges),'degree',sorted(collections.Counter(x.bit_count() for x in H).items()),
          'diameter2-missing',missing,'parity residual rank',syndrome,
          'EU rank',eu,'idempotence residual rank',idem,'E rank',rank(E))
    return syndrome,eu,idem,rank(E),missing

if __name__=='__main__':
    import sys
    for p in sys.argv[1:]:analyze(p)
