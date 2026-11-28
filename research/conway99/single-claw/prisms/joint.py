"""Check simultaneous symmetries of prism positions and central colors."""
from fractions import Fraction
from itertools import combinations,permutations,product
from math import lcm
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys
from profiles import MATCHINGS

POSITIONS={'id':tuple(range(6)), '2':(1,0,2,3,4,5), '22':(1,0,3,2,4,5),
           '222':(1,0,3,2,5,4), '3':(1,2,0,3,4,5), '33':(1,2,0,4,5,3),
           '4':(0,1,3,4,5,2), '5':(0,2,3,4,5,1), '6':(1,2,3,4,5,0)}
COLORS={'id':(0,1,2),'3':(1,2,0),'2':(0,2,1)}
CASES=[('3','id',0,0),('3','3',4086,126),('33','id',3741,110),
       ('33','3',69018,2149),('5','id',1212,67),('6','id',79,17),
       ('4','id',2317,132),('222','id',72283,615),
       ('2','id',14679,134),('22','id',669879,14933),('2','2',190227,4162),
       ('22','2',105271,6856),('222','2',1250311,26889)]

def word_orbits(p,c):
    legal={tuple(next(colors[i] for i,e in enumerate(m) if j in e) for j in range(6))
           for m in MATCHINGS for colors in permutations(range(3))}
    oo=[]
    while legal:
        w=min(legal);orbit={w}
        def transform(v):return tuple(c[v[i]] for i in p)
        v=transform(w)
        while v!=w:orbit.add(v);v=transform(v)
        legal-=orbit;oo.append(sorted(orbit))
    return oo

def reduced(oo):
    n=len(oo)
    mat=[[Fraction(sum(w[i]==a and w[j]==b for w in orbit)) for orbit in oo]+[Fraction(4 if a==b else 8)]
         for i,j in combinations(range(6),2) for a,b in product(range(3),repeat=2)]
    pivot=[]
    for c in range(n):
        i=len(pivot);r=next((r for r in range(i,len(mat)) if mat[r][c]),None)
        if r is None:continue
        mat[i],mat[r]=mat[r],mat[i]
        factor=mat[i][c];mat[i]=[v/factor for v in mat[i]]
        for r,row in enumerate(mat):
            if r!=i and row[c]:mat[r]=[v-row[c]*u for v,u in zip(row,mat[i])]
        pivot.append(c)
    assert all(not any(row) for row in mat[len(pivot):])
    free=[i for i in range(n) if i not in pivot]
    out=[]
    for row in mat[:len(pivot)]:
        factor=lcm(*(v.denominator for v in row))
        out.append([factor,int(factor*row[-1]),*(int(factor*row[i]) for i in free)])
    return out,pivot,free

def equivalent_permutations(oo):
    index={r:i for i,orbit in enumerate(oo) for r in orbit}
    maps=set()
    for p in permutations(range(6)):
        for c in permutations(range(3)):
            images=[]
            for i,orbit in enumerate(oo):
                dest={index[tuple(c[w[j]] for j in p)] for w in orbit}
                if len(dest)!=1:break
                d=next(iter(dest))
                if len(oo[d])!=len(orbit):break
                images.append(d)
            else:maps.add(tuple(images))
    return maps

def main():
    src=Path(__file__).resolve().parent
    with TemporaryDirectory() as directory:
        out=Path(directory)
        for code,exe in [('bounded_integer_system.cpp','systems'),('lift.cpp','signs')]:
            subprocess.run(['c++','-O3','-std=c++17',str(src/code),'-o',str(out/exe)],check=True)
        for pos,col,rawcount,orbitcount in CASES:
            oo=word_orbits(POSITIONS[pos],COLORS[col]);a,piv,free=reduced(oo)
            lines=[[len(piv),len(free)],*a]
            for orbit in oo:lines += [[len(orbit)],*orbit]
            lines += [piv,free]
            (out/'system').write_text(''.join(' '.join(map(str,row))+'\n' for row in lines))
            solutions=subprocess.run([str(out/'systems'),str(out/'system')],check=True,capture_output=True,text=True)
            raw=set(solutions.stdout.splitlines());assert len(raw)==rawcount
            maps=equivalent_permutations(oo);reps=0;nodes=0
            for profile in sorted(raw):
                if profile not in raw:continue
                orb={''.join(profile[i] for i in m) for m in maps}
                assert orb<=raw;raw-=orb;reps+=1
                rows=[r for i,t in enumerate(map(int,profile)) for _ in range(t) for r in oo[i]]
                assert len(rows)==60
                f=out/'rows.txt';f.write_text(''.join(' '.join(map(str,r))+'\n' for r in rows))
                r=subprocess.run([str(out/'signs'),str(f)],check=True,text=True,capture_output=True)
                result=r.stdout.splitlines()[-1];assert result.startswith('UNSAT nodes ')
                nodes+=int(result.split()[-1])
            assert reps==orbitcount
            print('positions',pos,'colors',col,'projected multisets',rawcount,
                  'signed searches',reps,'all UNSAT, nodes',nodes,flush=True)
if __name__=='__main__':main()
