"""s16 version 4: silent low sketch of the 15 seconds of mathematics (960 x 540). Processor only.  python scenes/s16/void_sketch.py A|B  [t0 t1 step] -> out/frames/v4/s16w/A/NNNNN.jpg
Plaster forms and rings from the frames that exist (hi, v5, v3r); the way into the hole, the waves and the knot of lines are drawn here, from the same formulas as the real ones (tl.py, rings.py)."""
import sys,os,math; os.environ.setdefault("OPENBLAS_NUM_THREADS","1"); sys.path.insert(0,'scenes/s16'); import numpy as np,cv2,tl,rings as R
from tl import cl,sm,s3,ramp
D='out/frames3d/s16/'; W,H=960,540
import void as V
from void import Tw,hermite,SET
Z=None
def load(p,z=1.,roll=0.,con=1.15):
    a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/255.; a=a[...,:3]*a[...,3:] if a.shape[-1]==4 else a
    M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),roll,z*W/a.shape[1]); M[:,2]+=[W/2-a.shape[1]/2,H/2-a.shape[0]/2]; a=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_AREA if z<1.5 else cv2.INTER_LINEAR); return np.clip((a-.02)*con,0,1.3)
def near(d,f): 
    for k in(0,-1,1,-2,2):
        p=f'{D}{d}/{f+k:05d}.png'
        if os.path.exists(p): return p
LGT=np.array([-.72,-.45,.53]); LGT/=np.linalg.norm(LGT)
def strands(im,P,C,f,r,u,F,wid,gain=1.,quads=None,fog=(6.,1.),halo=2.2,op=1.):
    """threads of plaster, far to near, each with a dark rim; P NR x NS x 3 world"""
    q=P-C; d=q@f; dd=np.maximum(d,.02); X=np.stack([W/2+F/2*(q@r)/dd,H/2-F/2*(q@u)/dd],-1); Y=np.roll(X,-1,1); d2=np.roll(d,-1,1); T=np.roll(P,-1,1)-P; T/=np.maximum(np.linalg.norm(T,axis=-1,keepdims=True),1e-9); dif=np.sqrt(np.maximum(0,1-(T@LGT)**2)); fro=.55+.45*np.clip(-(T@LGT)*0+1,0,1)
    m=(np.linalg.norm(Y-X,axis=-1)<400)&(np.linalg.norm(np.roll(P,-1,1)-P,axis=-1)<8*np.median(np.linalg.norm(np.roll(P,-1,1)-P,axis=-1),axis=1)[:,None])&(d>.12)&(d2>.12)&(np.abs(X).max(-1)<6000)&(np.abs(Y).max(-1)<6000)&(np.maximum(X[...,0],Y[...,0])>-20)&(np.minimum(X[...,0],Y[...,0])<W+20)&(np.maximum(X[...,1],Y[...,1])>-20)&(np.minimum(X[...,1],Y[...,1])<H+20)
    dm=(d+d2)/2; tone=np.clip(gain*(.10+.95*dif**1.6)*np.exp(-np.maximum(dm-fog[0],0)*fog[1]),0,1.1); wid=wid if wid.ndim==2 else np.broadcast_to(wid[:,None],d.shape); w=np.clip(wid*F/2/np.maximum(dm,.3),.55,30.)
    n,s=np.nonzero(m); o=np.argsort(-dm[n,s]); n,s=n[o],s[o]; A=np.round(X[n,s]*16).astype(int); B=np.round(Y[n,s]*16).astype(int); t=tone[n,s]; ww=w[n,s]
    big=np.zeros((H,W),np.float32) if im is None else im
    dz=dm[n,s]; items=[(dz[i],0,i) for i in range(len(n))]+[(dz[i]+.10+4*(wid[n[i],s[i]]),2,i) for i in range(len(n)) if ww[i]>1.1]      # the dark rim lies a little behind its own thread
    if quads is not None: qd,qp,qt=quads; items+=[(qd[i],1,i) for i in range(len(qd))]
    items.sort(key=lambda x:-x[0])
    for _,k,i in items:
        if k==1: cv2.fillConvexPoly(big,qp[i],float(qt[i]),cv2.LINE_8,4); continue
        a=(int(A[i,0]),int(A[i,1])); b=(int(B[i,0]),int(B[i,1])); x=ww[i]
        if k==2: cv2.line(big,a,b,0.,max(1,int(round(x+halo))),cv2.LINE_AA,4)
        else: w_=max(1,int(round(x))); cv2.line(big,a,b,float(t[i]*min(1.,x/w_)*op),w_,cv2.LINE_AA,4)
    return big
