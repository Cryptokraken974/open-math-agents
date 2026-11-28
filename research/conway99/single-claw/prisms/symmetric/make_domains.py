import json,sys
from itertools import combinations,permutations
from pathlib import Path
import word
from profiles import all_types
from functools import lru_cache
k=int(sys.argv[1]); profiles=all_types()[1]
profile=profiles[k][0]
patterns=[(q,c) for q,count in enumerate(profile) for rep in range(count) for c in permutations(range(3))]
word.words=[[next(c[i] for i,e in enumerate(word.M[q]) if j in e) for j in range(6)] for q,c in patterns]
groups=[word.block(i,c) for i in range(6) for c in range(3)]
word.G=groups
def mask(ids):return sum(1<<i for i in ids)
g=list(map(mask,groups))
sets=[word.candidates(i) for i in range(18)]
print(k,'options',list(map(len,sets)),flush=True)
Path('p%d.json'%k).write_text(json.dumps({'rows':word.words,'sets':sets}))
