"""s10, round 2: the beings of the outburst so that each can be named at once. Run after bake_six.py.
python scenes/s10/bake_six2.py -> assets/cut/s10/six_palm0|1|2.png (the giant's hand upright, five fingers, whole wrist), six_pyr2.png (a pyramid of laid stones, standing on its base), six_form.png (a clean chest with garlands), six_eye_*.png (the Geometer's eye: shut, half, at him, at us)"""
import sys,os,math; sys.path[:0]=['.']
import numpy as np,cv2; cv2.setNumThreads(4)
from PIL import Image
O='assets/cut/s10/'
rd=lambda p:np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)
def wr(n,a): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(O+n+'.png'); print(n,a.shape)
def rs(a,k): b=a.copy(); b[...,:3]*=b[...,3:]/255; b=cv2.resize(b,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); b[...,:3]/=np.maximum(b[...,3:],1)/255; return b
def palm():
    """fingers up, palm to us. The wrist is always below the frame or behind the tower: it needs no end"""
    for i in(0,1,2): a=rs(rd(f'assets/cut/s18/giant_hand{i}.png'),.62); wr(f'six_palm{i}',np.rot90(a,-1).copy())
def pyramid():
    e=np.asarray(Image.open('assets/plates/s15/etched.jpg').convert('L')).astype(np.float32); W,H=1700,1300; T=np.array([770.,24.]); A,B,C=np.array([30.,1010.]),np.array([640.,1262.]),np.array([1668.,960.]); o=np.zeros((H,W,4),np.float32); R=np.random.default_rng(15); n=17
    # courses: v 0 at the top, 1 at the base; every course a row of stones with their own tone, seen on a pale and on a dark face
    lev=[(i/n)**.94 for i in range(n+1)]
    for (P,Q),base,tone in(((A,B),(206,203,196),1.),((B,C),(108,112,122),.62)):
        for i in range(n):
            v0,v1=lev[i],lev[i+1]; L=np.hypot(*(Q-P))*v1; k=max(1,int(round(L/(104 if tone==1. else 122)))); off=.5*(i%2)
            cuts=sorted({0.,1.,*[min(1.,max(0.,(j+off)/k)) for j in range(k+1)]})
            for a,b in zip(cuts[:-1],cuts[1:]):
                f=lambda u,v:T+(P+(Q-P)*u-T)*v; q=np.array([f(a,v0),f(b,v0),f(b,v1),f(a,v1)]); c=np.array(base)*(1+R.uniform(-.13,.10))*(1.06-.16*v1); cv2.fillConvexPoly(o,np.int32(np.round(q*16)),(*[float(x) for x in c],255.),cv2.LINE_AA,4)
    g=cv2.resize(e[60:900,120:1000],(W,H),interpolation=cv2.INTER_CUBIC); g=(g-g.mean())/g.std(); m=o[...,3:]/255; o[...,:3]=np.clip(o[...,:3]*(1+.085*np.clip(g,-2,2)[...,None]),0,255)
    # hatching on the dark face, light on the edges of the courses, joints
    for (P,Q),jc,lw in(((A,B),(66,64,66),3),((B,C),(34,36,46),4)):
        f=lambda u,v:tuple(int(x) for x in np.round((T+(P+(Q-P)*u-T)*v)*16))
        for i in range(1,n):
            v=lev[i]; cv2.line(o,f(0,v+.004),f(1,v+.004),(*( (238,234,224) if lw==3 else (150,154,166)),255),2,cv2.LINE_AA,4); cv2.line(o,f(0,v),f(1,v),(*jc,255),lw,cv2.LINE_AA,4)
        for i in range(n):
            v0,v1=lev[i],lev[i+1]; L=np.hypot(*(Q-P))*v1; k=max(1,int(round(L/(104 if lw==3 else 122)))); off=.5*(i%2)
            for j in range(k+1):
                u=(j+off)/k
                if 0<u<1: cv2.line(o,f(u,v0),f(u,v1),(*jc,255),lw-1,cv2.LINE_AA,4)
        if lw==4:
            for z in range(150):
                v=.05+.95*z/150; u0=.35+.5*R.random(); cv2.line(o,f(u0,v),f(min(1,u0+.18+.4*R.random()),v),(48,50,62,255),2,cv2.LINE_AA,4)
    # the door in the pale face, black, with a lintel
    f=lambda u,v:T+(A+(B-A)*u-T)*v; d=np.array([f(.40,.80),f(.60,.80),f(.625,1.),f(.375,1.)]); l=np.array([f(.35,.755),f(.65,.755),f(.65,.805),f(.35,.805)]); cv2.fillConvexPoly(o,np.int32(d*16),(20,17,26,255),cv2.LINE_AA,4); cv2.fillConvexPoly(o,np.int32(l*16),(226,222,210,255),cv2.LINE_AA,4); cv2.polylines(o,[np.int32(l*16)],True,(34,32,40,255),4,cv2.LINE_AA,4)
    for a,b in((T,A),(T,B),(T,C),(A,B),(B,C)): cv2.line(o,tuple(int(x*16) for x in a),tuple(int(x*16) for x in b),(24,22,30,255),9,cv2.LINE_AA,4)
    wr('six_pyr2',o)
