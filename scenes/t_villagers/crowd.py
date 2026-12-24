"""Many small citizens, cheap: every person is ONE sprite. Poses are cut together once on the CPU from the real rigs (8 poses a second look) and kept.
    import sys; sys.path.insert(0,'scenes/t_villagers'); from crowd import Crowd,CITIZENS
    setup: S.crowd=Crowd(S,CITIZENS,seed=5)
    draw:  S.crowd.draw([(x,groundY,height,action,face,flip,delay), ...],t)      # optional 8th item: dict(who='vil_yellow',order=True,rate=1.2,tint=(..))
actions: stand walk march kneel cheer point tremble look_up. face: calm happy shock scared blink sad angry order gold, or None.
delay: the time (same clock as t) at which the action and the face begin; before it the person stands calm. delay=x*.001 makes a wave.
Nobody is in unison (own phase, own speed), except march: same delay = same step. Give unison=True to put everybody in step.
Walkers: you move x; feet hold the ground at about Crowd.speed(height) px a second to the right (flip: to the left)."""
import os,sys,math,json; import numpy as np,cv2; from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit.puppet import Puppet; from kit.motion import step
from moves import KNEEL,VWALK,MARCH,CHEER,POINT,TREMBLE,LOOKUP,IDLE
CITIZENS=['vil_green','vil_redlady','vil_yellow','vil_pointer','vil_orange','vil_overseer','vil_redhood','vil_pilgrim','vil_pinkrobe','vil_astronomer']; TOWN=CITIZENS+['vil_bluelady','vil_rosegown']   # TOWN: with the two dyed gowns, best for crowds
WORKERS=['wrk_hod','wrk_mason','wrk_crank']; GUARDS=['sol_red','sol_green']
class _D: tex=staticmethod(lambda *a:None)
def _h(*k):
    v=2166136261
    for c in repr(k).encode(): v=((v^c)*16777619)&0xffffffff
    v^=v>>15; v=(v*2246822519)&0xffffffff; v^=v>>13; return v/4294967296.
