import sys,os; sys.path[:0]=['.','scenes/s18']
from cpu18 import *
import val18,time
out=sys.argv[1]; ims=[]
S=C(.5); N=val18.setup(S)
import inspect
for cx in map(float,sys.argv[2].split(',')):
    t0=time.time(); S.F[:]=0; S.T=1.; val18.draw(N,1.,val18.acts(N) if hasattr(val18,'acts') else dict(stage=lambda n,tt:val18.zonec.house(n,tt)),cx); ims.append((np.clip(S.F,0,1)*255).astype(np.uint8)); print(cx,round(time.time()-t0,1))
h=[np.hstack(ims[i:i+2]) if len(ims[i:i+2])==2 else np.hstack([ims[i],ims[i]*0]) for i in range(0,len(ims),2)]
Image.fromarray(np.vstack(h)).save(out,quality=90)
