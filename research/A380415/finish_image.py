"""Generate batched certificates for the three densest outer transition tables."""
from pathlib import Path
from ast import literal_eval
import re
states={int(m[1]):literal_eval(m[2]) for m in re.finditer(r'^def s(\d+) : List Nat := (\[.*\])$',Path('ImageSuffix.lean').read_text(),re.M)}
def tree(items):
    if not items:return '.leaf'
    j=len(items)//2
    return f'(.node {items[j]} {tree(items[:j])} {tree(items[j+1:])})'
for k in (372,373,374):
    p=k-1; prefix=[f'import LayerTo{p}','import SearchTree','open A380415Certificate','namespace A380415Image','set_option maxHeartbeats 0','set_option maxRecDepth 30000']
    prefix += [f'def tr{k} : Tree := {tree(states[p])}',f'theorem vals{k} : tr{k}.values = s{p} := by decide +kernel']
    names=[]
    for ix in range(0,len(states[k]),16):
        b=ix//16;name=f'l{k}_{b}';names.append(name)
        prefix += [f'def {name} : List Nat := {states[k][ix:ix+16]}',f'theorem c{name} : chunk {p} tr{k} {name} = true := by decide +kernel']
    # Explicit right association matches the proof.
    prefix += [f'def s{k} : List Nat := '+' ++ '.join(names),f'theorem checked{k} : chunk {p} tr{k} s{k} = true := by']
    for name in names[:-1]:prefix += [f'  apply chunk_append c{name}']
    prefix += ['  exact c'+names[-1],f'theorem terminal{k} (v : Nat) (h : v∈s{k}) : run {k} v = 20 := by',f'  apply terminal{p}',f'  rw [← vals{k}]',f'  exact chunk_cover checked{k} h','end A380415Image']
    Path(f'LayerTo{k}.lean').write_text('\n'.join(prefix)+'\n')
