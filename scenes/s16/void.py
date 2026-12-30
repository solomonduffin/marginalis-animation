"""s16 version 4, the void: the 15 seconds of mathematics without the Fool. Pure numpy, read by Blender (render_void.py) and by scene.py (waves). t = scene second.
THE IDEA: the same 246 threads run through everything. They are the linked rings (rings.py), turn flat round the axis and are the circles of the first wave; they are the engraved lines of every form (disc, saddle, spiral, Enneper, knot); they come loose and are the linked rings again, and then the wings.
dive(t) 1.3 to 3.45: the lens sinks into the hole of the ring torus. | waves: light, scene.py. | form(t) RISE to LOOSE1: the net."""
import numpy as np, math, tl, rings as R
from tl import cl,sm,s3,ramp
NR,NS=R.NR,R.NS; NU=864; NT=288; SUB=2      # places round the skin, points on a thread
RG,DV=1.30,3.45                 # end of the first rings (inner clock runs 1:1), end of the dive
W=[(3.45,6.05),(4.3,7.0),(5.2,8.35),(6.1,9.45),(7.2,10.6)]      # scene second -> clock of the waves (tl.sources)
RISE=(5.05,5.95)                # the relief rises out of the dots: first the summits, at last the valleys
WAVEOUT=(5.45,6.0)              # the light goes out in it
SHRINK=(6.25,7.05); RAD0,RAD1=4.75,2.25      # the plane tips away, its rim draws in
SADDLE=(6.70,7.25); BEND=(7.40,8.45)         # it closes to the saddle; the saddle opens and bends into the spiral without stretching
ENN=(8.72,9.22); BOY=(9.90,11.20)           # Enneper; then, ring for ring, the knot (both are pictures of the same disc)
LOOSE0,LOOSE1=11.25,12.80; TAU,TRATE=1.80,1.4545      # the lines come loose, and are the rings of v5 at its inner second TAU, at the speed they have there (early() in scene.py)
# pose of the net: tilt x, lean y, turn round its own axis z (degrees), size, place on the screen (1080p units, at the depth of the axis)
POSE=[(5.0,90,0,0,1.,0,0),(6.0,90,0,0,1.,0,0),(6.55,68,-4,6,1.,0,10),(7.1,34,-12,24,2.1,0,10),(7.6,24,-14,50,2.2,0,10),(8.3,13,-10,104,2.35,0,0),(8.8,16,-24,146,2.42,0,0),(9.25,38,-52,180,2.45,0,0),(9.7,40,-55,216,2.75,60,50),(10.0,42,-52,245,3.7,230,50),(10.4,49,-32,280,5.2,250,-60),(10.7,55,-14,304,6.0,170,-170),(11.0,58,0,322,7.0,30,-235),(11.3,59,12,338,8.0,-90,-285),(12.0,60,20,358,9.0,-130,-320),(12.9,60,20,374,9.2,-130,-320)]
FULL=[(5.,1.),(9.9,1.),(10.35,.45),(10.8,.0)]      # how much plaster there is between ALL the lines ..
CUT3=[(5.9,1.),(6.6,.45),(7.4,.18),(9.9,.0)]        # .. and between every third pair: these are the engraver's grooves on the forms before that
def even(u,a=.2):
    """soft at both ends, one even speed between: nothing rushes in the middle"""
    u=cl(u); k=1/(2*a*(1-a)); return k*u*u if u<a else 1-k*(1-u)**2 if u>1-a else (u-a/2)/(1-a)
def hermite(K,t):
    """monotone and smooth"""
    a=np.array([q[0] for q in K],float); b=np.array([q[1] for q in K],float); m=np.diff(b)/np.diff(a); d=np.zeros(len(a)); mm=m[:-1]*m[1:]; d[1:-1]=np.where(mm>0,2*mm/np.where(mm>0,m[:-1]+m[1:],1.),0.); d[0],d[-1]=m[0],m[-1]
    if t<a[0]: return float(b[0]+d[0]*(t-a[0]))
    if t>a[-1]: return float(b[-1]+d[-1]*(t-a[-1]))
    i=int(np.clip(np.searchsorted(a,t,'right')-1,0,len(m)-1)); h=a[i+1]-a[i]; x=(t-a[i])/h; return float((2*x**3-3*x*x+1)*b[i]+(x**3-2*x*x+x)*h*d[i]+(3*x*x-2*x**3)*b[i+1]+(x**3-x*x)*h*d[i+1])