def cam_of(t0): return R.cam(t0)
def rgb(g): return np.dstack([g*.94,g*.98,g])
# ---- the dive
def dive(t):
    X,w,v,(C,r,u,f,F),g=V.dive(t); im=strands(None,X,C,f,r,u,F,w*2,gain=1.05+.25*v.mean(),fog=(1.5+15*(1-g),.16)); return rgb(im)
# ---- the waves (the shader of version 1, on the processor)
SPEC=np.array([(1.,.10,.06),(1.,.42,.05),(.85,.80,.08),(.18,.95,.22),(.06,.75,.85),(.12,.35,1.),(.50,.10,.95)],np.float32); SPEC=SPEC/SPEC.sum(0)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); PX=(xx+.5-W/2)*2; PY=-(yy+.5-H/2)*2
def waves(T):
    C,r,u,f,F=tl.cam(T); M,_=tl.main_pose(T); S,A=tl.sources(T); k=ramp(T,6.5,8.0); ring=ramp(T,5.3,6.0)*(1.05-.80*k); cont=.92*ramp(T,6.2,7.0); lvl=.965-.20*k; amp=.075*ramp(T,7.9,8.9); only=ramp(T,8.7,9.6); wt=tl.OM*T
    dv=f[None,None]+(r*PX[...,None]+u*PY[...,None])/F; dv=dv.astype(np.float32); cn=C@M[:,2]; dn=dv@M[:,2].astype(np.float32); s=-cn/dn; ex=(dv@M[:,0].astype(np.float32),C@M[:,0]); ey=(dv@M[:,1].astype(np.float32),C@M[:,1]); qx,qy=ex[1]+ex[0]*s,ey[1]+ey[0]*s
    if amp>0:
        for _ in range(3):
            h=0
            for (a,b),kk in zip(S,A): rr=np.sqrt((qx-a)**2+(qy-b)**2+.0025); h=h+kk*np.sin(2*np.pi*rr/tl.LAM-wt)/(1+1.5*rr)
            s=(amp*h-cn)/dn; qx,qy=ex[1]+ex[0]*s,ey[1]+ey[0]*s
    gr=lambda a:a.astype(np.float32); gr=lambda a,g=gr:np.hypot(cv2.Sobel(g(a),cv2.CV_32F,1,0,ksize=1)/2,cv2.Sobel(g(a),cv2.CV_32F,0,1,ksize=1)/2)      # per picture point
    px=np.maximum(np.hypot(gr(qx),gr(qy))*.7071/2*1.0,1e-6); o=np.zeros((H,W,3),np.float32); R_=[np.sqrt((qx-a)**2+(qy-b)**2) for a,b in S]
    for i in range(7):
        q=3-i; lam=tl.LAM*(1+(.0062-.0030*cont)*q); L=0; psi=0
        for rj,aj in zip(R_,A):
            if aj<=0: continue
            ph=rj/lam-wt/6.2831853; psi=psi+aj*np.sin(6.2831853*ph); w=np.maximum(1.25,.0062*rj/px*.62); e=np.abs((ph-.25+.5)%1-.5)*lam/px/w; L=L+aj*np.exp(-(e/1.35)**2)*(1.25/w)**.62/(1+.05*rj)
        psi=psi/max(sum(A),1e-3); fw=np.maximum(gr(psi.astype(np.float32))/2,1e-4); cell=np.clip((psi-lvl)/fw*.8+.5,0,1); x=np.clip((psi-lvl)/(1-lvl),0,1); cell=cell*(.34+.66*x*x*(3-2*x)); o+=SPEC[i][None,None]*(L*ring+cell*cont)[...,None]
    q=np.hypot(qx,qy); far=np.exp(-(q/5.2)**4); disc=1-only*(1-np.clip((2.04-q)/.04,0,1)); return (o*(far*disc*(1+.8*(1-ramp(T,6.4,7.4))))[...,None])[...,::-1]
