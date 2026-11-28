"""Exact small degree/triangle-moment sieve for three square-opposition classes."""
from functools import lru_cache
from itertools import combinations,product
from math import comb
@lru_cache(None)
def profiles(length,maximum):
    values={(0,0)}
    for _ in range(length):
        values={(a+j,b+comb(j,2)) for a,b in values for j in range(maximum+1)}
    out={}
    for a,b in values:out.setdefault(a,set()).add(b)
    return out
def admissible(m,t):
    if t<m: return set()
    P=profiles(t,min(15-m,t-m)//2); Q=profiles(99-t,m//2); out=set()
    for p,v1 in P.items():
        if p%3:continue
        q=p+(99*m-15*t)//2
        if q%3 or q not in Q:continue
        E=t*(m-1)//2+p
        if 18*E>t*(27+t) or p//3%7!=m*(1-m)%7:continue
        base=t*(m-1)*(m-2)+(4*m-2)*p+(99-t)*m*(m-1)-(4*m-6)*q
        I,rem=divmod(2*t*(t-1)-2*E-base,8)
        if rem:continue
        if any(I-i in Q[q] and i<=comb(p//3,2) and I-i<=comb(q//3,2) for i in v1):
            out.add((p//3,q//3))
    return out
def census():
    options={}
    for m in range(4,8):
        for t in range(max(1,9*(m-4)),9*m+1):
            if t%14==m and (a:=admissible(m,t)):options[(m,t)]=a
    out=[]
    for m in [(4,4,7),(4,5,6),(5,5,5)]:
        for w in product(*[[t for M,t in options if M==mi] for mi in m]):
            if sum(w)!=99 or any(m[i]==m[i+1] and w[i]>w[i+1] for i in (0,1)):continue
            def goodrow(i):
                j,k=sorted(set(range(3))-{i})
                for outgoing,_ in options[m[i],w[i]]:
                    for v in range(m[i]*m[j]%7,outgoing+1,7):
                        if (outgoing-v)%7==m[i]*m[k]%7:
                            row=[0]*3;row[j]=v;row[k]=outgoing-v
                            yield tuple(row)
            for T in product(*(list(goodrow(i)) for i in range(3))):
                if any((sum(T[i]),sum(row[i] for row in T)) not in options[m[i],w[i]] for i in range(3)):continue
                if any(w[i]*m[j]-6*T[i][j]!=w[j]*m[i]-6*T[j][i] for i,j in combinations(range(3),2)):continue
                out.append((m,w,T))
    return out
if __name__=='__main__':
    out=census()
    assert len(out)==3
    for e in out:print(e)
    m,t,high=5,33,8
    acceptable=[]
    for F in range(23):
        S1,S2,S3=(t*(m-1)**p+(99-t)*m**p for p in (1,2,3))
        K=t*(m-1)//2-3*F
        R=F+high;C=K+3*R
        P=m*m*S1-2*m*(m-1)*t+6*F
        V=2*(K*(3*m-2)+9*(m-1)*F+9*m*high)
        if (2*S3-P+9*S2+2*S1+2*C+V-24*R)%7==0:acceptable.append(F)
    assert acceptable==[5,12,19]
    assert all((9+2*sum(fs))%7==4 for fs in product(acceptable,repeat=3))
    print('The equal-valency row violates 7 | number of rainbow triangles.')

if __name__=='__main__':
    binary={(m,t):admissible(m,t) for m in range(4,8) for t in range(max(1,9*(m-4)),9*m+1) if t%14==m}
    binary={k:v for k,v in binary.items() if v}
    expected={(4,18):{(2,23)},(4,32):{(16,2)},(5,19):{(1,36)},(5,33):{(8,8)},(7,35):{(0,28)},(7,63):{(42,0)}}
    assert binary==expected
    for m,t in expected:
        if m==4:continue
        e=(99*m-t)//2
        print('Possible binary class sizes', e, 693-e)
