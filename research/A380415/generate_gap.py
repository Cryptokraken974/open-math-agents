from pathlib import Path
from generate_gate import preimages

def generate(b,x,cap):
    name=f'Gap{b}'
    S=set(range(0,cap+1))-{x}
    lines=['import InverseStep','import SharedCut','open LowCertificate A380415Certificate HorizonCollision OMA.S_oeis_a380415','namespace '+name,'set_option maxHeartbeats 0','set_option maxRecDepth 40000',f'def row{b} : List Nat := {sorted(S)}']
    i=b
    while S:
        i+=1
        S={t-2*i+1 for s in S for t in preimages(s) if t>=2*i-1}
        lines.extend([f'def row{i} : List Nat := {sorted(S)}',f'theorem ok{i} : test {i-1} row{i-1} row{i}=true := by decide +kernel'])
    assert i==23
    lines.extend([f'theorem gap (n : Nat) (hn : {i}≤n) : tail {b} n={x} ∨ {cap}<tail {b} n := by',
       '  by_contra fail',f'  have low : tail {b} n < {cap+1} := by omega',f'  have ne : tail {b} n ≠ {x} := by omega',f'  let v := tail {b} n',
       f'  have incl : (List.range {cap+1}).all (fun t => (t == {x}) || row{b}.contains t)=true := by decide',
       f'  have c{b} : tail {b} n ∈ row{b} := by',
       '    have h := List.all_eq_true.mp incl _ (List.mem_range.mpr low)',
       '    simpa [List.contains_iff_mem,ne] using h'])
    for j in range(b+1,i+1):
        lines.extend([f'  have c{j} := backList ok{j} (tailEven {j} n (by decide)) (by',
                  f'    rw [←phiFast,←A380415Shared.step (k:={j-1}) (n:=n) (by omega)]',
                  f'    exact c{j-1})'])
    lines.extend([f'  exact List.not_mem_nil c{i}','end '+name])
    Path(name+'.lean').write_text('\n'.join(lines)+'\n')
if __name__=='__main__':
    generate(3,32,39)
    generate(9,72,77)
