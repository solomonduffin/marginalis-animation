"""s16 version 4, the void: 15 seconds of mathematics without the Fool. Pure numpy, read by the sketch (void_sketch.py) and by Blender (render_void.py).
dive(t): the 246 linked rings (rings.py), the lens sinks into the hole of the ring torus, every ring turns flat round the axis and is a crest of the first wave.
knot(t): the last forms as nets of 246 lines (every line one of the rings), the knot comes over us, the lines come loose and are the linked rings again."""
import numpy as np, math, tl, rings as R
from tl import cl,sm,s3,ramp
NR,NS=R.NR,R.NS
# rg: end of the first rings (inner clock runs 1:1) | dv: end of the dive | W: (t, T) waves and forms on the old plaster clock | kn: plaster begins to run out, nearest, loose, arrived | tau: inner clock of v5 at arrival | lid: the lids part
SET=dict(
 A=dict(rg=1.30,dv=3.60,W=[(3.60,6.05),(4.6,7.0),(5.8,8.35),(6.45,9.2),(7.1,10.25),(7.45,10.75),(8.15,11.45),(8.65,12.0),(9.1,12.5),(9.35,13.0),(9.7,13.5),(9.95,14.05),(10.25,14.95),(10.45,15.6),(10.7,16.02),(11.1,16.6)],kn=(10.45,12.0,11.8,13.0),tau=1.62,lid=15.75),
 # B: one sheet that never stops: the forms are not the old pictures but the same net from the rippled disc on. G: how near (t, factor) | S: how far it has turned more than in version 1 (t, own axis, tumbling, degrees) | Fl: how full the plaster between the lines is
 B=dict(rg=1.30,dv=3.45,W=[(3.45,6.05),(4.4,7.0),(5.5,8.35),(6.1,9.2),(6.75,10.3),(7.25,11.0),(8.5,11.95),(9.0,12.45),(9.6,13.1),(10.3,13.35),(12.,13.4)],kn=(6.35,12.0,11.85,13.05),tau=1.62,lid=15.75,cs=11.3,X=(10.05,10.95),
  G=[(5.,1.),(6.35,1.),(6.9,1.12),(8.0,1.55),(9.0,1.85),(10.0,2.1),(10.8,2.45),(11.2,3.2),(11.7,6.2),(12.0,9.),(12.5,14.)],
  S=[(6.35,0.,0.),(7.2,20.,-6.),(8.5,80.,10.),(9.0,115.,14.),(9.6,165.,14.),(10.3,235.,0.),(11.0,320.,-6.),(11.6,400.,8.),(12.4,520.,30.)],Fl=[(6.35,1.),(7.2,.75),(8.5,.55),(9.5,.42),(10.3,.28),(11.0,.0)]))
Z=SET['A']
def use(v): global Z; Z=SET[v]; _a[0]=None
def hermite(K,t):
    a=np.array([q[0] for q in K],float); b=np.array([q[1] for q in K],float); m=np.diff(b)/np.diff(a); d=np.zeros(len(a)); mm=m[:-1]*m[1:]; d[1:-1]=np.where(mm>0,2*mm/(m[:-1]+m[1:]+1e-12),0.); d[0],d[-1]=m[0],m[-1]
    if t<a[0]: return float(b[0]+d[0]*(t-a[0]))
    if t>a[-1]: return float(b[-1]+d[-1]*(t-a[-1]))
    i=int(np.clip(np.searchsorted(a,t,'right')-1,0,len(m)-1)); h=a[i+1]-a[i]; x=(t-a[i])/h; return float((2*x**3-3*x*x+1)*b[i]+(x**3-2*x*x+x)*h*d[i]+(3*x*x-2*x**3)*b[i+1]+(x**3-x*x)*h*d[i+1])
def Tw(t): return hermite(Z['W'],t)
def basis(f): f=f/np.linalg.norm(f); r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); return r,np.cross(r,f),f
END=-.62      # how far the lens goes: just before the narrowest place of the hole
soft=lambda d:.18*np.log1p(np.exp(np.clip(d/.18,-40,60)))
_rk=[None]
def rank():
    """order of the rings by their size on the screen at the end of the way"""
    if _rk[0] is None: P=R.hopf(0.); q=P-[0,END,0]; _rk[0]=np.argsort(np.argsort(np.log(np.hypot(q[...,0],q[...,2])/soft(q[...,1])).mean(1)))
    return _rk[0]
