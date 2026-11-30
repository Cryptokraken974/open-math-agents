import json
from pathlib import Path
rows=json.loads(Path('low53.json').read_text())
s=['import InverseStep','open LowCertificate A380415Certificate HorizonCollision OMA.S_oeis_a380415','namespace A380415Low','set_option maxRecDepth 30000','set_option maxHeartbeats 0']
for i,row in enumerate(rows):
    s.append(f'def s{i} : List Nat := {row}')
    if not i:continue
    s.append(f'theorem ok{i} : test {i-1} s{i-1} s{i} = true := by decide +kernel')
    proof='backList ok1 ev h' if i==1 else f'stepList (by decide) ok{i} close{i-1} ev h'
    s.append(f'theorem close{i} (v : Nat) (ev : Even v) (h : run {i} v ∈ s0) : v ∈ s{i} := {proof}')
s.append("""theorem classification (n : Nat) (hn : 1 ≤ n) (hsmall : a n ≤ 53) :
    a n ∈ ([1,2,6,12,18,20,22,36,42,48] : List Nat) := by
  have hbad : a n ∉ s0 := by
    intro h
    by_cases short : n < 17
    · have orig := (OMA.solution n hn (by omega)).1
      simp [s0] at h
      simp at orig
      omega
    · have e := close17 (tail 17 n) (tailEven 17 n (by decide))
          (by rwa [← cutRun 17 n (by omega)])
      simpa [s17] using e
  have all : (List.range 54).all (fun v =>
      ([1,2,6,12,18,20,22,36,42,48] : List Nat).contains v || s0.contains v) = true := by decide
  have r := List.all_eq_true.mp all (a n) (List.mem_range.mpr (by omega))
  simpa only [Bool.or_eq_true,List.contains_iff_mem,or_iff_left hbad] using r
end A380415Low""")
Path('Low53.lean').write_text('\n'.join(s)+'\n')
