"""s16, version 3: the rings. Pure numpy (Blender and tests read it). Every ring goes through every other one (fibres of the 3-sphere, Hopf, seen by stereographic projection);
they turn once through each other in the fourth direction, lie down as petals and are the wings of the Geometer: ring k of a feather is a closed line on the plaster of that feather.
clock(t): new screen second -> T, the old plaster clock of tl.py (wings, lids, camera)."""
import numpy as np, math, tl
from tl import ramp, s3, sm, cl
NS=144; KL=12                      # points on a ring, rings in a feather
GOLD=(-2.,-1.)                     # the gold has gone already in s40: its last picture is white rings of light; here the light becomes plaster
TURN=(-.45,3.30)                    # once through each other
LIE=(2.35,4.25)                    # they lie down (every ring takes .95 s of it)
FILL=(4.15,5.75)                   # plaster runs in between them
OPEN=(6.20,6.95)                   # the lids part
PUSH=(8.55,9.45)                   # the lens falls into the pupil
CK=[(0,18.6),(3.3,18.9),(4.6,19.06),(5.15,19.16),(5.6,19.62),(6.1,20.21),(OPEN[0],20.25),(OPEN[1],20.86),(9.6,21.16)]
def clock(t):
    a=np.array([q[0] for q in CK]); b=np.array([q[1] for q in CK]); m=np.diff(b)/np.diff(a); d=np.zeros(len(a)); d[1:-1]=2*m[:-1]*m[1:]/(m[:-1]+m[1:]); d[0],d[-1]=m[0],m[-1]; i=int(np.clip(np.searchsorted(a,t,'right')-1,0,len(m)-1)); h=a[i+1]-a[i]; x=cl((t-a[i])/h); return float((2*x**3-3*x*x+1)*b[i]+(x**3-2*x*x+x)*h*d[i]+(3*x*x-2*x**3)*b[i+1]+(x**3-x*x)*h*d[i+1])      # monotone and smooth
SH=[(.30,30),(.55,30),(.75,36),(.92,42),(1.06,54),(1.18,54)]       # shells: half angle, number of rings
SC,R0=1.42,6.6
def fibre():
    o=[]
    for s,(a,n) in enumerate(SH):
        for i in range(n):
            f=2*np.pi*(i+.5*(s%2))/n; o.append((s,i,a,f))
    return o
FB=fibre(); NR=len(FB)
_ps=np.linspace(0,2*np.pi,NS,endpoint=False); _pf=np.linspace(0,2*np.pi,2161)
def hopf(A,breath=0.):
    """all rings, NR x NS x 3, turned by the angle A through the fourth direction"""
    a=np.array([q[2] for q in FB])[:,None]+breath; f=np.array([q[3] for q in FB])[:,None]; z1=np.cos(a)*np.exp(1j*(_pf+f)); z2=np.sin(a)*np.exp(1j*_pf)*np.ones_like(f)
    x1,y1,x2,y2=z1.real,z1.imag,z2.real,z2.imag; c,s=math.cos(A),math.sin(A)
    x1,y2=c*x1-s*y2,s*x1+c*y2; y1,x2=c*y1-s*x2,s*y1+c*x2
    d=np.maximum(1-y2,1e-4); P=np.stack([x1/d,x2/d,y1/d],-1)*SC; r=np.linalg.norm(P,axis=-1,keepdims=True); P=P/np.sqrt(1+(r/R0)**2)      # a ball holds them all: still every one through every one
    d=np.concatenate([np.zeros((NR,1)),np.cumsum(np.linalg.norm(np.diff(P,axis=1),axis=-1),1)],1); return np.stack([np.stack([np.interp(_ps/(2*np.pi)*d[n,-1],d[n],P[n,:,q]) for q in range(3)],-1) for n in range(NR)])      # points evenly along each ring
