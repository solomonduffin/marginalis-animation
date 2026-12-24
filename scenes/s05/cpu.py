"""Layout check without the GPU: a small CPU stand-in for kit.engine.Stage. python scenes/s05/cpu.py 1.0,4.5 [scale] -> scratch jpg. Colours are close, not equal."""
import os,sys,math,contextlib; import numpy as np,cv2
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,R); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); os.chdir(R); cv2.setNumThreads(4)
import skia
F=1600.; OUT='C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s05w/'
class Tex:
    def __init__(s,a): s.lv=[a]; s.size=(a.shape[1],a.shape[0])
    def level(s,k):
        i=0
        while k<.6 and min(s.lv[i].shape[:2])>4:
            if i+1>=len(s.lv): a=s.lv[i]; s.lv.append(cv2.resize(a,(max(1,a.shape[1]//2),max(1,a.shape[0]//2)),interpolation=cv2.INTER_AREA))
            i+=1; k*=2
        return s.lv[i]
    def build_mipmaps(s): pass
class Stage:
    def __init__(s,k=.5): s.ss=k; s.w,s.h=1920,1080; s.RW,s.RH=int(1920*k),int(1080*k); s._t={}; s.stack=[]; s.reset(); s.cv=np.zeros((s.RH,s.RW,4),np.float32)
    def reset(s): s.post=dict(expo=1.,sat=1.,contrast=1.,fade=0.,fcol=(0,0,0),gain=(1,1,1),lift=(0,0,0),bloom=.5,vig=.35); s.cam=[0,0,0,1.,0]; s.shake=(0,0); s.sun=(1.,.6); s.light=(0,0); s.T=0
    def begin(s,t): s.reset(); s.T=t; s.cv=np.zeros((s.RH,s.RW,4),np.float32); s.cv[...,3]=1
    def camera(s,x=0,y=0,z=0,zoom=1,rot=0): s.cam=[x,y,z,zoom,rot]
    def cammat(self,z=0,screen=False):
        s=self.ss
        if screen: return np.array([[s,0,self.RW/2],[0,s,self.RH/2],[0,0,1.]])
        cx,cy,cz,zm,r=self.cam; f0=F/(F+z); d=F+z-cz
        if d<=60: return None
        f=F/d; a=math.radians(r); co,si=math.cos(a)*zm*s,math.sin(a)*zm*s
        return np.array([[co,-si,self.RW/2+self.shake[0]*s],[si,co,self.RH/2+self.shake[1]*s],[0,0,1.]])@np.array([[f/f0,0,-cx*f],[0,f/f0,-cy*f],[0,0,1.]])
    def project(s,x,y,z=0): v=s.cammat(z)@np.array([x,y,1.]); return (v[0]-s.RW/2)/s.ss,(v[1]-s.RH/2)/s.ss
    def tex(s,img,key=None):
        if isinstance(img,Tex): return img
        if isinstance(img,str):
            p=img if os.path.isabs(img) else os.path.join(R,img); k=os.path.normpath(p)
            if k in s._t: return s._t[k]
            a=cv2.imread(p,cv2.IMREAD_UNCHANGED); assert a is not None,p
            if a.shape[2]==3: a=np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
            a=a[...,[2,1,0,3]]
        else:
            k=key or id(img)
            if k in s._t: return s._t[k]
            a=np.asarray(img)
        f=a.astype(np.float32)/255; f[...,:3]*=f[...,3:]; s._t[k]=Tex(f); return s._t[k]
    def sprite(self,img,x=0,y=0,scale=None,w=None,h=None,rot=0,anchor=(.5,.5),flip=False,z=0,sx=1,sy=1,**fx):
        t=self.tex(img); tw,th=t.size; s=scale if scale is not None else (w/tw if w else (h/th if h else 1.)); r=math.radians(rot); c,q=math.cos(r),math.sin(r); a=s*sx*(-1 if flip else 1); b=s*sy; ax,ay=anchor[0]*tw,anchor[1]*th
        self.sprite_m(t,np.array([[c*a,-q*b,x-(c*a*ax-q*b*ay)],[q*a,c*b,y-(q*a*ax+c*b*ay)],[0,0,1.]]),z=z,**fx)
    def sprite_m(s,img,M,z=0,opacity=1.,tint=(1,1,1),add=(0,0,0),sat=1.,bright=1.,contrast=1.,gild=0.,glint=0.,shadow=0.,shadow_off=(5,9),shadow_blur=10,emit=0.,flat=0.,flatcol=(0,0,0),blend='over',crop=(0,0,1,1),mask=None,screen=False,rim=0.,**kw):
        if opacity<=0: return
        t=s.tex(img); C=s.cammat(z,screen)
        if C is None: return
        A=C@M; tw,th=t.size; sc=math.sqrt(abs(np.linalg.det(A[:2,:2])))
        if sc<1e-6: return
        L=t.level(sc); lh,lw=L.shape[:2]; c=(A@np.array([[crop[0]*tw,crop[2]*tw,crop[0]*tw,crop[2]*tw],[crop[1]*th,crop[1]*th,crop[3]*th,crop[3]*th],[1,1,1,1.]]))[:2]; m=14 if shadow else 1
        x0,y0=np.maximum(np.floor(c.min(1)).astype(int)-m,0); x1,y1=np.minimum(np.ceil(c.max(1)).astype(int)+m,(s.RW,s.RH))
        if x1<=x0 or y1<=y0: return
        if tuple(crop)!=(0,0,1,1): L=L.copy(); q=np.zeros(L.shape[:2],bool); q[int(crop[1]*lh):int(crop[3]*lh+.5),int(crop[0]*lw):int(crop[2]*lw+.5)]=1; L[~q]=0
        W=np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]])@A@np.diag([tw/lw,th/lh,1]); p=cv2.warpAffine(L,W[:2],(int(x1-x0),int(y1-y0)),flags=cv2.INTER_LINEAR); D=s.cv[y0:y1,x0:x1]
        if shadow>0:
            a=cv2.GaussianBlur(np.roll(p[...,3],(round(shadow_off[1]*s.ss),round(shadow_off[0]*s.ss)),(0,1)),(0,0),max(.6,shadow_blur*s.ss*.5))*shadow*opacity; D*=1-a[...,None]; D[...,3]+=a
        a=p[...,3:]; r=p[...,:3]/np.maximum(a,1e-3); l=(r@np.array([.299,.587,.114],np.float32))[...,None]; r=l+(r-l)*sat; r=(r-.5)*contrast+.5; r=np.maximum(r,0)*bright*np.array(tint,np.float32); r=r+(np.array(flatcol,np.float32)-r)*flat
        if gild>0:
            q=np.clip(l*1.12,0,1)**.72; ss=lambda a,b:(lambda u:u*u*(3-2*u))(np.clip((q-a)/(b-a),0,1)); G=np.array([.13,.055,.01],np.float32)+(np.array([.78,.5,.11],np.float32)-np.array([.13,.055,.01],np.float32))*ss(.12,.66); G=G+(np.array([1,.86,.5],np.float32)-G)*ss(.62,1.)*.85; r=r+(G-r)*gild
        r=(r+np.array(add,np.float32))*(1+emit); a=a*opacity
        if mask is not None: a=a*mask.lv[0][y0:y1,x0:x1,3:]
        s._bl(D,r*a,a,blend)
    @staticmethod
    def _bl(D,c,a,blend):
        if blend=='over': D[...,:3]=c+D[...,:3]*(1-a); D[...,3:]=a+D[...,3:]*(1-a)
        elif blend=='add': D[...,:3]+=c
        elif blend=='screen': D[...,:3]=c+D[...,:3]*(1-np.clip(c,0,1))
        else: D[...,:3]=D[...,:3]*(c+1-a)
    def points(s,xy,size,color=(1,1,1,1),rot=0,img=None,z=0,blend='over',screen=False):
        xy=np.asarray(xy,float).reshape(-1,2); n=len(xy); C=s.cammat(z,screen)
        if C is None or not n: return
        sz=np.asarray(size,float); sz=np.broadcast_to(sz.reshape(-1,1) if sz.ndim==1 else sz,(n,2)); col=np.broadcast_to(np.asarray(color,float),(n,4)); ro=np.broadcast_to(np.asarray(rot,float),(n,))
        if 'dot' not in s._t: g=np.stack(np.meshgrid(np.linspace(-1,1,64),np.linspace(-1,1,64)),-1); d=np.linalg.norm(g,axis=-1); a=np.exp(-d*d*4)*np.clip((1-d)*5,0,1); s._t['dot']=Tex(np.dstack([a]*4).astype(np.float32))
        t=s._t['dot'] if img is None else s.tex(img)
        for i in range(n):
            r=math.radians(ro[i]); c,q=math.cos(r),math.sin(r); a=sz[i,0]/t.size[0]; b=a if img is not None and np.asarray(size).ndim<2 else sz[i,1]/t.size[1]
            s.sprite_m(t,np.array([[c*a,-q*b,xy[i,0]-(c*a*t.size[0]/2-q*b*t.size[1]/2)],[q*a,c*b,xy[i,1]-(q*a*t.size[0]/2+c*b*t.size[1]/2)],[0,0,1.]]),z=z,tint=col[i,:3],opacity=col[i,3],blend=blend,screen=screen)
    def draw2d(s,fn,key=None,w=1920,h=1080,x=0,y=0,z=0,res=None,**fx):
        r=res or 1.; k=('d2',key,w,h,r)
        if key is None or k not in s._t:
            a=np.zeros((int(h*r),int(w*r),4),np.uint8); q=skia.Surface(a); c=q.getCanvas(); c.translate(w*r/2,h*r/2); c.scale(r,r); fn(c); del q,c
            if skia.kN32_ColorType==skia.kBGRA_8888_ColorType: a=a[...,[2,1,0,3]]
            t=Tex(a.astype(np.float32)/255)
            if key is not None: s._t[k]=t
        else: t=s._t[k]
        s.sprite(t,x,y,scale=1/r,z=z,**fx)
    def shader(s,src,uniforms=None,opacity=1.,blend='over',res=1.,cpu=None):
        """cpu(x,y,**uniforms)->(rgb,a) in stage pixels, from the PY registry"""
        f=PY.get(src)
        if f is None: return
        y,x=np.mgrid[0:s.RH:2,0:s.RW:2].astype(np.float32); c,a=f((x-s.RW/2)/(s.RH/2),(s.RH/2-y)/(s.RH/2),s,**(uniforms or {})); c=cv2.resize(np.broadcast_to(np.asarray(c,np.float32),x.shape+(3,)).copy(),(s.RW,s.RH)); a=cv2.resize(np.broadcast_to(np.asarray(a,np.float32),x.shape).copy(),(s.RW,s.RH))[...,None]*opacity; s._bl(s.cv,c*a,a,blend)
    def mesh(s,img,pts,shade=None,z=0,opacity=1.,tint=(1,1,1),uv=None,blend='over',screen=False):
        C=s.cammat(z,screen); q=np.asarray(pts,float).reshape(-1,2)@C[:2,:2].T+C[:2,2]; p=q.reshape(np.asarray(pts).shape); cv=np.zeros((s.RH,s.RW),np.float32)
        for i in range(p.shape[0]-1): poly=np.concatenate([p[i],p[i+1][::-1]]); cv2.fillPoly(cv,[np.round(poly*8).astype(np.int32)],1.,cv2.LINE_AA,3)
        a=cv[...,None]*opacity; s._bl(s.cv,np.array(tint,np.float32)*a,a,blend)
    @contextlib.contextmanager
    def group(s,mask=None,invert=False,opacity=1.,tint=(1,1,1),blend='over',keep=False):
        prev=s.cv; s.cv=np.zeros((s.RH,s.RW,4),np.float32); g={}; yield g
        t=Tex(s.cv); s.cv=prev; g['tex']=t
        if not keep: s._comp(t,mask,invert,opacity,tint,blend)
    def _comp(s,t,mask=None,invert=False,opacity=1.,tint=(1,1,1),blend='over'):
        m=1. if mask is None else (1-mask.lv[0][...,3:] if invert else mask.lv[0][...,3:]); L=t.lv[0]; s._bl(s.cv,L[...,:3]*np.array(tint,np.float32)*m*opacity,L[...,3:]*m*opacity,blend)
    def layer(s,g,**k): s._comp(g['tex'] if isinstance(g,dict) else g,**k)
    def layer_sprite(s,g,x=0,y=0,w=1920,**fx): t=g['tex'] if isinstance(g,dict) else g; q=w/t.size[0]; s.sprite_m(t,np.array([[q,0,x-w/2],[0,q,y-q*t.size[1]/2],[0,0,1.]]),**fx)
    def finish(s):
        c=s.cv[...,:3]; o=s.post; b=np.clip(c-1.,0,3); b=cv2.GaussianBlur(b,(0,0),3)*.5+cv2.GaussianBlur(b,(0,0),12)*.6; c=(c+b*o['bloom'])*o['expo']; l=(c@np.array([.299,.587,.114],np.float32))[...,None]; c=l+(c-l)*o['sat']; c=(c-.5)*o['contrast']+.5; c=c*np.array(o['gain'],np.float32)
        y,x=np.mgrid[0:s.RH,0:s.RW]; v=np.clip((np.hypot((x/s.RW-.5)*1.05,y/s.RH-.5)*1.25-.35)/.6,0,1); c=c*(1-.6*o['vig']*(v*v*(3-2*v))[...,None]); c=c+(np.array(o['fcol'])-c)*o['fade']; return (np.clip(c,0,1)*255).astype(np.uint8)
PY={}
def _reg(sc):
    ex=np.exp
    def ring(x,y,S,CC,RD,PX,A0,PR,K,HD):
        r=np.hypot(x-CC[0],y-CC[1]); a=np.arctan2(y-CC[1],x-CC[0]); da=np.mod(A0-a,2*np.pi); on=1. if PR>=1 else (da<PR*2*np.pi)*1.; d=np.abs(r-RD); PX=max(PX,3.2/540); core=np.clip(1.3-d/PX,0,1); k=(core*2.6+ex(-d/(PX*7))*.34+ex(-d/(PX*30))*.1)*on*K; c=np.stack([k,k*(.56+.34*core),k*(.14+.48*core)],-1)
        if HD>0: h=A0-PR*2*np.pi; l=np.hypot(x-CC[0]-RD*math.cos(h),y-CC[1]-RD*math.sin(h)); q=HD*(np.clip(1-l/(PX*3.6),0,1)*3+ex(-l/(PX*9))*.7); c=c+np.stack([q,q*.86,q*.5],-1)
        return c,np.ones_like(x)
    PY[sc.RING]=ring
    PY[sc.EDGE]=lambda x,y,S,CC,RD,K,A0,PR:(np.array([.25,.12,.02]),((np.mod(A0-np.arctan2(y-CC[1],x-CC[0]),2*np.pi)<PR*2*np.pi) if PR<1 else 1.)*K*.42*ex(-((np.hypot(x-CC[0],y-CC[1])/RD-1)*9)**2))
    def grey(x,y,S,K): d=np.hypot(x,y-.07); a=np.clip((d-.55)/.7,0,1); a=(a*a*(3-2*a)*K)[...,None]; return 1+(np.array([.62,.70,.82])-1)*a,np.ones_like(x)
    PY[sc.GREY]=grey
    PY[sc.GLOW]=lambda x,y,S,L,K:(np.array([1.,.8,.42])*(K*(.16*ex(-1.1*((x-L[0])**2+(y-L[1])**2))+.05))[...,None],np.ones_like(x))
if __name__=='__main__':
    import time,kit.engine as E
    E.Stage=Stage; sys.modules['cpu']=sys.modules['__main__']; ts=[float(x) for x in sys.argv[1].split(',')]; k=float(sys.argv[2]) if len(sys.argv)>2 else .5; out=sys.argv[3] if len(sys.argv)>3 else 'cpu'
    import scene; sys.modules['__main__']._reg(scene); S=Stage(k); t0=time.time(); scene.setup(S); print('setup',round(time.time()-t0,1)); fr=[]
    for t in ts: t0=time.time(); S.begin(t); scene.draw(S,t); fr.append(S.finish()); print(t,round(time.time()-t0,2))
    if len(fr)==1: im=fr[0]
    else:
        n=int(sys.argv[4]) if len(sys.argv)>4 else 2; rows=(len(fr)+n-1)//n; im=np.zeros((rows*(S.RH+4),n*(S.RW+4),3),np.uint8)
        for i,f in enumerate(fr): cv2.putText(f,f'{ts[i]:.2f}',(6,16),0,.45,(255,255,255),1); im[(i//n)*(S.RH+4):(i//n)*(S.RH+4)+S.RH,(i%n)*(S.RW+4):(i%n)*(S.RW+4)+S.RW]=f
    cv2.imwrite(OUT+out+'.jpg',im[...,::-1],[1,90]); print(OUT+out+'.jpg')