def form():
    a=rd(O+'six_form.png') if not os.path.exists(O+'six_form_v1.png') else rd(O+'six_form_v1.png')
    if not os.path.exists(O+'six_form_v1.png'): wr('six_form_v1',a)
    h,w=a.shape[:2]; X,Y=np.meshgrid(np.arange(w),np.arange(h)); lx,ly=X-400,Y-700; a[...,3]*=1-((ly>215)&(ly<312)&(lx>846+(ly-215)*.72)).astype(np.float32)
    al=a[...,3]>40; blue=(a[...,2]>a[...,0]*2.0)&(a[...,2]>90); reg=al&(ly>322); bad=(reg&~blue).astype(np.uint8); bad=cv2.dilate(bad,np.ones((17,17)))*reg; bad=cv2.morphologyEx(bad.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((31,31)))*reg
    pt=a[700+415:700+470,400+505:400+625,:3]; pt=a[1010:1070,905:1025,:3]; tile=np.vstack([np.hstack([pt,pt[:,::-1]]),np.hstack([pt[::-1],pt[::-1,::-1]])]); ti=tile[(Y+(18*np.sin(X/61.)).astype(int))%tile.shape[0],(X+(26*np.sin(Y/47.)).astype(int))%tile.shape[1]]; m=cv2.GaussianBlur(bad.astype(np.float32),(0,0),2.2)[...,None]; a[...,:3]=a[...,:3]*(1-m)+ti*m
    n=a[815:1010,800:1156].copy(); nb=~((n[...,2]>n[...,0]*1.7)); n[...,3]*=cv2.GaussianBlur(nb.astype(np.float32),(0,0),.8)
    n[:46]*=(np.abs(np.arange(356)-178)>112)[None,:,None]
    # shade the round chest, folds in ink, then two more garlands
    cx=984.; r=np.clip(np.abs(X-cx)/470.,0,1); sh=1.12-.52*r**2.2-.10*np.clip((Y-1000)/500,0,1); body=(al&(ly>140)&blue|(m[...,0]>.5))[...,None]; a[...,:3]=np.where(body,a[...,:3]*sh[...,None],a[...,:3])
    for k,y in((1.62,800),(2.30,812)):
        q=rs(n,k); hh,ww=q.shape[:2]; x0=int(cx-6-ww/2); s=a[y:y+hh,x0:x0+ww]; k_=q[:s.shape[0],:,3:]/255*(s[...,3:]>200); low=np.clip((np.arange(s.shape[0])-(.20*hh))/20,0,1)[:,None,None]; k_=k_*low; d=cv2.GaussianBlur(k_[...,0],(0,0),7); d=np.roll(d,12,0)[...,None]*.55; s[...,:3]=s[...,:3]*(1-d); s[...,:3]=s[...,:3]*(1-k_)+q[:s.shape[0],:,:3]*k_
    wr('six_form',a)
def eye():
    a=rd(O+'six_wing.png'); cx,cy,r=1165,540,134; a=a[cy-r-6:cy+r+6,cx-r-6:cx+r+6]; K=3; a=cv2.resize(a,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); s=a.shape[0]; X,Y=np.meshgrid(np.arange(s),np.arange(s)); c=s/2; D=np.hypot(X-c,Y-c); a[...,3]=np.clip((r*K-D)/2+.5,0,1)*255
    def ell(x,y,rx,ry,soft=2.): return np.clip((1-np.sqrt(((X-x)/rx)**2+((Y-y)/ry)**2))*min(rx,ry)/soft+.5,0,1)[...,None]
    sph=a[...,:3].copy(); u=(Y-c)/(r*K); v=(X-c)/(r*K); lam=np.clip(.98-.34*v+-.42*u-.35*(u*u+v*v),.16,1.1); line=.5+.5*np.sin((Y+34*np.sin(X/120.))*.36); lid=(np.where(line>(.72*(1.1-lam)+.08),1.,.42)*lam*250)[...,None]*np.array((1.,.99,.98))
    for n,dx,dy,op in(('shut',0,0,0.),('half',0,10,.42),('him',58,54,1.),('us',0,6,1.)):
        o=sph.copy(); m=ell(c,c,r*K*.80,r*K*.80); o=o*(1-m)+np.array((226,226,232.))*m; m=ell(c,c,r*K*.76,r*K*.76); o=o*(1-m)+((238-70*np.clip(D/(r*K*.76),0,1)**3)[...,None]*np.array((1.,1.,1.04)))*m
        px,py=c+dx,c+dy; R_=r*K*.47; m=ell(px,py,R_+9,R_+9); o=o*(1-m)+np.array((28,30,44.))*m; m=ell(px,py,R_,R_); q=np.hypot(X-px,Y-py)/R_; rays=.5+.5*np.sin(np.arctan2(Y-py,X-px)*44); ir=np.array((1.,1.,1.08))*(26+74*(rays>.62)*(q>.62)*(q<.93))[...,None]; o=o*(1-m)+ir*m; m=ell(px,py,R_*.60,R_*.60); o=o*(1-m)+np.array((8,8,16.))*m; m=ell(px-R_*.34,py-R_*.38,R_*.20,R_*.17); o=o*(1-m)+255*m
        if op<1:
            edge=c+(r*K)*(-.55*op*2*1.0+.42)+26*(1-v*v)*(1 if op==0 else -.4); k=np.clip((edge-Y)/2,0,1)[...,None] if op>0 else np.ones_like(m); o=o*(1-k)+lid*k; z=np.clip(1-np.abs(Y-edge)/7,0,1)[...,None]*(D<r*K*.97)[...,None]; o=o*(1-z)+np.array((16,16,24.))*z
        z=np.clip((D-r*K*.955)/6,0,1)[...,None]; o=o*(1-z)+np.array((20,20,28.))*z; q=np.dstack([o,a[...,3]]); wr('six_eye_'+n,rs(q,.6))
if __name__=='__main__': [globals()[n]() for n in(sys.argv[1:] or ['palm','pyramid','form','eye'])]
