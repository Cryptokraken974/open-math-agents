"""Split generated certificates so the Lean kernel releases memory between batches."""
from pathlib import Path
import re
lines=Path('ImageSuffix.lean').read_text().splitlines()
depth=int(re.search(r'terminal(\d+)',lines[-2])[1])
ends=sorted({min(i,depth) for i in [100,200,275,310,330,340,345,349,354,358,362,365,368,370,371,372,373,374]})
start=0
previous='ImageCore'
stages=[]
for end in ends:
    module=f'LayerTo{end}'
    body=[f'import {previous}', 'open A380415Certificate','namespace A380415Image','set_option maxRecDepth 20000','set_option maxHeartbeats 0']
    for line in lines:
        m=re.match(r'(?:def s|theorem step|theorem terminal)(\d+)\b',line)
        if m and start<=int(m[1])<=end:body.append(line)
    Path(module+'.lean').write_text('\n'.join(body+['end A380415Image'])+'\n')
    previous=module;start=end+1; stages.append(module)
Path('image-modules.txt').write_text('\n'.join(stages)+'\n')
