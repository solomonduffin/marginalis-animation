"""scene.py on the CPU stage: errors and layout only. cpus.py OUT.jpg t[,t..] [k]"""
import sys,os; sys.path[:0]=['.','scenes/s18']
from cpu18 import *
import time,traceback,pagecast; pagecast._ribbons=ribbons
OUTS=lambda S,t,x,y,size,**k:S.points([[x,y]],size*2.2,(.5,.3,.9,1)); pagecast.outsider=OUTS
S=C(float(sys.argv[3]) if len(sys.argv)>3 else .5); S.mesh=lambda *a,**k:None if not hasattr(c2.CStage,'mesh') else c2.CStage.mesh(S,*a,**k)
X=None
X=pagecast._load('s18scene','scenes/s18/scene.py'); X.outsider=OUTS; X.MG.outsider=OUTS; X.s17.silk=lambda *a:None; X.s17.World.fibres=X.s17.World.dust=lambda *a,**k:None; t0=time.time(); X.setup(S); print('setup',round(time.time()-t0,1)); ims=[]
sh=S.shader
def shader(src,u=None,**k):
    if src is X.SKIN: S.F[:]=(.90,.85,.74)
S.shader=shader; import types; X.MG.hole=lambda *a,**k:None; X.MG.rays=lambda *a,**k:None; X.MG._ribbons=ribbons; X.valley=lambda S,t,p,c,pv,poet=None:(X.pagecam(S,c),S.sprite('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/v2560.png',0,0,w=1920))
for t in map(float,sys.argv[2].split(',')):
    S.F[:]=(.10,.07,.05); S.T=t; t0=time.time()
    try: X.draw(S,t)
    except Exception: traceback.print_exc(limit=6)
    ims.append((np.clip(S.F,0,1)*255).astype(np.uint8)); print(t,round(time.time()-t0,1))
n=len(ims); c=1 if n==1 else 2 if n<5 else 3 if n<13 else 6; ims+= [ims[0]*0]*(-n%c); Image.fromarray(np.vstack([np.hstack(ims[i:i+c]) for i in range(0,len(ims),c)])).save(sys.argv[1],quality=90)