def Tw(t): return hermite(W,t)
def basis(f): f=f/np.linalg.norm(f); r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); return r,np.cross(r,f),f
def up2(P):
    """twice the points on closed threads"""
    M=(9*(P+np.roll(P,-1,1))-np.roll(P,1,1)-np.roll(P,-2,1))/16; return np.stack([P,M],2).reshape(P.shape[0],-1,3)
# ------------------------------------------------------------------ the way into the hole
END=-.62      # how far the lens goes: just before the narrowest place of the hole
CIRC=22; soft=lambda d:.18*np.logaddexp(0.,d/.18)
_rk=[None]
def rank():
    """order of the rings by their size on the screen at the end of the way"""
    if _rk[0] is None: P=R.hopf(0.); q=P-[0,END,0]; _rk[0]=np.argsort(np.argsort(np.log(np.hypot(q[...,0],q[...,2])/soft(q[...,1])).mean(1)))
    return _rk[0]
def dive(t):
    """threads in the world NR x NT x 3, thickness NR x NT, light per ring (0 plaster .. 1 a line of light), camera (C,r,u,f,F), how far in"""
    a,b=RG,DV; u=cl((t-a)/(b-a)); g=s3(cl(u/.72)); C0,_,_,f,F=R.cam(min(t,a)); A=-.62*np.pi*(1-s3(cl((t+.45)/2.75))); P=up2(R.hopf(A,.02*math.sin(t*1.3))); an=.16*t*(1-ramp(t,a,a+1.0)); c,s=math.cos(an),math.sin(an); P=np.stack([c*P[...,0]-s*P[...,2],P[...,1],s*P[...,0]+c*P[...,2]],-1)*(1+.04*ramp(t,0,2.))
    C=C0*(1-g)+np.array([0,END,0])*g; r,up,f=basis(f*(1-g)+np.array([0,1.,0])*g); F=F*(1-g)+1150*g; q=P-C; d=q@f; x,y=q@r,q@up; dd=soft(d); rad=np.log(np.maximum(np.hypot(x,y),1e-3)*F/dd); th=np.arctan2(y,x)
    rk=rank(); kk=np.floor(rk/246*CIRC)-6; rr=np.maximum(tl.LAM*(kk+.25+tl.OM*Tw(t)/(2*np.pi))*266.7,.4)      # crest number kk of the first wave, 1080p units
    v=np.array([sm((u-.40-.20*k/246.)/.40) for k in rk])[:,None]; rad=rad*(1-v)+np.log(rr)[:,None]*v; tw=np.unwrap(th,axis=1); full=np.sign(tw[:,-1]-tw[:,0])[:,None]; reg=tw[:,:1]+full*np.arange(NT)/NT*2*np.pi; th=tw*(1-v)+reg*v      # a thread keeps its angle round the axis: it never crosses the middle
    rho=np.exp(rad); dn=np.maximum(dd*(1-v)+4.*v,.05); X=C+(rho*np.cos(th)*dn/F)[...,None]*r+(rho*np.sin(th)*dn/F)[...,None]*up+dn[...,None]*f
    ax=np.hypot(P[...,0],P[...,2]); w=.0125*(1+1.2*ramp(t,.5,2.4))*(1-(1-np.minimum(1.,.22+.60*ax))*g); w=w*(1-v)+v*(.95*4./F); fa=np.clip(((P-[0,0,0])[...,1]+C0[1]*0)/9.+.5,0,1); return X,w,v[:,0],(C,r,up,f,F),g,fa
# ------------------------------------------------------------------ the net
_vb=[None]
def vboy():
    """places v of the lines on the knot, evenly over the surface"""
    if _vb[0] is None: P=tl.fit(tl.boy(97,900)); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=1),axis=-1).mean(0))]); _vb[0]=np.interp(np.arange(247)/246*s[-1],s,np.arange(900)/899.)
    return _vb[0]
