"""Generate a Lean certificate for the last part of the A380415 interval image."""
from pathlib import Path
from array import array
from math import isqrt
bound = 2160000
tot = array('I',range(bound+1))
for p in range(2,bound+1):
    if tot[p]==p:
        for n in range(p,bound+1,p):
            tot[n] -= tot[n]//p
states=range(2000001)
levels={}
for k in range(400,0,-1):
    states=sorted({tot[s+2*k-1] for s in states})
    levels[k-1]=states
assert states==[20]
# Use checked inclusion on sorted lists. Definition below scans only until hitting the key.
def generate(top,lo=0):
    out=['import ImageCore','open A380415Certificate','namespace A380415Image','set_option maxRecDepth 200000','set_option maxHeartbeats 0']
    for k in range(lo,top+1):
        out.append('def s%d : List Nat := %s'%(k,str(levels[k])))
        if k:
            out.append('theorem step%d : links %d s%d s%d = true := by decide +kernel'%(k,k-1,k,k-1))
    out.append('theorem terminal0 (v : Nat) (hv : v ∈ s0) : run 0 v = 20 := by simpa [s0,run] using hv')
    for k in range(1,top+1):
        out.append('theorem terminal%d (v : Nat) (hv : v ∈ s%d) : run %d v = 20 := terminal%d _ (covers step%d hv)'%(k,k,k,k-1,k))
    out+=['end A380415Image']
    Path('ImageSuffix.lean').write_text('\n'.join(out)+'\n')
generate(374)
print({k:len(levels[k]) for k in (374,370,350,31,0)})
