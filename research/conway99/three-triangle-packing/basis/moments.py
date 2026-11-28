"""Degree histograms for the 18-point common attachment set of two anticomplete triangles."""
from itertools import product
from math import comb

def distributions(n,s,maxh,extra):
    if not 0<=s<=n*maxh: return []
    a,b=divmod(s,n)
    floor=(n-b)*a*a+b*(a+1)**2
    out=[]
    def rec(h,nleft,sleft,spent,counts):
        if h==maxh:
            if sleft==h*nleft and spent+h*h*nleft<=floor+extra:
                out.append((spent+h*h*nleft,counts+[nleft]))
            return
        for i in range(nleft+1):
            nn=nleft-i;ss=sleft-h*i;spent2=spent+h*h*i
            if ss<nn*(h+1) or ss>nn*maxh:continue
            if nn:
                ll,rr=divmod(ss,nn)
                if spent2+(nn-rr)*ll*ll+rr*(ll+1)**2>floor+extra:continue
            rec(h+1,nn,ss,spent2,counts+[i])
    rec(0,n,s,0,[]);return out

def configs(q):
    specs=[(18,2*q,3),(18,54-2*q,3),(18,54-2*q,3),(39,108+2*q,6)]
    def minimum(n,s,m):
        if not 0<=s<=n*m:return 10**6
        a,b=divmod(s,n);return (n-b)*a*a+b*(a+1)**2
    target=648-2*q
    minval=sum(minimum(*x) for x in specs)
    if target<minval:return [],minval
    sets=[distributions(*x,target-minval) for x in specs]
    return [[r[1] for r in conf] for conf in product(*sets) if sum(v[0] for v in conf)==target and conf[1]<=conf[2]],minval

def quotient(counts):
    import subprocess
    cells=[(g,h,n) for g,ns in enumerate(counts) for h,n in enumerate(ns) if n]
    def deg(g,h):
        return ([h,3-h,3-h,6+h] if g==0 else [h,3-h,6-h,4+h] if g==1 else [h,6-h,3-h,4+h] if g==2 else [h,6-h,6-h,2+h])
    rows=[];cons=[];var={}
    for i,(g,h,n) in enumerate(cells):
        for j,(a,b,m) in enumerate(cells[:i+1]):
            s='x%d_%d'%(i,j);var[i,j]=var[j,i]=s
            cons.append('(declare-const '+s+' Int)')
            cons.append(f'(assert (and (<= 0 {s}) (<= {s} {n*m if i!=j else n*(n-1)//2})))')
    def sm(terms):return '0' if not terms else '(+ '+ ' '.join(terms)+')'
    for i,(g,h,n) in enumerate(cells):
        df=deg(g,h)
        for a in range(4):
            terms=[f'(* {2 if j==i else 1} {var[i,j]})' for j,(t,b,m) in enumerate(cells) if t==a]
            cons.append(f'(assert (= {sm(terms)} {n*df[a]}))')
        terms=[f'(* {b*(2 if i==j else 1)} {var[i,j]})' for j,(t,b,m) in enumerate(cells) if b]
        cons.append(f'(assert (= {sm(terms)} {n*(36+12*(g==0)-h-6*[2,1,1,0][g])}))')
    # Aggregate pair counts common to each class: for pairs of raw groups,
    # every intermediate vertex has exactly df[a] and df[b] neighbors therein.
    # Counts are determined by the same histogram. Verify explicitly.
    for g in range(4):
        for t in range(g+1):
            n=sum(counts[g]);m=sum(counts[t]);tri=[(6,6,0,0)]*3+[(6,0,6,0)]*3
            common=sum(deg(u,h)[g]*deg(u,h)[t]*j if t!=g else comb(deg(u,h)[g],2)*j for u,h,j in cells)
            common+=sum(r[g]*r[t] if t!=g else comb(r[g],2) for r in tri)
            edges=sum(j*deg(u,h)[t] for u,h,j in cells if u==g)//(2 if t==g else 1)
            quota=2*(n*m if g!=t else comb(n,2))-edges
            assert common==quota,(g,t,common,quota)
    cons+=['(check-sat)'];r=subprocess.run(['z3','-T:3','-in'],input='\n'.join(cons),capture_output=True,text=True);return r.stdout.strip()

if __name__=='__main__':
   import sys
   for q in range(14,28):
    conf,low=configs(q); print(q,low,'vs',648-2*q,'classes',len(conf),flush=True)
    if conf and '--quotient' in sys.argv:
        from collections import Counter
        print(Counter(quotient(c) for c in conf),flush=True)