CIRC=22
def dive(t):
    """threads in the world NR x NS x 3, thickness NR x NS, light per ring (0 plaster .. 1 a line of light), camera (C,r,u,f,F)"""
    a,b=Z['rg'],Z['dv']; u=cl((t-a)/(b-a)); g=s3(cl(u/.72)); C0,_,_,f,F=R.cam(min(t,a)); A=-.62*np.pi*(1-s3(cl((t+.45)/2.75))); P=R.hopf(A,.02*math.sin(t*1.3)); an=.16*t*(1-ramp(t,a,a+1.0)); c,s=math.cos(an),math.sin(an); P=np.stack([c*P[...,0]-s*P[...,2],P[...,1],s*P[...,0]+c*P[...,2]],-1)*(1+.04*ramp(t,0,2.))
    C=C0*(1-g)+np.array([0,END,0])*g; r,up,f=basis(f*(1-g)+np.array([0,1.,0])*g); F=F*(1-g)+1150*g; q=P-C; d=q@f; x,y=q@r,q@up; dd=soft(d); rad=np.log(np.maximum(np.hypot(x,y),1e-3)*F/dd); th=np.arctan2(y,x)
    rk=rank(); kk=np.floor(rk/246*CIRC)-6; rr=np.maximum(tl.LAM*(kk+.25+tl.OM*Tw(t)/(2*np.pi))*266.7,.4)      # crest number kk of the first wave, 1080p units
    v=np.array([sm((u-.40-.20*k/246.)/.40) for k in rk])[:,None]; rad=rad*(1-v)+np.log(rr)[:,None]*v; tw=np.unwrap(th,axis=1); full=np.sign(tw[:,-1]-tw[:,0])[:,None]; reg=tw[:,:1]+full*np.arange(NS)/NS*2*np.pi; th=tw*(1-v)+reg*v      # a thread keeps its angle round the axis: it never crosses the middle
    rho=np.exp(rad); dn=np.maximum(dd*(1-v)+4.*v,.05); X=C+(rho*np.cos(th)*dn/F)[...,None]*r+(rho*np.sin(th)*dn/F)[...,None]*up+dn[...,None]*f
    w=.0125*(1+1.2*ramp(t,.5,2.4))*(1-.55*g); ax=np.hypot(P[...,0],P[...,2]); w=w*(1-(1-np.minimum(1.,.22+.60*ax))*g); w=w*(1-v)+v*(.95*4./F); return X,w,v[:,0],(C,r,up,f,F),g
# ---- the knot
_vb=[None]
def vboy():
    """places v of the 246 lines on the knot, evenly over the surface"""
    if _vb[0] is None: P=tl.fit(tl.boy(97,900)); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=1),axis=-1).mean(0))]); _vb[0]=np.interp(np.arange(247)/246*s[-1],s,np.arange(900)/899.)
    return _vb[0]
NOW=[0.]
def xm(): return s3((NOW[0]-Z["X"][0])/(Z["X"][1]-Z["X"][0])) if "X" in Z else 0.
def sheet(T,nu=NS+1,sub=1):
    """the form of clock T (tl.main_local), sampled along the lines: nu x (246*sub+1) x 3, size 1"""
    if xm(): k=xm(); A,B=tl._form('enn',nu,420,T),tl._form('boy',nu,420,T); P=A*(1-k)+B*k; q=lambda X:math.sqrt(float((X[::4,::4]**2).sum(-1).mean())); P=P*min(1.45,(q(A)*(1-k)+q(B)*k)/q(P)); T=15.9+.6*k      # both are pictures of the same disc: ring for ring, ray for ray
    else: P=tl.main_local(min(T,16.6),nu,420)
    ve=np.interp(np.arange(246*sub+1)/(246.*sub),np.arange(247)/246.,vboy()); k=ramp(T,15.9,16.5); v=(np.linspace(0,1,246*sub+1)*(1-k)+ve*k)*419; a=np.clip(v.astype(int),0,418); w=(v-a)[None,:,None]; return P[:,a]*(1-w)+P[:,a+1]*w
def grow(t):
    k0,k1,k2,k3=Z['kn']
    if 'G' in Z: return math.exp(hermite([(a,math.log(b)) for a,b in Z['G']],t))
    return math.exp(hermite([(k0,0.),(k0+.55,.08),(k1-.45,math.log(3.4)),(k1,math.log(7.5)),(k1+.5,math.log(10.5))],t))