def psi(x,y,t):
    """the three waves together, -1 .. 1: the same crests as the light of scene.py"""
    P,A=tl.sources(Tw(t)); h=0
    for (a,b),k in zip(P,A): h=h+k*np.sin(2*np.pi*np.sqrt((x-a)**2+(y-b)**2+.0025)/tl.LAM-tl.OM*Tw(t))
    return h/sum(A)
def disc(t,nu,v):
    """plane relief, NU x NV x 3 in the plane x,y; and psi for the rising"""
    u=np.linspace(0,1,nu)[:,None]; a=2*np.pi*(u+tl.SEAM); Rm=RAD0+(RAD1-RAD0)*ramp(t,*SHRINK); r=.02+(Rm-.02)*v[None]; x,y=r*np.cos(a),r*np.sin(a); h=psi(x,y,t); e=1-np.clip((r-Rm+.30)/.30,0,1)**2; return np.stack([x,y,.080*h*e/(1+.10*r)*(1-.25*ramp(t,*SHRINK))],-1),h
_fc={}
def unit(n,nu,nv=420):
    k=(n,nu)
    if k not in _fc: _fc[k]=tl.fit(dict(enn=tl.enneper,boy=tl.boy)[n](nu,nv))
    return _fc[k]
def at_v(P,v):
    x=np.clip(v,0,1)*(P.shape[1]-1); a=np.clip(x.astype(int),0,P.shape[1]-2); w=(x-a)[None,:,None]; return P[:,a]*(1-w)+P[:,a+1]*w
def mixf(A,B,k):
    """from one form to the next; it keeps its size on the way"""
    if k<=0: return A
    if k>=1: return B
    M=A*(1-k)+B*k; q=lambda X:math.sqrt(float((X[::4,::4]**2).sum(-1).mean())); return M*min(1.45,(q(A)*(1-k)+q(B)*k)/q(M))
def net(t,nu,sub):
    """the skin nu x (246 sub+1) x 3 in its own axes and size, and how high every point lies (psi, only while it is a disc)"""
    n=246*sub+1; v=np.linspace(0,1,n); vb=np.interp(v,np.arange(247)/246.,vboy()); S=hermite([(q[0],q[4]) for q in POSE],t); h=None; ks,ke=(ramp(t,*q,0,1,s3) for q in(SADDLE,ENN)); kb=ramp(t,*BOY,0,1,even); vv=v*(1-kb)+vb*kb
    if ks<1: D,h=disc(t,nu,v)
    if ks>0 and ke<1: K=at_v(tl.fit(tl.catenoid(nu,420,ramp(t,*BEND,math.pi/2,0.,s3))),v)*S; P=mixf(D,K,ks) if ks<1 else K
    elif ks<=0: P=D
    if ke>0:
        E=at_v(unit('enn',nu),vv)*S; E=mixf(E,at_v(unit('boy',nu),vv)*S,kb); P=mixf(P,E,ke) if ke<1 else E
    return P,h
def pose(t): x,y,z=(hermite([(q[0],q[i]) for q in POSE],t) for i in(1,2,3)); return tl.ry(y*tl.D2R)@tl.rx(x*tl.D2R)@tl.rz(z*tl.D2R)
CAM0=np.array([0,-12.,0]); F0=3200.
def shift(t): return np.array([hermite([(q[0],q[5]) for q in POSE],t)*12/F0,0.,-hermite([(q[0],q[6]) for q in POSE],t)*12/F0])
def cam(t):
    """still until the lines come loose, then it goes over into the camera of the rings"""
    C1,_,_,f1,F1=R.cam(max(TAU-TRATE*(LOOSE1-t),.6)); g=ramp(t,LOOSE0+.25,LOOSE1-.12); r,u,f=basis(np.array([0,1.,0])*(1-g)+f1*g); return CAM0*(1-g)+C1*g,r,u,f,math.exp(math.log(F0)*(1-g)+math.log(F1)*g)
