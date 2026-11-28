"""Cubic marked-Laplacian trace, sample control, and allowable monochrome triangle counts."""
from itertools import combinations, product
from math import comb

def trace_form(A, B):
    n=len(A)
    d=[len(row) for row in B]
    b=sum(d)//2
    rows=(sum(x*x for x in d),sum(x**3 for x in d))
    weight=sum(d[i]*d[j] for i,j in combinations(range(n),2) if j in B[i])
    t2=tdeg=tri=0
    for i,j,k in combinations(range(n),3):
        if not (j in A[i] and k in A[j] and i in A[k]):continue
        marks=sum((j in B[i],k in B[j],i in B[k]))
        t2+=comb(marks,2);tdeg+=comb(marks,2)*(d[i]+d[j]+d[k]);tri+=(marks==3)
    fourQ=sum(comb(x,2) for x in d)-t2
    Q=sum(len(B[i]&B[j])*(len(B[i]&B[j])-1)//2 for i,j in combinations(range(n),2))//2
    assert fourQ==4*Q
    formula=2*rows[1]+10*rows[0]+2*b-2*weight+2*tdeg-8*Q-24*tri
    L=[[(d[i] if i==j else -int(j in B[i])) for j in range(n)] for i in range(n)]
    def mul(P,Q):
        return [[sum(P[i][k]*Q[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    cube=mul(L,mul(L,L))
    direct=sum(4*cube[i][i]+sum(cube[i][j] for j in A[i]) for i in range(n))
    assert formula==direct

def controls():
    V=list(product(range(3),repeat=2));I=range(len(V))
    A=[{j for j in I if sum(a!=b for a,b in zip(x,V[j]))==1} for x in V]
    axes=[(axis,a,b) for axis in range(2) for a,b in combinations(range(3),2)]
    for mask in range(64):
        keep={key for k,key in enumerate(axes) if mask>>k&1}
        B=[set() for i in I]
        for i,j in combinations(I,2):
            if j in A[i]:
                axis=next(k for k in range(2) if V[i][k]!=V[j][k])
                if (axis,*sorted((V[i][axis],V[j][axis]))) in keep:
                    B[i].add(j);B[j].add(i)
        trace_form(A,B)
    print('All 64 square-closed markings on the rook graph: cubic formula equals direct integer trace.')

def profile(m,w,f):
    h=99-w;b=(99*m-w)//2;cut=14*w-2*f
    rh=(m*h-cut)//6;ts=b-cut//2
    square=(w*comb(m-1,2)+h*comb(m,2)-ts)//4
    possible=[]
    for rl in range(w*((m-1)//2)//3+1):
        mixed=((m-1)*w-6*rl)//2
        if mixed<0:continue
        dg2=w*(m-1)**2+h*m*m;dg3=w*(m-1)**3+h*m**3
        wprod=b*m*m-m*(m-1)*w+3*rl
        tdeg=mixed*(3*m-2)+9*(m-1)*rl+9*m*rh
        trace=2*dg3+10*dg2+2*b-2*wprod+2*tdeg-8*square-24*(rl+rh)
        if not trace%7:possible.append(rl)
    print(m,w,f,'redlow',possible,'redhigh',rh,'squares',square)
    return possible

if __name__=='__main__':
    controls()
    for args,r in [((4,18,33),[4]),((4,32,96),[4]),((5,33,90),[5,12,19]),((7,63,315),list(range(0,64,7))),((7,35,105),list(range(0,36,7)))]:
        assert profile(*args)==r
