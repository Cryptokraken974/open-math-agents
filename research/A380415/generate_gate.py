"""Generate reverse inclusions for the eleven-layer gate, discarding 120 at cut 11."""
from pathlib import Path
from math import isqrt
from functools import cache
@cache
def preimages(t,lo=3):
    if t==1:return (1,)
    if t<1:return ()
    out=[]
    for d in sorted({a for i in range(1,isqrt(t)+1) if t%i==0 for a in (i,t//i)}):
        p=d+1
        if p<lo or any(p%i==0 for i in range(2,isqrt(p)+1)):continue
        pp=p
        r=t//d
        while True:
            out.extend(pp*y for y in preimages(r,p+1))
            if r%p:break
            pp*=p
            r//=p
    return tuple(out)
def generate():
    lines=['import InverseStep','import SharedCut','open LowCertificate A380415Certificate HorizonCollision OMA.S_oeis_a380415','namespace Gate415','set_option maxHeartbeats 0','set_option maxRecDepth 40000','def row0 : List Nat := [20]']
    S={20}
    for i in range(1,22):
        pre='bad11' if i==12 else f'row{i-1}'
        S={x-(2*i-1) for t in S for x in preimages(t) if x>=2*i-1}
        lines.extend([f'def row{i} : List Nat := {sorted(S)}',f'theorem check{i} : test {i-1} {pre} row{i}=true := by decide +kernel'])
        if i==11:
            S.remove(120)
            lines.extend([f'def bad11 : List Nat := {sorted(S)}','theorem split11 (v : Nat) (hv : v ∈ row11) (bad : v≠120) : v ∈ bad11 := by','  simp [row11] at hv','  simp [bad11]','  omega'])
    assert S==set()
    lines.extend(['theorem gateLong (n : Nat) (hn : 21≤n) (h : a n=20) : tail 11 n=120 := by','  by_contra avoid','  have c0 : tail 0 n ∈ row0 := by','    have a0 := cutRun 0 n (by omega)','    change a n=tail 0 n at a0','    simp [row0,←a0,h]'])
    for i in range(1,22):
        pre='bad' if i==12 else f'c{i-1}'
        lines.extend([f'  have c{i} := backList check{i} (tailEven {i} n (by decide)) (by',f'    rw [←phiFast,←A380415Shared.step (k:={i-1}) (n:=n) (by omega)]',f'    exact {pre})'])
        if i==11:lines.append('  have bad := split11 _ c11 avoid')
    lines.extend(['  exact List.not_mem_nil c21','end Gate415'])
    Path('GateCore.lean').write_text('\n'.join(lines)+'\n')
if __name__=='__main__':generate()
