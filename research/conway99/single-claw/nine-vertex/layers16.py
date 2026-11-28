"""Complete first-exterior-neighborhood profile checks for the 16-edge census."""
from itertools import combinations
from collections import Counter
from pathlib import Path

def graph6(s):
    n=ord(s[0])-63
    stream=''.join(format(ord(x)-63,'06b') for x in s[1:])
    rows=[0]*n
    for (i,j),b in zip(((i,j) for j in range(n) for i in range(j)),stream):
        if b=='1':rows[i]|=1<<j;rows[j]|=1<<i
    return rows

def analyze(graph,profiles=None):
    n=len(graph); pairs=list(combinations(range(n),2));m=sum(map(int.bit_count,graph))//2
    deg=[r.bit_count() for r in graph]
    remain=tuple(2-((graph[i]>>j)&1)-(graph[i]&graph[j]).bit_count() for i,j in pairs)
    assert min(remain)>=0
    opts=[];by=[[] for p in pairs]
    for t in range(1<<n):
        s=t.bit_count()
        if s<2 or any((row&t).bit_count()+((t>>i)&1)>2 for i,row in enumerate(graph)):continue
        residual=tuple(k for k,(i,j) in enumerate(pairs) if t>>i&1 and t>>j&1)
        if any(remain[k]==0 for k in residual):continue
        swapped=[m-deg[i]+s-((t>>i)&1) for i in range(n)]
        if any(v==17 or v>18 for v in swapped):continue
        # An eighteen-edge nine-set in an ambient Conway graph is perfectly dominating.
        if 18 in swapped and any(((t>>i)&1)+deg[i]!=1 for i,v in enumerate(swapped) if v==18):continue
        rec=(t,residual,18 in swapped);j=len(opts);opts.append(rec)
        for k in residual:by[k].append(j)
    counts=Counter()
    def fill(current,prev=-1,prevk=-1,types=(),grid=False):
        ks=[k for k,a in enumerate(current) if a]
        if not ks:
            single=[14-deg[i]-sum(t>>i&1 for t in types) for i in range(n)]
            if min(single)>=0 and len(types)+sum(single)<=99-n:
                counts[grid]+=1
                if profiles is not None: profiles.append(types)
            return
        k=ks[0]
        for j in by[k]:
            if k==prevk and j<prev:continue
            t,res,g=opts[j]
            if any(current[l]==0 for l in res):continue
            c=list(current)
            for l in res:c[l]-=1
            fill(c,j,k,types+(t,),grid or g)
    fill(remain)
    return counts

if __name__=='__main__':
    for l in Path(__file__).with_name('16.txt').read_text().splitlines()[1:]:
        label=l.split()[0]
        print(label,analyze(graph6(label)))
