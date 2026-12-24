"""Staging preview without the GPU: painter's algorithm in OpenCV. python scenes/s14/cpu.py out.jpg t0,t1,.. [cols]"""
import sys,os,math; R=os.path.abspath('.'); sys.path[:0]=[R,os.path.dirname(os.path.abspath(__file__))]
import numpy as np, cv2
from PIL import Image
import kit.engine as E
K=float(os.environ.get('CPUK',1/3.)); W,H=int(1920*K+.5),int(1080*K+.5); TX={}
class Tex:
    def __init__(s,a):
        s.size=(a.shape[1],a.shape[0]); s.m=[a]
        while max(s.m[-1].shape)>48: q=s.m[-1]; s.m.append(cv2.resize(q,(max(1,q.shape[1]//2),max(1,q.shape[0]//2)),interpolation=cv2.INTER_AREA))
class Fake:
    sprite=E.Stage.sprite; camera=E.Stage.camera; cammat=E.Stage.cammat; project=E.Stage.project; reset=E.Stage.reset
    def __init__(s): s.ss=K; s.RW,s.RH=W,H; s.w,s.h=1920,1080; s.shake=(0,0); s.reset(); s.T=0; s.img=np.zeros((H,W,3),'f4')
    def tex(s,im,key=None):
        if isinstance(im,Tex): return im
        k=im if isinstance(im,str) else (key or id(im))
        if k not in TX: a=np.asarray(Image.open(im).convert('RGBA') if isinstance(im,str) else im).astype('f4')/255; a=a.copy(); a[...,:3]*=a[...,3:]; TX[k]=Tex(a)
        return TX[k]
    def sprite_m(s,im,M,z=0,opacity=1.,tint=(1,1,1),screen=False,blend='over',**k):
        t=s.tex(im); C=s.cammat(z,screen)
        if C is None: return
        A=C@M; sc=math.sqrt(abs(np.linalg.det(A[:2,:2]))); l=min(len(t.m)-1,max(0,int(math.log2(max(1.,1/max(sc,1e-6))))));  a=t.m[l]; f=np.diag([t.size[0]/a.shape[1],t.size[1]/a.shape[0],1.]); q=(A@f)[:2]; c=q@np.array([[0,a.shape[1],0,a.shape[1]],[0,0,a.shape[0],a.shape[0]],[1,1,1,1.]]); x0,y0,x1,y1=max(0,int(c[0].min())-1),max(0,int(c[1].min())-1),min(W,int(c[0].max())+2),min(H,int(c[1].max())+2)
        if x1<=x0 or y1<=y0: return
        q=q.copy(); q[0,2]-=x0; q[1,2]-=y0; o=cv2.warpAffine(a,q,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR); al=o[...,3:]*opacity; R_=s.img[y0:y1,x0:x1]; R_[:]=R_*(1-al)+o[...,:3]*np.array(tint)*opacity
    def shader(s,src,u=None,**k):
        yy,xx=np.mgrid[0:H,0:W]; px,py=(xx-W/2)/(H/2),(H/2-yy)/(H/2); o_=u.get('off',(0,0)); r=np.hypot(px-o_[0],py-o_[1])
        if 'sr' in u: s.img[:]=np.array([.9,.42,.15])*(1-.25*py[...,None]); s.img[r<u['sr']]=(1,.93,.6)
        elif 'my' in u: s.img[np.hypot(px,py-u['my'])<.5556]=(.93,.9,.82)
    def points(s,*a,**k): pass
    def group(s,opacity=1.,**k):
        import contextlib
        @contextlib.contextmanager
        def g(): b=s.img.copy(); yield {}; s.img[:]=b*(1-opacity)+s.img*opacity
        return g()
    def draw2d(s,*a,**k): pass
MC=np.array([(.75,.42,.22),(.18,.45,.47),(.68,.25,.13),(.92,.70,.30),(.2,.18,.2),(.87,.66,.44)]+[(0,0,0)]*3+[(1,1,.92),(0,0,0),(0,0,0),(.9,.83,.64)])
CLC=[]
class FakeInk:
    def __init__(s,*a,**k): pass
    def clouds(s,f): s.im=[np.asarray(Image.open(x).convert('RGBA')).astype('f4')/255 for x in f]; s.casp=np.array([(a.shape[1],a.shape[0]) for a in s.im],'f4')
    def upload(s,m): d=m.data(); return (d[:,:3].reshape(-1,3,3),d[:,3:6].reshape(-1,3,3)[:,0],d[::3,10].astype(int),d[::3,11].astype(int),d[::3,12])
    def draw(s,cam,items,pal,cl=None,light=(-.6,.55,-.56),ecl=0.,haze=(0,1,0,0),**k):
        if os.environ.get('NOINK') or (not items and cl is None): return
        OX,OY=getattr(cam,'cx',0.)*getattr(cam,'k',1.)*K,getattr(cam,'cy',0.)*getattr(cam,'k',1.)*K; S=s.S; P=[];C=[];Z=[]; L=np.array(light)/np.linalg.norm(light)
        for (p,n,b,m,sz),bo in items:
            bo=np.asarray(bo); M=bo[b]; w=np.einsum('nij,nkj->nki',M[:,:3,:3],p)+M[:,None,:3,3]; q=(w-cam.eye)@cam.R; z=q[...,2]; zc=z.mean(1); nn=np.einsum('nij,nj->ni',M[:,:3,:3],n); nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9); face=np.einsum('ni,ni->n',nn,w[:,0]-cam.eye)<0
            ok=(z.min(1)>1.5)&face; k_=cam.foc/np.maximum(z,1e-3)*K; xy=np.stack([W/2-OX+q[...,0]*k_,H/2-OY-q[...,1]*k_],-1); a=(xy.max(1)-xy.min(1)); ok&=(a.max(1)>.7)&(xy[...,0].max(1)>0)&(xy[...,0].min(1)<W)&(xy[...,1].max(1)>0)&(xy[...,1].min(1)<H)
            c=MC[m]*(.45+.75*np.clip(nn@L,0,1))[:,None]; c=np.where((m>=9)[:,None],MC[m],c); h=np.clip((zc-haze[0])/(haze[1]-haze[0]),0,1)[:,None]*haze[2]; c=c*(1-h)+np.array([.95,.55,.25])*h; P.append(xy[ok]);C.append(c[ok]);Z.append(zc[ok]-np.where(m[ok]>=9,.02,0))
        P,C,Z=(np.concatenate(P),np.concatenate(C),np.concatenate(Z)) if P else (np.zeros((0,3,2)),np.zeros((0,3)),np.zeros(0)); o=np.argsort(-Z); im=(np.clip(S.img,0,1)*255).astype('u1').copy(); Q=np.round(P*16).astype(np.int32); CC=(np.clip(C,0,1)*255).astype(int); cs=[] if cl is None else sorted([(float(c[2]-cam.eye[2]),i) for i,c in enumerate(cl)],reverse=True); ci=0
        def cloud(c):
            nonlocal im
            a=s.im[int(c[4])]; z=c[2]-cam.eye[2]
            if z<2: return
            k_=cam.foc/z*K; w=c[3]*k_; h=w*a.shape[0]/a.shape[1]; x=W/2-OX+(c[0]-cam.eye[0])*k_; y=H/2-OY-(c[1]-cam.eye[1])*k_; f=1 if c[5]>0 else -1
            if x+w/2<0 or x-w/2>W or y-h/2>H or y+h/2<0 or w<2: return
            sx=w/a.shape[1]; o_=cv2.warpAffine(a,np.array([[sx*f,0,x-f*w/2],[0,sx,y-h/2]]),(W,H),flags=cv2.INTER_AREA); col=np.array([(1,.86,.6),(.95,.6,.28),(.6,.76,.7),(1,.93,.78)][int(c[6])])[None,None]*(1-.75*o_[...,:1]); m=o_[...,3]>.5; im[m]=(np.clip(col,0,1)*255).astype('u1')[m]
        for i in o:
            while ci<len(cs) and cs[ci][0]>Z[i]: cloud(cl[cs[ci][1]]); ci+=1
            cv2.fillConvexPoly(im,Q[i],CC[i].tolist(),cv2.LINE_8,4)
        while ci<len(cs): cloud(cl[cs[ci][1]]); ci+=1
        S.img=im.astype('f4')/255
import ink3d; ink3d.Ink=FakeInk
import kit.tear as TR
def _small(S,x,y,r,t,**k): q=S.project(x,y); cv2.circle(S.img,(int(q[0]*K+W/2),int(q[1]*K+H/2)),max(2,int(r*S.cam[3]*K)),(.55,.3,.95),-1)
TR.small=_small
import scene as SC
if __name__=='__main__':
    SC.Ink=FakeInk; S=Fake(); SC.setup(S); S.d['I'].S=S; ts=[float(x) for x in sys.argv[2].split(',')]; cols=int(sys.argv[3]) if len(sys.argv)>3 else 3; O=[]
    for t in ts:
        S.reset(); S.T=t; SC.draw(S,t); cr=os.environ.get('CROP'); x0,y0,x1,y1=[int(float(v)*K) for v in cr.split(',')] if cr else (0,0,W,H); im=(np.clip(S.img,0,1)*255).astype('u1')[y0:y1,x0:x1].copy(); cv2.putText(im,f'{t:.2f}',(6,16),0,.5,(255,255,255),1,cv2.LINE_AA); O.append(im)
    while len(O)%cols: O.append(np.zeros_like(O[0]))
    Image.fromarray(np.concatenate([np.concatenate(O[i:i+cols],1) for i in range(0,len(O),cols)],0)).save(sys.argv[1],quality=88)