LAG=np.random.default_rng(4).random(246)*.06+.94*np.arange(246)[::-1]/246
def kcam(t):
    k0,k1,k2,k3=Z['kn']; tau=Z['tau']-(k3-t); C1,_,_,f1,F1=R.cam(max(tau,1.0)); C0,_,_,f0,F0=tl.cam(16.0); z0=1. if 'G' in Z else ZOOM(16.0); g=ramp(t,Z.get('cs',k0+.3),k2+.35); r,u,f=basis(f0*(1-g)+f1*g); return C0*(1-g)+C1*g,r,u,f,math.exp(math.log(F0*z0)*(1-g)+math.log(F1)*g)
ZM=[(8.6,1.),(9.6,1.),(10.4,1.10),(11.3,1.42),(12.2,1.52),(13.2,1.34),(14.5,1.42),(15.6,1.50),(17.,1.50)]
def ZOOM(T): return float(hermite(ZM,T))
def turn(t):
    k0=Z['kn'][0]; T=min(Tw(t),16.6); M,s=tl.main_pose(T)
    k=xm()
    if k: c=lambda i:tl.FORMS[3][i]*(1-k)+tl.FORMS[6][i]*k; z=tl.spline(T,[(k_,q) for a,b,n,x,y,q_,s_ in tl.FORMS[1:] for k_,q in((a,q_[0]),(b,q_[1]))])[0]; M,s=tl.ry(c(4)*tl.D2R)@tl.rx(c(3)*tl.D2R)@tl.rz(z*tl.D2R),c(6)
    if 'S' in Z: return tl.rx(hermite([(q[0],q[2]) for q in Z['S']],t)*tl.D2R)@M@tl.rz(hermite([(q[0],q[1]) for q in Z['S']],t)*tl.D2R),s
    x=max(0.,t-k0-.35); return M@tl.rz(1.5*x*x/(x+.35)),s
def skin(t,nu=NS+1,sub=1):
    NOW[0]=t; M,s=turn(t); return sheet(Tw(t),nu,sub)@M.T*(s*grow(t))
_a=[None]
def al(Q):
    if _a[0] is None:
        t=Z['kn'][2]+.35; P=skin(t)[:-1,:-1].transpose(1,0,2)/grow(t)*4.; q0,_,_=R.rings(Z['tau']-.6); E=np.array([[[((np.roll(q0[n][::d],s,0)-P[n])**2).sum() for s in range(0,NS,6)] for d in(1,-1)] for n in range(246)]); d=int(E.min(2).sum(0).argmin()); o=np.zeros(246,int); k=NS//6
        # one direction for all, and neighbours begin at neighbouring points: the net opens like one cloth
        J=np.minimum(np.abs(np.arange(k)[:,None]-np.arange(k)[None]),k-np.abs(np.arange(k)[:,None]-np.arange(k)[None]))**2*E.mean()*.03; c=E[0,d]; bk=[]
        for n in range(1,246): m=c[None]+J; bk.append(m.argmin(1)); c=m.min(1)+E[n,d]
        o[-1]=c.argmin()
        for n in range(244,-1,-1): o[n]=bk[n][o[n+1]]
        _a[0]=[(0,int(x)*6,(1,-1)[d]) for x in o]
    return np.stack([np.roll(Q[n][::d],s,0) for n,(_,s,d) in enumerate(_a[0])])
def knot(t):
    """threads NR x NS x 3, thickness per thread, fill of the skin 1..0, how loose 0..1, camera"""
    k0,k1,k2,k3=Z['kn']; tau=Z['tau']-(k3-t); P=skin(t); B=(P[:-1,:-1]+P[:-1,1:]).transpose(1,0,2)/2; mo=np.array([sm((t-k2-.30*q)/(k3-k2-.30)) for q in LAG])[:,None,None]
    if t>k2: Q,_,_=R.rings(tau); B=B*(1-mo)+al(Q)*mo
    gap=.62/246*2.2*tl.FORMS[-1][-1]*grow(t); w1=.0125*(1+1.2*ramp(tau,.5,2.4)); w0=min(.30*gap,.030); w=np.maximum(w0*(1-mo[:,0,0])+w1*mo[:,0,0],0); return B,w,(cl(hermite(Z['Fl'],t)) if 'Fl' in Z else 1-ramp(t,k0,k0+.75)),mo[:,0,0],kcam(t)
