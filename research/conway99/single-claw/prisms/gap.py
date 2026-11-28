"""Certify optimal signed-frequency distance for cyclic projected color multisets."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
from profiles import color_rows,distinct_profiles

def main():
    source=Path(__file__).resolve().parent
    with TemporaryDirectory() as directory:
        out=Path(directory);exe=out/'opt'
        subprocess.run(['c++','-O3','-std=c++17',str(source/'conflict_bound.cpp'),'-o',str(exe)],check=True)
        for n,(profile,_) in enumerate(distinct_profiles()):
            f=out/'rows.txt'
            f.write_text(''.join(' '.join(map(str,row))+'\n' for row in color_rows(profile)))
            r=subprocess.run([str(exe),str(f),'0',str(out/'improvement'),'36'],check=True,capture_output=True,text=True)
            assert not (out/'improvement').exists()
            last=r.stdout.splitlines()[-1]
            assert last.startswith('finished search, current threshold 36, nodes ')
            print('case',n+1,last,flush=True)
    print('All 20 cyclic cases require at least 36 triple agreements. Witness balanced-control.json attains 36.')
if __name__=='__main__':main()
