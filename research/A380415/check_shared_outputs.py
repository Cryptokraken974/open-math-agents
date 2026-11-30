"""Compare the two independent programs' deepest-cut and state certificates."""
from pathlib import Path
def triples(file, header=False):
    rows=Path(file).read_text().splitlines()[int(header):]
    return [tuple(map(int,r.split()[:3])) for r in rows]
def main():
    left=triples('dyadic-merge.log')
    right=triples('shared-tree.log',header=True)
    assert left==right
    assert [row[0] for row in left]==[400*2**j for j in range(10)]
    print('Verified 10 complete overlapping bands, 400 <= n <= 409600')
if __name__=='__main__':main()
