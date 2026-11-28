"""Local quasi-line test, with explicit odd-cycle witnesses and exact controls."""
from collections import deque
from itertools import combinations, product
from check_two import edges,indices

def check(rows):
    for x,nbr in enumerate(rows):
        colors={}
        parent={}
        for seed in indices(nbr):
            if seed in colors: continue
            colors[seed]=0
            parent[seed]=None
            q=deque([seed])
            while q:
                y=q.popleft()
                for z in indices(nbr & ~rows[y] & ~(1<<y)):
                    if z not in colors:
                        colors[z]=1-colors[y]
                        parent[z]=y
                        q.append(z)
                    elif colors[z]==colors[y]:
                        left=[y]
                        right=[z]
                        while parent[left[-1]] is not None: left.append(parent[left[-1]])
                        while parent[right[-1]] is not None: right.append(parent[right[-1]])
                        while left[-1]==right[-1]:
                            common=left.pop();right.pop()
                            if not left or not right: break
                        cycle=[*left,common,*right[::-1]]
                        assert len(set(cycle))==len(cycle) and len(cycle)%2==1
                        assert all(not(rows[a]>>b&1) for a,b in zip(cycle,cycle[1:]+cycle[:1]))
                        return x,cycle
    return None

def from_H(rows):
    n=len(rows); d=[0]*n
    for i,j in combinations(range(n),2):
        s=((rows[i]>>j)&1)+(rows[i]&rows[j]).bit_count()
        if s not in (1,2): return ('pair',i,j,s)
        if s==1: d[i]|=1<<j; d[j]|=1<<i
    return check(d)

if __name__=='__main__':
    for n in (4,5,6,8,10,12):
        cycle=list(range(n-1))
        adj=set(combinations(cycle,2))-{tuple(sorted((i,(i+1)%(n-1)))) for i in cycle}
        g=edges(n,adj|{(i,n-1) for i in cycle})
        if (n-1)%2: assert check(g) is not None
    for t in (7,11):
        f=[set((i,j)) for i,j in combinations(range(2*t),2) if i^1!=j]
        d=edges(len(f),[(i,j) for i,j in combinations(range(len(f)),2) if f[i]&f[j]])
        assert check(d) is None
        print(f'Neighborhood bipartitions passed on all {len(d)} points.')
    print('Odd-cycle witnesses validated.')