# ---- where they lie
ANG={(1,1):0,(0,1):60,(0,-1):120,(1,-1):180,(2,-1):240,(2,1):300}      # wing, side -> sector of the rosette
def assign():
    """ring -> ('w',wing,feather,side,k) or ('e',j) or ('h',j)"""
    P=hopf(0.); c=P.mean(1); az=np.degrees(np.arctan2(c[:,2],c[:,0]))%360; out={}
    for (i,sd),a0 in ANG.items():
        L=[]
        for q in range(5,0,-1): L+=sorted([n for n in range(NR) if FB[n][0]==q and n not in out],key=lambda n:abs((az[n]-a0+180)%360-180))[:SH[q][1]//6]
        for m,n in enumerate(L): out[n]=('w',i,m//12,sd,11-m%12)
    E=sorted([n for n in range(NR) if FB[n][0]==0],key=lambda n:az[n])
    for j,n in enumerate(E): out[n]=('h',j//5) if j%5==0 else ('e',[m for m in range(30) if m%5].index(j))
    return out
AS=assign(); _th=_ps
def kap(j): return .16+.84*(j/(KL-1.))
def feather(i,k,sd,T):
    nu,nv=61,72; P=tl.part((f'w',2*nu-1,nv,'wing',(i,k,sd),17.35+[.12,0,.42][i]+.20*k),T); G=P[:nu]; W=np.linspace(-1,1,nu); o=[]
    for j in range(KL):
        q=kap(j); v=.03+.955*q*(1-np.cos(_th))/2; w=q*np.sin(_th); fu=(w+1)/2*(nu-1); fv=v*(nv-1); a=np.clip(fu.astype(int),0,nu-2); b=np.clip(fv.astype(int),0,nv-2); x=(fu-a)[:,None]; y=(fv-b)[:,None]
        o.append(G[a,b]*(1-x)*(1-y)+G[a+1,b]*x*(1-y)+G[a,b+1]*(1-x)*y+G[a+1,b+1]*x*y)
    return o
def targets(T):
    X=np.zeros((NR,NS,3)); F={}
    for n,a in AS.items():
        if a[0]=='w':
            q=a[1:4]
            if q not in F: F[q]=feather(*q,T)
            X[n]=F[q][a[4]]
        elif a[0]=='e': el=math.radians(-86+172*a[1]/23.); X[n]=np.stack([1.082*math.cos(el)*np.cos(_th),1.082*math.cos(el)*np.sin(_th),_th*0+1.082*math.sin(el)],-1)+tl.root(T)
        else: R=tl.HALO_R+(.30 if a[1]%2 else 0.); X[n]=np.stack([R*np.cos(_th),_th*0+1.72,R*np.sin(_th)],-1)
    return X
_al=[None]
def aligned(T):
    """targets with their points numbered so that every point has the shortest way"""
    X=targets(T)
    if _al[0] is None:
        P=hopf(0.); L=[]
        for n in range(NR):
            best=(1e9,0,1)
            for d in(1,-1):
                Y=X[n][::d]
                for r in range(0,NS,4):
                    e=((np.roll(Y,r,0)-P[n])**2).sum()
                    if e<best[0]: best=(e,r,d)
            L.append(best)
        _al[0]=L
    return np.stack([np.roll(X[n][::d],r,0) for n,(_,r,d) in enumerate(_al[0])])
_r=np.random.default_rng(4).random(NR)
def lay(t):
    """how far each ring has lain down: from the long feathers inwards, the eye first"""
    o=np.zeros(NR); sp=LIE[1]-LIE[0]-.95
    for n,a in AS.items(): d=(.0+.10*_r[n]) if a[0]=='e' else .25+.2*a[2]+.035*a[4]+.05*[1,0,2][a[1]] if a[0]=='w' else .6; o[n]=sm((t-LIE[0]-sp*min(1,d))/.95)
    return o
def rings(t):
    """centre lines NR x NS x 3, thickness per ring, gold per ring (1 gold .. 0 plaster)"""
    T=clock(t); A=-.62*np.pi*(1-ramp(t,*TURN,0,1,lambda u:s3(cl(u)))); k=lay(t)[:,None,None]
    P=hopf(A,.02*math.sin(t*1.3)); a=.16*(t)+.0; c,s=math.cos(a),math.sin(a); P=np.stack([c*P[...,0]-s*P[...,2],P[...,1],s*P[...,0]+c*P[...,2]],-1)*(1+.04*ramp(t,0,2.5))
    if k.max()>0:
        X=aligned(T); m=np.sin(np.pi*k)*.35; P=P*(1-k)+X*k; P=P-[0,1.,0]*m
    r=np.full(NR,.0125)*(1+1.2*ramp(t,.8,3.2)); r=r*(1-.0*k[:,0,0]); r=r*(1-ramp(t,FILL[0]+.9,FILL[1]+.10)*np.array([1. if AS[n][0]!='h' else .3 for n in range(NR)])); g=1-np.array([ramp(t,GOLD[0]+.6*_r[n],GOLD[1]-.6+.6*_r[n]) for n in range(NR)]); return P,np.maximum(r,0),g
NC=6
def tubes(P,r):
    """vertices of all tubes: NR*NS*NC x 3"""
    T=np.roll(P,-1,1)-np.roll(P,1,1); T/=np.maximum(np.linalg.norm(T,axis=-1,keepdims=True),1e-9); C=P-P.mean(1,keepdims=True); N=C-(C*T).sum(-1,keepdims=True)*T; N/=np.maximum(np.linalg.norm(N,axis=-1,keepdims=True),1e-9); B=np.cross(T,N); a=2*np.pi*np.arange(NC)/NC
    return (P[:,:,None]+r[:,None,None,None]*(np.cos(a)[None,None,:,None]*N[:,:,None]+np.sin(a)[None,None,:,None]*B[:,:,None])).reshape(-1,3)
def faces():
    i=np.arange(NR*NS*NC).reshape(NR,NS,NC); j=np.roll(i,-1,1); return np.stack([i,j,np.roll(j,-1,2),np.roll(i,-1,2)],-1).reshape(-1,4)
# ---- the lens falls into the pupil
def eye_axis(T): E=tl.root(T); d=tl.ry(tl.tilt(T)*tl.D2R)@(tl.eye_rot(T)@np.array([0,-1.,0])); return E,d
def cam(t):
    """camera of the new first half: place, right, up, forward, lens (pixels)"""
    T=clock(t); C,r,u,f,F=tl.cam(max(T,18.6)); F=F*(1+.30*ramp(t,2.4,4.1)*(1-ramp(t,5.25,6.1)))
    if t<=PUSH[0]: return C,r,u,f,F
    E,d=eye_axis(T); P=E+d*.86; k=(t-PUSH[0])/(PUSH[1]-PUSH[0]); k=s3(cl(k)); D0=np.linalg.norm(C-P); D1=2.95; D=D0*(D1/D0)**k; n0=(C-P)/D0; n=n0*(1-k)+d*k; n/=np.linalg.norm(n); C=P+n*D
    a=C+f*D; w=ramp(k,0,.8); q=a*(1-w)+P*w; f=q-C; f/=np.linalg.norm(f); r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); return C,r,np.cross(r,f),f,F
def project(P,t): C,r,u,f,F=cam(t); q=np.asarray(P,float)-C; d=q@f; return np.stack([F*(q@r)/d,-F*(q@u)/d],-1)
def pupil(t):
    """edge of the pupil on the screen"""
    T=clock(t); M=tl.ry(tl.tilt(T)*tl.D2R)@tl.eye_rot(T); a=np.linspace(0,2*np.pi,64,endpoint=False); return project(np.stack([.525*np.cos(a),a*0-.858,.525*np.sin(a)],-1)@M.T+tl.root(T),t)
