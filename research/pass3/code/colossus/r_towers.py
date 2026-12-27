"""still: go.sh towers OUT W H SS 9      the turning: go.sh towers DIR W H SS frames:a-b"""
import sys,cv2,numpy as np,time
sys.path[:0]=['out/check/colossus','.']
from etch import *; from r_stave import ballpic
import os
from r_stave2 import W0
out,W,H,SS=sys.argv[1],*map(int,sys.argv[2:5]); m=sys.argv[5]
el,yaw=np.radians(52),np.radians(37); f=-np.array((np.sin(yaw)*np.cos(el),np.sin(el),np.cos(yaw)*np.cos(el))); BR=11.; ball=np.array((0,-(6*32+26.)+BR,0.)); r=norm(np.cross(f,(0,1,0))); u=np.cross(r,f); aim=np.array((0,-190.,0))
la=norm(-r*.75+np.array((0,1.05,0))+u*.2)
def ease(x): x=min(max(x,0),1); return x*x*x*(x*(6*x-15)+10)
def state(t):
    """6 s: a breath, half a turn, a breath. The centre of the turn is the world itself"""
    a=np.pi*ease((t-.7)/4.3); O=215.-28*np.sin(a)*0+0; rr=r*np.cos(a)+u*np.sin(a); uu=u*np.cos(a)-r*np.sin(a); O=mix_(215.,190.,ease(t/6)); pos=ball-f*900
    # the world drifts from a little under the middle to a little over it
    y=mix_(-.12,.20,ease((t-.7)/4.3)); pos=pos-uu*y*O; return dict(pos=pos,f=f,r=rr,u=uu,ortho=O),a
def mix_(a,b,x): return a+(b-a)*x
E=Etch('towers',W,H,SS); E.tex('ball',W0+'world.png',1)
def shot(t):
    cam,a=state(t); return finish(E.frame(cam,ink=dict(INKW=1.2*W/1920+.25,FARD=1e5,TMAXI=9e3,INK=(.05,.04,.08),SOFT=0.,DJ=5.,FDI=0.,EI=0.),BALL=ball,BR=BR,BROT=0.,LA=la,LB=la,SW=9.,SA=0.))
if m.startswith('frames:'):
    a,b=map(int,m[7:].split('-')); os.makedirs(out,exist_ok=True); L=[i for i in range(a,b) if not os.path.exists(f'{out}/{i:04d}.png')]; t0=time.time()
    for i in L: save(f'{out}/_t.png',shot(i/24)); os.replace(f'{out}/_t.png',f'{out}/{i:04d}.png')
    print('frames',len(L),'per frame',round((time.time()-t0)/max(len(L),1),2))
else:
    ims=[shot(float(x)) for x in m.split(',')]; save(out,ims[0] if len(ims)==1 else np.hstack(ims))