class Crowd:
    def __init__(self,S,names=CITIZENS,seed=0):
        self.S=S; self.names=list(names); self.seed=seed; self.P={}; self.px={}; self.tx={}; self.order_={}
    def rig(self,n):
        if n not in self.P: self.P[n]=Puppet(_D,'assets/cut/cast/'+n)
        return self.P[n]
    def who(self,i):
        """person i of the list: shuffled rounds of the names, never the same one twice running"""
        k=len(self.names); r,j=divmod(i,k); o=sorted(range(k),key=lambda q:_h(self.seed,r,q))
        if r and k>1 and o[0]==sorted(range(k),key=lambda q:_h(self.seed,r-1,q))[-1]: o=o[1:]+o[:1]
        return self.names[o[j]]
    @staticmethod
    def speed(height,rate=1.25): return .60*height*rate
    def _part(self,n,f,H):
        k=(n,f,H)
        if k not in self.px:
            p=self.P[n]; s=min(1,H/p.h*1.6); a=np.asarray(Image.open(os.path.join(p.dir,f)).convert('RGBA')).astype(np.float32); a[...,:3]*=a[...,3:]/255
            if s<1: a=cv2.resize(a,(max(1,round(a.shape[1]*s)),max(1,round(a.shape[0]*s))),interpolation=cv2.INTER_AREA)
            self.px[k]=(a,s)
        return self.px[k]
    def pose(self,p,a,i,H):
        """pose number i of an action, for a figure H high"""
        c=2*math.pi/8
        if a=='walk': return VWALK(p,0,H,ph=i*c)
        if a=='march': return {**p.rig.get('side',{}),**MARCH(p,0,H,ph=(i+.01)/8)}
        if a=='kneel': return {**KNEEL(p,H,(0,.3,.75,1.06,1)[min(i,4)]),'head':(0,4,10,8,6)[min(i,4)]} if i<5 else {**KNEEL(p,H),'head':(6,9,7,4)[i%4],'torso':(0,2,1,-1)[i%4]}
        if a=='cheer': return CHEER(p,0,H,ph=i*c)
        if a=='point': return POINT(p,0,ph=i*c)
        if a=='tremble': return TREMBLE(p,i/8)
        if a=='look_up': return LOOKUP(p,0,ph=i*c)
        return IDLE(p,0,ph=i*c)
    def bake(self,n,a,i,face,order,H):
        k=(n,a,i,face,order,H)
        if k in self.tx: return self.tx[k]
        p=self.rig(n); X,Y=int(H*1.0),int(H*1.42); M=p.solve(X,Y,H,self.pose(p,a,i,H),jitter=0); C=np.zeros((int(H*1.62),int(H*2.2),4),np.float32); hid=set(p.rig.get('hides',{}).get('order',())) if order else set()
        for m in sorted(p.parts,key=lambda m:p.parts[m].get('z',0)):
            q=p.parts[m]
            if m in hid or (q.get('grp') and not(order and q['grp']=='order')): continue
            b,s=self._part(n,q.get('faces',{}).get(face,q['img']),H); m2=(M[m]@np.diag([1/s,1/s,1]))[:2]; c=m2@np.array([[0,b.shape[1],0,b.shape[1]],[0,0,b.shape[0],b.shape[0]],[1,1,1,1.]]); x0,y0=np.maximum(np.floor(c.min(1)).astype(int)-1,0); x1,y1=np.minimum(np.ceil(c.max(1)).astype(int)+2,(C.shape[1],C.shape[0]))
            if x1<=x0 or y1<=y0: continue
            m2=m2-[[0,0,x0],[0,0,y0]]; w=cv2.warpAffine(b,m2,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_LINEAR); R=C[y0:y1,x0:x1]; R*=1-w[...,3:]*(1/255.); R+=w
        ys,xs=np.where(C[...,3]>2); y0,y1,x0,x1=max(ys.min()-3,0),ys.max()+4,max(xs.min()-3,0),xs.max()+4; C=C[y0:y1,x0:x1]; al=np.maximum(C[...,3:],1e-3); C=np.dstack([np.clip(C[...,:3]*255/al,0,255),C[...,3]]).astype(np.uint8)
        self.tx[k]=(self.S.tex(C.copy(),key=('crowd',)+k),X-x0,Y-y0); return self.tx[k]
    def warm(self,height,actions=('stand','walk'),faces=(None,),order=False):
        """optional, in setup: cut all poses beforehand (about 10 to 20 ms each) so that no frame has to wait"""
        need=height*getattr(self.S,'ss',1)*1.25; H=next((b for b in(140,220,340,520,800) if b>=need),1100); [self.bake(n,a,j,f,order,H) for n in self.names for a in actions for f in faces for j in range(9 if a=='kneel' else 2 if a=='tremble' else 8)]
    def frame(self,i,n,a,t,delay,rate=1.,unison=False):
        """which baked pose person i shows at time t"""
        k=int(math.floor(step(t)*8+1e-3)); k0=int(math.floor((delay or 0)*8+1e-3)); r=lambda *q:_h(self.seed,i,*q); ph=0 if unison else r('ph'); sp=rate*(1 if unison else .85+.3*r('sp'))
        if a!='stand' and delay and k<k0: return 'stand',int((k/8*.35*sp+ph)*8)%8,False
        if a=='walk': return a,int(math.floor((k/8*1.25*sp+ph)*8))%8,True
        if a=='march': return a,int((k-k0)*rate*1.5)%8,True
        if a=='kneel': j=k-k0; return (a,j,True) if j<5 else (a,5+int((k/8*.3*sp+ph)*4)%4 if not unison else 4,True)
        if a=='cheer': return a,int(math.floor((k/8*1.6*sp+ph)*8))%8,True
        if a=='tremble': return a,(k+(0 if unison else int(r('ph')*2)))%2,True
        return a,int(math.floor((k/8*(.4 if a=='point' else .3)*sp+ph)*8))%8,True
    def draw(self,people,t,sort=True,unison=False,shadow=.34,rim=.25,order=False,**fx):
        """people: list of (x,groundY,height,action,face,flip,delay[,dict]). order=True puts the hat of Order on everybody. sort: far (small groundY) first"""
        ss=getattr(self.S,'ss',1); idx=range(len(people)); idx=sorted(idx,key=lambda i:people[i][1]) if sort else idx
        for i in idx:
            q=tuple(people[i]); x,y,h,a,face,flip,delay=q[:7]; o=q[7] if len(q)>7 and q[7] else {}; n=o.get('who') or self.who(i); a,j,on=self.frame(o.get('id',i),n,a or 'stand',t,delay or 0,o.get('rate',1.),unison)
            need=h*ss*1.25; H=next((b for b in(140,220,340,520,800) if b>=need),1100); T,ax,ay=self.bake(n,a,j,face if on or not delay else 'calm',bool(o.get('order',order)),H); s=h/H; f=-1 if flip else 1; b=1+.05*(_h(self.seed,i,'b')-.5)*2; tn=o.get('tint',(1,1,1))
            self.S.sprite_m(T,np.array([[s*f,0,x-s*f*ax],[0,s,y-s*ay],[0,0,1.]]),**{**dict(shadow=shadow,rim=rim,shadow_off=(h*.018,h*.03),shadow_blur=max(2,h*.035),tint=(tn[0]*b,tn[1]*b,tn[2]*b)),**fx})
