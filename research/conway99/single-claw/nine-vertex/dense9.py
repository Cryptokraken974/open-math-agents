"""Exact enumeration after the eigenvector argument fixes the first six adjacencies."""
from itertools import combinations
from collections import Counter

# 0,1,2 attached to positive vertex 7; 3,4,5 to positive 8. Vertex 6 attaches to neither.
def run():
    degree=[3]*6+[4]
    old=[0]*7
    count=Counter()
    def visit(i):
        if i==7:
            count['degree']+=1
            a=[v+(1<<7) if k<3 else v+(1<<8) if k<6 else v for k,v in enumerate(old)]+[7,56]
            for j,k in combinations(range(9),2):
                if (a[j]&a[k]).bit_count()+int((a[j]>>k)&1)>2:return
            count['caps']+=1
            return
        need=degree[i]-old[i].bit_count()
        active=[j for j in range(i+1,7) if old[j].bit_count()<degree[j]]
        if need<0 or need>len(active):return
        for subset in combinations(active,need):
            for j in subset:old[i]^=1<<j;old[j]^=1<<i
            visit(i+1)
            for j in subset:old[i]^=1<<j;old[j]^=1<<i
    visit(0)
    print(count)
if __name__=='__main__':run()
