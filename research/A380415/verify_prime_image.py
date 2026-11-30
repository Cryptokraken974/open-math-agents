"""Replay the strict witnesses by searching in seed coordinates using a linear sieve."""
from array import array
from math import isqrt,lcm
from pathlib import Path
from hashlib import sha256
from struct import pack
from ratio_cover import phi
def verify(record):
    m,n,b,last=map(int,record[:4])
    cap=3*n
    least=array('I',[0])*(1+cap)
    primes=[]
    for i in range(2,cap+1):
        if not least[i]:
            least[i]=i
            primes.append(i)
        for p in primes:
            if p>least[i] or i*p>cap:break
            least[i*p]=p
    assert least[2*n-1]==2*n-1
    state=2*n-2
    digest=sha256()
    for k in range(n-2,b-1,-1):
        q=lcm(m,2)
        s=state-max(0,(state+2*k+1-cap+q-1)//q)*q
        while s>=0:
            x=s+1
            y=x+2*k
            if x>=2 and least[x]==x and least[y]==y:break
            s-=q
        assert s>=0 and s<=state and s%q==state%q
        digest.update(pack('<I',y))
        state=y-1
    assert state==last and digest.hexdigest()==record[-1]
    actual=0
    for k in range(n,b,-1):actual=phi(2*k-1+actual)
    print(m,n,'abstract',state,'actual',actual,flush=True)
    assert actual==32
for line in Path('prime-image-path.log').read_text().splitlines():verify(line.split())
