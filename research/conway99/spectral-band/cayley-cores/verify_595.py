from itertools import combinations
from pathlib import Path
from zipfile import ZipFile
import json
here=Path(__file__).resolve().parent
n=98
with ZipFile(here/'group_tables.zip') as z:t=z.read('98-3.bin')
s=[4,49,7,96,23,86,26,37,38,51,11,41]
g=[{t[n*x+y] for y in s} for x in range(n)]
sl=[{j for j in range(n) if i!=j and len(g[i]&g[j])+int(j in g[i])<2} for i in range(n)]
def f(arr,chosen):
 if len(chosen)==7:
  if all(len(chosen&g[x])<=2-(x in chosen) for x in range(n)):return chosen
 for i,x in enumerate(arr):
  if len(chosen)+len(arr)-i<7:break
  result=f([y for y in arr[i+1:] if y in sl[x]],chosen|{x})
  if result:return result
print('search')
chosen=f(sorted(sl[0]),{0});print(chosen)
if chosen:
 g.append(chosen)
 for x in chosen:g[x].add(98)
 edge=[(i,j) for i,j in combinations(range(99),2) if j in g[i]]
 assert len(edge)==595 and all(len(g[i]&g[j])+int(j in g[i])<=2 for i,j in combinations(range(99),2))
 assert edge==[tuple(p) for p in json.loads((here/'packing-595.json').read_text())]
 print('verified 595-edge equality witness')