# ---- the plaster forms
def forms(T): return load(near('hi',int(round(T*24))),V.ZOOM(T))
def knot(t):
    B,w,fil,mo,(C,r,u,f,F)=V.knot(t); k0,k1,k2,k3=Z['kn']; quads=None
    if mo.min()<.02:
        P=V.skin(t,V.NS+1)[:,::2].transpose(1,0,2); q=P-C; d=q@f; X=np.stack([W/2+F/2*(q@r)/np.maximum(d,.02),H/2-F/2*(q@u)/np.maximum(d,.02)],-1); N=np.cross(P[:-1,1:]-P[:-1,:-1],P[1:,:-1]-P[:-1,:-1]); N/=np.maximum(np.linalg.norm(N,axis=-1,keepdims=True),1e-9); vw=P[:-1,:-1]-C; N=N*np.where((N*vw).sum(-1,keepdims=True)>0,-1,1); lm=np.clip(N@LGT,0,1)
        i=(d[:-1,:-1]>.15)&(d[1:,1:]>.15)&(d[1:,:-1]>.15)&(d[:-1,1:]>.15)&(np.abs(X[:-1,:-1]).max(-1)<9000)&(np.abs(X[1:,1:]).max(-1)<9000)&(mo[:-1:2,None][:len(d)-1]<.02); qp=np.round(np.stack([X[:-1,:-1],X[:-1,1:],X[1:,1:],X[1:,:-1]],2)*16).astype(np.int32); quads=((d[:-1,:-1]+d[1:,1:])[i]/2+.035*V.grow(t),qp[i],(.012+.95*np.minimum(1.5*lm,1.)*fil**.7)[i])
    im=strands(None,B,C,f,r,u,F,w*2,quads=quads,fog=(float(np.linalg.norm(C))-(3. if t>k2-.6 else 0.),.13),gain=1.1,op=1-.7*fil**3); return rgb(im)
def light40(f):
    p=f'{D}v3r/{f:05d}.png'; a=cv2.imread(p,0).astype(np.float32)/255.; a=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA); return np.dstack([a**.9*.985,a**1.08,a**1.22])*1.1
def frame(t):
    rg,dv=Z['rg'],Z['dv']; k0,k1,k2,k3=Z['kn']; T=Tw(t); x=lambda a,b,w:a*(1-w)+b*w
    if t<rg+.17:
        a=load(near('v5',int(round(t*24))),con=1.25)
        if t<1.1: rad=-50+750*cl((t-.06)/1.04)**1.5; q=np.hypot(xx-W/2-75,yy-H/2+5); m=np.clip((rad+45-q)/120,0,1)[...,None]; a=light40(round(t*24))*(1-m)+a*m
        if t>rg: a=x(a,dive(t),cl((t-rg)/.17))
        return a
    if t<dv: return x(dive(t),waves(T),s3((t-dv+.33)/.33)) if t>dv-.33 else dive(t)
    if T<9.35:
        o=waves(T)
        if T>8.75: w=load(near('hi',int(round(T*24)))); q=np.hypot((xx-W/2),(yy-H/2)*1.15); m=np.clip((ramp(T,8.75,9.35,-120,420,cl)-q)/110,0,1)[...,None]; o=o*(1-m)+w*m
        return o
    if t<k0: return forms(T)
    if t<k0+.17: return x(forms(T),knot(t),cl((t-k0)/.17))
    if t<k3: 
        o=knot(t); return x(o,v5at(t),cl((t-k3+.2)/.2)) if t>k3-.2 else o
    return v5at(t)
def v5at(t):
    k3,ld=Z['kn'][3],Z['lid']; q=hermite([(k3-.2,Z['tau']-.2),(k3,Z['tau']),(k3+(ld-k3)*.62,3.75),(ld-.25,5.05),(ld,5.25),(ld+.75,6.0),(ld+2,7.25)],t); return load(near('v5',int(round(q*24))),con=1.25)
def one(a):
    n,out=a; im=frame(n/24.); im=.030*np.exp(-(((xx-W/2)/W)**2+((yy-H/2)/H)**2)*3)[...,None]*[1.07,1.,1.]+im; b=cv2.GaussianBlur(np.maximum(im-.75,0).astype(np.float32),(0,0),7); im=np.clip(im+.35*b,0,1); im=im**(1/1.0); cv2.imwrite(f'{out}/{n:05d}.jpg',(im*255).astype(np.uint8),[1,94]); return n
def init(v): global Z; Z=SET[v]; V.use(v); cv2.setNumThreads(1)
if __name__=='__main__':
    from multiprocessing import Pool
    v=sys.argv[1]; t0,t1,st=[float(x) for x in sys.argv[2:5]] if len(sys.argv)>4 else (0.,SET[v]['lid']+1.5,1); out=f'out/frames/v4/s16w/{v}'; os.makedirs(out,exist_ok=True); import time; q=time.time()
    with Pool(8,init,(v,)) as p:
        for _ in p.imap_unordered(one,[(n,out) for n in range(round(t0*24),round(t1*24),int(st))]): pass
    print('done',round(time.time()-q,1))
