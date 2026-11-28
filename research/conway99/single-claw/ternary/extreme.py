from itertools import combinations,combinations_with_replacement
from certificate import k,profiles
from smalltype import induced

def hist(n,t,m,vals):
    if len(vals)==1:
        return [(n,)] if t==n*vals[0] and m==n*vals[0]**2 else []
    rows=[]
    for c in range(n+1):
        v=vals[0]
        if ((t-c*v)**2>(n-c)*(m-c*v*v) or t-c*v<(n-c)*vals[1]
                or t-c*v>(n-c)*vals[-1]): continue
        rows.extend((c,)+r for r in hist(n-c,t-c*v,m-c*v*v,vals[1:]))
    return rows

assert hist(24,141,835,[4,5,6,7])==[(0,5,17,2),(1,2,20,1)]
assert not induced()
def p(w):return 29*(k(4,w)-4158)+k(6,w)-97944
base=p(0)+2*p(99)
worst=max(2*sum(p(99-i) for i in row) for row in profiles if max(row)<=48)
assert (base,worst)==(75919279590,-880848)
assert 3*(-worst)+6*base < 3**12*(-worst)
print("141-rainbow extreme excluded. Without a 51-point fiber the ternary dimension is at most eleven.")
