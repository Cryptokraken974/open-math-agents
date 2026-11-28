"""Regenerate and verify the 2,269 transposition-invariant candidate profiles."""
from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import combinations
import sys,os,subprocess
from aux_incidence import M,rec,images,edges

def main():
    source=Path(__file__).resolve().parent
    inc=[(e,m) for e in edges for m in M if e in m]
    raw=set(rec((),(6,)*15,0));assert len(raw)==1034
    tlist=[];orbitsizes=[]
    while raw:
        t=min(raw);orbit=set(images(t));assert orbit<=raw
        raw-=orbit;tlist.append(t);orbitsizes.append(len(orbit))
    assert len(tlist)==22
    ntotal=ncases=nnodes=0
    with TemporaryDirectory() as prefix:
        out=Path(prefix)
        for code,exe in [('transposition_counts.cpp','counts'),('lift.cpp','lift')]:
            subprocess.run(['c++','-O3','-std=c++17',str(source/code),'-o',str(out/exe)],check=True)
        lines=[tuple(i for i,m in enumerate(M) if e in m) for e in edges]+tlist
        (out/'transdata').write_text(''.join(' '.join(map(str,x))+'\n' for x in lines))
        subprocess.run([str(out/'counts'),'transdata'],check=True,cwd=out,stdout=subprocess.DEVNULL)
        for j,s in enumerate(orbitsizes):
            ntotal+=s*len((out/f'traw{j}.txt').read_text().splitlines())
        assert ntotal==1520475
        subprocess.run([sys.executable,str(source/'transposition_classes.py')],check=True,cwd=out,
                       env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),stdout=subprocess.DEVNULL)
        cases=(out/'treps.txt').read_text().splitlines()
        assert len(cases)==2269
        for n,line in enumerate(cases):
            tno,size,p=line.split()
            rows=[]
            for count,(e,m) in zip(map(int,p),inc):
                other=[v for v in m if v!=e]
                for _ in range(count):
                    for x in range(2):
                        rows.append([0 if k in e else (1 if k in other[x] else 2) for k in range(6)])
            assert len(rows)==60
            f=out/'rows.txt';f.write_text(''.join(' '.join(map(str,r))+'\n' for r in rows))
            result=subprocess.run([str(out/'lift'),str(f)],check=True,capture_output=True,text=True)
            last=result.stdout.splitlines()[-1]
            assert last.startswith('UNSAT nodes ')
            nnodes+=int(last.split()[-1]);ncases+=1
            if (n+1)%100==0:print(n+1,'of',len(cases),'profiles excluded.',flush=True)
    print(ntotal,'projections,',ncases,'orbit representatives,',nnodes,'nodes. All ruled out.')
if __name__=='__main__':main()
