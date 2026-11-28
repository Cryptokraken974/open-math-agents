"""Test ten simultaneous root neighbors in the projected Gram residual."""
from itertools import combinations
from pathlib import Path
from collections import Counter
from norms import projection,positions
from gram import patch
from colors import graph
def search(K,ms):
    n=projection(K);r,den,P,pa,base=n
    xy=[positions(m) for m in ms];size=len(ms)
    lin=[9*sum(pa[i] for i in v) for v in xy]
    bil=[[81*sum(P[i][j] for i in u) for j in range(49)] for u in xy]
    d=[28*den-base+2*lin[i]-sum(bil[i][j] for j in u) for i,u in enumerate(xy)]
    edges=[0]*size;mate=[0]*size
    for i in range(size):
        bi=bil[i];s=ms[i]
        for j in range(i):
            s2=ms[j];t=(s&s2).bit_count()
            if t>1:continue
            target=(-8 if t==0 else 1)*den
            res=target-base+lin[i]+lin[j]-sum(bi[b] for b in xy[j])
            prod=d[i]*d[j];sq=res**2
            if sq>prod or (r>=43 and sq!=prod):continue
            edges[i]|=1<<j;edges[j]|=1<<i
            if not t:mate[i]|=1<<j;mate[j]|=1<<i
    # Build matching pairs first; all four cross-overlaps must be nonmate intersections of size one.
    host=[edges[i]^mate[i] for i in range(size)]
    cnt=0; first=None
    layers=[0]*6
    def go(avail,roots):
        nonlocal cnt,first
        layers[len(roots)//2]+=1
        if len(roots)==10:
            cnt+=1
            if first is None:first=roots[:]
            return
        if avail.bit_count()<10-len(roots):return
        while avail:
            a=avail&-avail;i=a.bit_length()-1;avail-=a
            partners=avail&mate[i]
            while partners:
                b=partners&-partners;j=b.bit_length()-1;partners-=b
                go(avail&host[i]&host[j],roots+[i,j])
    go((1<<size)-1,[])
    return cnt,first,layers
if __name__=='__main__':
    data=[list(map(int,row.split())) for row in Path('colored.txt').read_text().splitlines()]
    for row in Path('normed.txt').read_text().splitlines():
        z,*ms=map(int,row.split());g,*v=data[z];H=graph(g,v[:5]);cls,K=patch(H,v[5:])
        cnt,first,layers=search(K,ms)
        print('patch',z,'compatible ten-star labelings',cnt,'visited mate-block levels',layers,flush=True)
