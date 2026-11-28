from collections import Counter
from itertools import permutations
from pathlib import Path
import json

def matchings(V):
    if not V:
        yield ()
        return
    a,*u=V
    for j,b in enumerate(u):
        for m in matchings(u[:j]+u[j+1:]):
            yield ((a,b),)+m

def partner(edges):
    a=[0]*12
    for u,v in edges: a[u]=v;a[v]=u
    return tuple(a)

def part(n,lo=1):
    if n==0:
        yield ()
    for i in range(lo,n+1):
        for p in part(n-i,i): yield (i,)+p

def canon(fs):
    unseen=set(range(12))
    components=[]
    while unseen:
        queue=[min(unseen)]
        vertices=set(queue)
        for v in queue:
            for f in fs:
                w=f[v]
                if w not in vertices:
                    vertices.add(w);queue.append(w)
        unseen.difference_update(queue)
        labels=[]
        for root in queue:
            order=[root]
            ids={root:0}
            word=[]
            for v in order:
                for f in fs:
                    w=f[v]
                    if w not in ids:
                        ids[w]=len(order);order.append(w)
                    word.append(ids[w])
            labels.append(bytes(word))
        components.append(min(labels))
    return tuple(sorted(components))

def main():
    p=partner([(2*i,2*i+1) for i in range(6)])
    allN=list(map(partner,matchings(list(range(12)))))
    gclasses={}
    for pts in part(6):
        offs=0
        edges=[]
        for l in pts:
            edges += [(offs+2*i+1, offs+2*((i+1)%l)) for i in range(l)]
            offs+=2*l
        m=partner(edges); count=0; pc=set()
        for n in allN:
            if any(sum((p[u]==v,m[u]==v,n[u]==v))==2 for u in range(12) for v in {p[u],m[u],n[u]}):
                continue
            count+=1
            key=canon((p,m,n))
            gclasses.setdefault(key,(p,m,n))
            pc.add(key)
        print(pts,count,len(pc))
    print('colored',len(gclasses),flush=True)
    distinct={}
    for h in gclasses.values():
        k=min(canon(t) for t in permutations(h))
        distinct.setdefault(k,h)
    print('uncolored',len(distinct),Counter(tuple(len(s)//3 for s in k) for k in distinct))
    Path(__file__).with_name('representatives.json').write_text(json.dumps(list(distinct.values()),separators=(',',':')))
if __name__=='__main__':main()
