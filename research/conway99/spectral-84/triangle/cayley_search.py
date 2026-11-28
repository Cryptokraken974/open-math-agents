"""All non-normal Sylow-3 Cayley far graphs. Python 3, exact GF(2/61) ranks."""
from itertools import permutations,product,combinations
from collections import Counter
def alt(n):
 return [p for p in permutations(range(n)) if not sum(t>u for t,u in combinations(p,2))%2]
def group(n,m):
 g=list(product(alt(n),range(m)));d={x:i for i,x in enumerate(g)}
 return [[d[tuple(p[j] for j in q),(a+b)%m] for q,b in g] for p,a in g]
def rankmod(rows, prime):
 n=len(rows);M=[r[:] for r in rows];i=0
 for j in range(n):
    k=next((k for k in range(i,n) if M[k][j]),None)
    if k is None:continue
    M[i],M[k]=M[k],M[i];r=M[i];inv=pow(r[j],-1,prime)
    for k in range(i+1,n):
        w=M[k];z=w[j]*inv%prime
        if z:
            for l in range(j,n):w[l]=(w[l]-z*r[l])%prime
    i+=1
 return i
def run(n,m):
 G=group(n,m); g=range(60);iv=[r.index(0) for r in G]
 a=next(i for i in range(1,60) if G[i][i]==iv[i]);H={a,iv[a]}
 sing=[i for i in g if i and i==iv[i]]
 norm=[(i,iv[i]) for i in g if i and i not in H and i<iv[i]]
 hist=Counter();maximum=0
 for k in range(0,min(len(sing),6)+1,2):
    for ss in combinations(sing,k):
       for pp in combinations(norm,(6-k)//2):
          S=set(ss)|H|{i for pair in pp for i in pair}
          hist['enumerated']+=1
          # Common neighbors of identity and h are number of factorizations
          # h=s*t with s,t in S. S is inverse-closed, so this is (A^2)[e,h].
          cnt=Counter(G[i][j] for i in S for j in S)
          if any(cnt[i]!=int(i in H) for i in S):continue
          hist['unique-triangle']+=1
          if any(c>2 for i,c in cnt.items() if i):continue
          hist['codegree']+=1
          pivot={}
          A=[0]*60
          for i in g:
             v=sum(1<<G[i][j] for j in S);A[i]=v
             v^=1<<i
             while v:
                j=v.bit_length()-1
                if j in pivot:v^=pivot[j]
                else:pivot[j]=v;break
          if len(pivot)>42:continue
          hist['pass-mod2']+=1
          M=[[((A[i]>>j&1)-3*(i==j))%61 for j in g] for i in g]
          score=60-rankmod(M,61);maximum=max(maximum,score)
          if score>=18:
             hist['pass-mod61']+=1
             # Newton identities with exact closed-walk traces of this Cayley graph.
             C=[1];tr=[60];vec=[1]+[0]*59
             for step in range(1,61):
                 vec=[sum(vec[G[i][j]] for j in S) for i in g]
                 tr.append(60*vec[0]); u=-sum(C[i]*tr[step-i] for i in range(step))
                 assert u%step==0;C.append(u//step)
             def multiplicity(lam):
                 v=C[:];q=0
                 while True:
                     w=[v[0]]
                     for a in v[1:]: w.append(w[-1]*lam+a)
                     if w[-1]:return q
                     v=w[:-1];q+=1
             mu=(multiplicity(3),multiplicity(-4))
             print('survivor',sorted(S),mu)
             if mu[0]==18 and 8<=mu[1]<=13:
                 hist['pass-exact']+=1
 print(n,m,hist,'max61 after mod2',maximum,flush=True)
if __name__=='__main__':
 run(5,1);run(4,5)
