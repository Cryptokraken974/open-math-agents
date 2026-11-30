"""Generate literal layer images and independent small reduction obligations."""
from pathlib import Path
from ratio_cover import phi

def generate(lo,hi,end):
    step=32
    values=[0]
    modules=[]
    for start in range(0,hi-end,step):
        dstop=min(start+step,hi-end)
        name=f'Shared{lo}d{dstop}'
        body=[f'import {modules[-1] if modules else "SharedCore"}','open HorizonCollision A380415Certificate','namespace A380415Shared','set_option maxHeartbeats 0','set_option maxRecDepth 30000']
        for d in range(start+1,dstop+1):
            k=hi-d
            values=list(dict.fromkeys(phi(2*k+1+v) for v in values))
            if lo<=k:values.insert(0,0)
            name_pre=f'im{lo}_{d-1}'
            prev=name_pre if d>1 else 'active'
            body += [f'theorem im{lo}_{d} : active {lo} {hi} {d} = {values} := by',f'  rw [active, {prev}] <;> decide +kernel']
        modules.append(name)
        Path(name+'.lean').write_text('\n'.join(body+['end A380415Shared','']))
    return modules
if __name__=='__main__':
    print('\n'.join(generate(400,800,31)))