def skin(t,nu=NU+1,sub=SUB): P,h=net(t,nu,sub); return P@pose(t).T+shift(t),h
LAG=np.random.default_rng(4).random(246)*.06+.94*np.arange(246)[::-1]/246
def loose(t): return np.array([sm((t-LOOSE0-.42*(LOOSE1-LOOSE0)*q)/(.58*(LOOSE1-LOOSE0))) for q in LAG])
_a=[None]
def al(Q):
    """the rings numbered so that the net opens like one cloth: one direction for all, neighbours begin at neighbouring points. Q: NR x NT x 3"""
    if _a[0] is None:
        t=LOOSE0+.35; P,_=skin(t,NS+1,1); P=(P[:-1,:-1]+P[:-1,1:]).transpose(1,0,2)/2; P=(P-P.mean((0,1)))/hermite([(q[0],q[4]) for q in POSE],t)*6.; q0,_,_=R.rings(TAU-.9); E=np.array([[[((np.roll(q0[n][::d],s,0)-P[n])**2).sum() for s in range(0,NS,6)] for d in(1,-1)] for n in range(246)]); d=int(E.min(2).sum(0).argmin()); k=NS//6; o=np.zeros(246,int)
        J=np.minimum(np.abs(np.arange(k)[:,None]-np.arange(k)[None]),k-np.abs(np.arange(k)[:,None]-np.arange(k)[None]))**2*E.mean()*.03; c=E[0,d]; bk=[]
        for n in range(1,246): m=c[None]+J; bk.append(m.argmin(1)); c=m.min(1)+E[n,d]
        o[-1]=c.argmin()
        for n in range(244,-1,-1): o[n]=bk[n][o[n+1]]
        _a[0]=[(int(x)*6*(NT//NS),(1,-1)[d]) for x in o]
    return np.stack([np.roll(Q[n][::d],s,0) for n,(s,d) in enumerate(_a[0])])
def see(t): return ramp(t,LOOSE0-.15,LOOSE0+.50,0,1,even)      # the dark skin turns to glass: the lines of the far side shine through, one layer after the other
def thr(t): return 1.0-2.05*ramp(t,*RISE,0,1,lambda u:cl(u)**.9)      # so high must a point lie to be plaster already
def form(t):
    """skin P NU+1 x n x 3, what of it is not there (0..1, cut at .5), threads B NR x NT x 3, thickness NR x NT, fill between the lines, how loose per thread, camera"""
    P,h=skin(t); st=NU//NT; B=(P[:-1:st,:-1:SUB]+P[:-1:st,1::SUB])/2 if SUB==1 else P[:-1:st,1::SUB]; B=B.transpose(1,0,2).copy(); mo=loose(t); gone=np.zeros(P.shape[:2]) if h is None else np.clip((thr(t)-h)*2+.5,0,1); on=1-gone[:-1:st,1::SUB].T if h is not None else np.ones(B.shape[:2])
    gap=np.linalg.norm(P[::st*4,SUB::SUB]-P[::st*4,:-SUB:SUB],axis=-1).mean(0); w=np.minimum(.26*gap,.024)[:,None]*np.clip(on*2-1,0,1)
    if t>LOOSE0-.15: tau=TAU-TRATE*(LOOSE1-t); Q,_,_=R.rings(tau); m=mo[:,None,None]; B=B*(1-m)+al(up2(Q))*m; w1=.0125*(1+1.2*ramp(tau,.5,2.4)); w=w*(1-m[...,0])+w1*m[...,0]; C=cam(t)[0]; P=C+(P-C)*(1+.05*ramp(t,LOOSE0-.15,LOOSE0+.25))      # the skin steps back along the line of sight, so that no thread sinks into it
    seg=np.linalg.norm(np.roll(B,-1,1)-B,axis=-1); far=seg>6*np.median(seg,axis=1)[:,None]; far=far|np.roll(far,1,1); w=np.where(far,0.,w); return P,gone,B,w,(float(np.clip(hermite(FULL,t),0,1)),float(np.clip(hermite(CUT3,t),0,1))),mo,cam(t)      # an open form: no thread runs across the gap
