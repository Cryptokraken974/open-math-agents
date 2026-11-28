"""Exhaust possible far Cayley graphs for the two groups with nonnormal Sylow 3.

Labels represent A5 as even permutations, A4 x C5 as even permutations paired
with a residue modulo five. Fix a Sylow 3 subgroup by conjugacy.
"""
from itertools import permutations, combinations

def finite_group(n):
    perms=[x for x in permutations(range(n)) if sum(x[i]>x[j] for i,j in combinations(range(n),2))%2==0]
    m=1 if n==5 else 5
    G=[(p,i) for p in perms for i in range(m)]
    labels={x:i for i,x in enumerate(G)}
    table=[[labels[(tuple(p[x] for x in q),(u+v)%m)] for q,v in G] for p,u in G]
    return table

def inverse_closed_subsets(orbits,k):
    inv=[t for t in orbits if len(t)==1]
    double=[t for t in orbits if len(t)==2]
    for i in range(0,k+1,2):
        for x in combinations(inv,i):
            for y in combinations(double,(k-i)//2):
                yield tuple(e for block in x+y for e in block)

def rank_exceeds_42(table,S,p=101):
    n=len(table)
    rows = []
    for i in range(n):
        row=[0]*n
        for s in S:row[table[i][s]]=1
        row[i]=-3%p
        rows.append(row)
    rank=0
    for col in range(n):
        r=next((k for k in range(rank,n) if rows[k][col]),None)
        if r is None:continue
        rows[rank],rows[r]=rows[r],rows[rank]
        lead=rows[rank]
        inv=pow(lead[col],-1,p)
        for k in range(rank+1,n):
            row=rows[k]
            f=row[col]*inv%p
            if f:
                for j in range(col,n):row[j]=(row[j]-f*lead[j])%p
        rank+=1
        if rank>42:return True
    return False

def run(n):
    T=finite_group(n)
    inv=[row.index(0) for row in T]
    h=next(i for i in range(1,60) if T[T[i][i]][i]==0)
    fixed=(h,inv[h])
    orbits=sorted({tuple(sorted({i,inv[i]})) for i in range(1,60) if i not in fixed})
    counts=[0,0,0,0]
    for vary in inverse_closed_subsets(orbits,6):
        S=fixed+vary
        counts[0]+=1
        N=[0]*60
        for i in S:
            for j in S:N[T[i][j]]+=1
        if any(N[i]!=(1 if i in fixed else 0) for i in S):continue
        counts[1]+=1
        if any(N[i]>2 for i in range(1,60)):continue
        counts[2]+=1
        if rank_exceeds_42(T,S):continue
        counts[3]+=1
        print('survivor',n,S,flush=True)
    print('group',n,'total/unique triangle/codegree cap/nullity candidate:',counts,flush=True)
    return counts

if __name__=='__main__':
    run(4)
    run(5)

def qualifying_labels(S):
    T=finite_group(5)
    N=[sum(1<<mul[s] for s in S) for mul in T]
    w=[[2-int(bool(N[i]>>j&1))-(N[i]&N[j]).bit_count() if i!=j else 0 for j in range(60)] for i in range(60)]
    pos=[sum(1<<j for j in range(60) if w[i][j]>0) for i in range(60)]
    answer=[0,0]
    allowed=[]
    def rec(chosen,avail,remain):
        if not remain:
            answer[0]+=1
            if all((chosen & N[v]).bit_count()==1 for v in range(60) if chosen>>v&1):
                answer[1]+=1
                allowed.append(chosen)
            return
        while avail.bit_count() >= remain:
            lsb=avail & -avail
            v=lsb.bit_length()-1
            avail ^= lsb
            rec(chosen|lsb,avail & pos[v],remain-1)
    rec(0,(1<<60)-1,10)
    print('A5',S,'10-cliques/perfect-matching labels:',answer,flush=True)
    cover=[sum(1 for row in allowed if row>>i&1) for i in range(60)]
    bad=[(i,j) for i in range(60) for j in range(i) if sum(bool(row>>i&1 and row>>j&1) for row in allowed)<w[i][j]]
    print('label occurrence vertex min/max',min(cover),max(cover),'deficient pairs',len(bad),'example',bad[:1],flush=True)
    return w,allowed

if __name__=='__main__':
    for S in [(1,2,3,27,31,54,34,42),(1,2,8,41,32,45,44,58),(1,2,11,53,35,57,46,56)]:
        qualifying_labels(S)
