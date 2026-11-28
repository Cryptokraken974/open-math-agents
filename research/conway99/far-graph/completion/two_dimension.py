"""Rank-two tight-frame completion. Every surviving pivot-row choice has a polynomial rank-one parity test."""
from itertools import combinations,product
from math import comb
from xor_completion import schur,fill_rank_one,verify,anchor_basis

def complete_two(G,anchors,edge,nonedge,degree,frame,fixed=None):
    args=schur(G,anchors,edge,nonedge,fixed)
    if args is None: return None,None
    verts,d,h,den,known=args
    if min(d,default=0)<0 or sum(d)!=2*frame*den:return None,None
    m=sum(x>0 for x in d)
    if m<2:return None,None
    k=min((i for i,z in enumerate(d) if z),key=d.__getitem__)
    certain={};free=[]
    for j in range(len(d)):
        if j==k:continue
        ij=tuple(sorted((j,k)));opts=(known[ij],) if ij in known else (edge,nonedge)
        possible=[v for v in opts if (v*den+h[ij[0]][ij[1]])**2<=d[k]*d[j]]
        if not possible:return None,None
        if len(possible)==2:free.append(j)
        else:certain[j]=possible[0]
    limit=min(m-1,(4*frame//abs(edge-nonedge))**2//m) if (4*frame)%abs(edge-nonedge)==0 else min(m-1,16*frame*frame//(abs(edge-nonedge)**2*m))
    assert len(free)<=limit,(m,len(free),limit)
    num=degree-sum(G[verts[k]][a]==edge for a in anchors)-sum(z==edge for z in certain.values())
    if not 0<=num<=len(free):return None,None
    if frame==63 and abs(edge-nonedge)==9:
        if len(free)>22 or (num<=8 and len(free)>21):return None,None
    rest=[j for j in range(len(d)) if j!=k]
    pairs=list(combinations(range(len(rest)),2))
    known_next={(i,j):known[rest[i],rest[j]] for i,j in pairs if (rest[i],rest[j]) in known}
    for chosen in combinations(free,num):
        selected=set(chosen);L=dict(certain)
        L.update({j:edge if j in selected else nonedge for j in free})
        row={j:L[j]*den+h[min(k,j)][max(k,j)] for j in rest}
        if d[k]**2+sum(x*x for x in row.values())!=frame*d[k]*den:continue
        new_d=[d[j]*d[k]-row[j]**2 for j in rest]
        new_h=[[0]*len(rest) for j in rest]
        for i,j in pairs:
            a,b=rest[i],rest[j];new_h[i][j]=h[a][b]*d[k]-row[a]*row[b]
        C=fill_rank_one(G,[verts[j] for j in rest],new_d,new_h,den*d[k],edge,nonedge,known_next)
        if C is not None:
            for j in rest:C[verts[k]][verts[j]]=C[verts[j]][verts[k]]=L[j]
            return C,(m,len(free),num,comb(len(free),num))
    return None,None

def run():
    assert max(min(m-1,784//m) for m in range(1,100))==27
    from fractions import Fraction as F
    assert 4851<70**2 and 10143<101**2 and F(171,4)**2<81*23
    # sqrt(290)+sqrt(605)<9sqrt(22), squared and isolated without rounding.
    assert 4*290*605<(81*22-290-605)**2
    assert F(41,2)*F(1265,4)<81**2
    assert F(18)*(81-F(5,4))+63*F(11,2)==81*22
    assert comb(21,8)==203490
    V=list(product(range(3),repeat=2))
    G=[[4 if x==y else -2 if x[0]==y[0] or x[1]==y[1] else 1 for y in V] for x in V]
    n=0
    for anchors in combinations(range(9),2):
        C,stats=complete_two(G,list(anchors),-2,1,4,9)
        assert C is not None
        verify(C,-2,4);n+=1
    print('9-point rook graph: all',n,'two-anchor completions verified')
    V=list(product(range(3),repeat=5));S=set();g=(1,0,0,0,0)
    for _ in range(11):
        S.update([g,tuple((-a)%3 for a in g)])
        g=tuple(((g[i-1] if i else 0)-g[-1]*(2,0,1,2,1)[i])%3 for i in range(5))
    H=[[110 if a==b else -25 if tuple((x-y)%3 for x,y in zip(a,b)) in S else 2 for b in V] for a in V]
    anchors=anchor_basis(H,108)
    C,stats=complete_two(H,anchors,-25,2,22,243)
    assert C is not None
    verify(C,-25,22)
    print('243-point positive control: with 108 anchors, all 29403 pair counts pass; original recovered:',H==C)
    print('Positive residuals, ambiguous pivot entries, chosen edges, pivot combinations:',stats)
    print('Conway bound for m=1..99:',max(min(m-1,784//m) for m in range(1,100)),'by interval width; after tightness/degree: 21 ambiguous and',comb(21,8),'pivot rows at most')
if __name__=='__main__':
    run()
