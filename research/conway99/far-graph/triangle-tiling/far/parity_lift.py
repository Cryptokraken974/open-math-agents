"""Reduce the balanced signed Gram constraints mod 4 to affine F2 equations."""
def parity_lift(C,G):
    n=len(C)
    S=[{p for p,c in enumerate(s) if c==1} for s in C]
    labels=[(i,p) for i in range(n) for p in sorted(S[i])]
    b={q:1<<j for j,q in enumerate(labels)}
    piv={}
    def put(row,rhs):
        while row:
            k=row.bit_length()-1
            if k not in piv:
                piv[k]=(row,rhs); return
            v,c=piv[k]
            row^=v;rhs^=c
        if rhs:raise ValueError('inconsistent signed Gram modulo four')
    for i in range(n):
        put(sum(b[i,p] for p in S[i]),(len(S[i])//2)%2)
        for j in range(i):
            s=S[i]&S[j]
            d=len(s)-G[i][j]
            if d%2 or not (0<=d<=2*len(s)):
                raise ValueError('wrong signed pair magnitude or parity')
            put(sum(b[i,p]+b[j,p] for p in s),(d//2)%2)
    nullity=len(b)-len(piv)
    z=0
    for k,(v,c) in sorted(piv.items()):
        if ((v&z).bit_count()&1)^c:z|=1<<k
    rows=[tuple(0 if p not in S[i] else -1 if z&b[i,p] else 1 for p in range(len(C[i]))) for i in range(n)]
    return nullity,rows
