"""From collision100k.csv, extract and validate the fixed sixteen-layer cut."""
import csv
from pathlib import Path
limit=100000
with Path('collision100k.csv').open() as src:
    parents={n:(m,b) for n,m,b in (map(int,row) for row in csv.reader(src))}
with Path('fixed16.csv').open('w') as dst:
    for n in range(321,limit+1):
        m,b=parents[n]
        if n>=400:
            while m-b>16:
                m,b=parents[m]
            # Move both already-equal states outward to cut m-16.
            assert m-16<=b
            b=m-16
            assert 2*b>=n and 320<=m<n and m==b+16
        dst.write(f'{n},{m},{b}\n')
