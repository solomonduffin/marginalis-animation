"""s16 version 4, the void: the 15 seconds of mathematics without the Fool. Pure numpy, read by Blender (render_void.py) and by scene.py (waves). t = scene second.
THE IDEA: the same 246 threads run through everything. They are the linked rings (rings.py), turn flat round the axis and are the circles of the first wave; they are the engraved lines of every form (disc, saddle, spiral, Enneper, knot); they come loose and are the linked rings again, and then the wings.
dive(t) 1.3 to 3.45: the lens sinks into the hole of the ring torus. | waves: light, scene.py. | form(t) RISE to LOOSE1: the net."""
import numpy as np, math, tl, rings as R
from tl import cl,sm,s3,ramp
NR,NS=R.NR,R.NS; NU=1152; NT=576; SUB=2      # places round the skin, points on a thread
RG,DV=1.10,3.45                 # end of the first rings (inner clock runs 1:1), end of the way into the waves
W=[(3.45,6.05),(4.3,7.0),(5.2,8.35),(6.1,9.45),(7.2,10.6)]      # scene second -> clock of the waves (tl.sources)
RISE=(5.05,5.95)                # the relief rises out of the dots: first the summits, at last the valleys
WAVEOUT=(5.45,6.0)              # the light goes out in it
SHRINK=(6.00,6.85); RAD0,RAD1=4.75,2.25      # the plane tips away, its rim draws in
SADDLE=(6.42,7.32); BEND=(7.40,8.45)         # it closes to the saddle; the saddle opens and bends into the spiral without stretching
ENN=(8.72,9.22); BOY=(9.90,11.20)           # Enneper; then, ring for ring, the knot (both are pictures of the same disc)
LOOSE0,LOOSE1=11.25,12.80; TAU,TRATE=1.80,1.4545
SLOW=[(11.25,11.25),(12.75,11.95),(13.9,12.30)]      # scene second -> clock of the loosening (it was once over in half a second): the net opens slowly, over the whole frame
GROW=(11.3,12.9)                                      # the lens goes on in all the while
FOLD=(12.50,13.88); LAYT=1.05; SWIRL=1.1                # the threads leave the net and lie down as the lines of the being, all wings together
END6=15.40                                            # from here on the pictures of version 3 (v5)
WK=[(1.0,19.55),(3.4,19.90),(4.9,20.17),(5.25,20.25),(5.95,20.86)]      # inner second -> plaster clock of the wings: they are large from the start (in v5 they come one pair after the other)      # the lines come loose, and are the rings of v5 at its inner second TAU, at the speed they have there (early() in scene.py)
# pose of the net: tilt x, lean y, turn round its own axis z (degrees), size, place on the screen (1080p units, at the depth of the axis)
POSE=[(5.0,90,0,0,1.,0,0),(5.80,90,0,0,1.,0,0),(6.3,68,-4,6,1.,0,10),(7.1,34,-12,24,2.1,0,10),(7.6,24,-14,56,2.2,0,10),(8.3,13,-10,174,2.35,0,0),(8.8,16,-24,268,2.42,0,0),(9.3,38,-52,363,2.45,0,0),(9.7,40,-55,396,2.75,60,50),(10.0,42,-52,425,3.7,230,50),(10.4,49,-32,460,5.2,250,-60),(10.7,55,-14,484,6.0,170,-170),(11.0,58,0,502,7.0,30,-235),(11.3,59,12,518,8.0,-90,-285),(12.0,60,20,538,9.0,-130,-320),(12.9,60,20,554,9.2,-130,-320)]
FULL=[(5.,1.),(8.50,1.),(8.80,.0),(9.14,.0),(9.48,1.),(9.9,1.),(10.35,.45),(10.8,.0)]      # how much plaster there is between ALL the lines ..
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
def up(P,n):
    while P.shape[1]<n: P=up2(P)
    return P
def up2(P):
    """twice the points on closed threads"""
    M=(9*(P+np.roll(P,-1,1))-np.roll(P,1,1)-np.roll(P,-2,1))/16; return np.stack([P,M],2).reshape(P.shape[0],-1,3)
# ------------------------------------------------------------------ the way into the hole
CIRC=22; soft=lambda d:.18*np.logaddexp(0.,d/.18)
TURN=[(0.,-.40),(.6,-.32),(1.1,-.19),(1.6,-.05),(1.95,0.),(2.6,0.)]      # radians through the fourth direction: from the first picture we look nearly along its axis
OP0=.92      # already in the first picture the torus is more than half open
EYE=8.6; HOLE=235.      # how near the lens stands on the axis; the hole of the ring torus on the screen while the circles lie down (1080p units, radius)
OA=np.array([.44,.46,.50,.55,.60,.65]); OS=np.array([1.,1.22,1.55,2.0,2.7,3.6])      # the open torus: half angle and size of each shell. No tight hole: every shell is wide, one round the other
def hopf_open(A,breath,q):
    """R.hopf, and with q -> 1 it opens wide round its axis"""
    sh=np.array([f[0] for f in R.FB]); a=(np.array([f[2] for f in R.FB])*(1-q)+OA[sh]*q)[:,None]+breath; f=np.array([f[3] for f in R.FB])[:,None]; z1=np.cos(a)*np.exp(1j*(R._pf+f)); z2=np.sin(a)*np.exp(1j*R._pf)*np.ones_like(f)
    x1,y1,x2,y2=z1.real,z1.imag,z2.real,z2.imag; c,s=math.cos(A),math.sin(A); x1,y2=c*x1-s*y2,s*x1+c*y2; y1,x2=c*y1-s*x2,s*y1+c*x2
    d=np.maximum(1-y2,1e-4); P=np.stack([x1/d,x2/d,y1/d],-1)*R.SC; r=np.linalg.norm(P,axis=-1,keepdims=True); P=P/np.sqrt(1+(r/R.R0)**2)*(1+(OS[sh]-1)*q)[:,None,None]
    d=np.concatenate([np.zeros((NR,1)),np.cumsum(np.linalg.norm(np.diff(P,axis=1),axis=-1),1)],1); g=np.arange(NT)/NT; return np.stack([np.stack([np.interp(g*d[n,-1],d[n],P[n,:,k]) for k in range(3)],-1) for n in range(NR)])
def _open(t):
    a=RG; A0=hermite(TURN,t)      # it never stands on its other axis, where the hole is small
    P=hopf_open(A0,.02*math.sin(t*1.3),OP0+(1-OP0)*ramp(t,a,a+.46)); an=.16*t; c,s=math.cos(an),math.sin(an); P=np.stack([c*P[...,0]-s*P[...,2],P[...,1],s*P[...,0]+c*P[...,2]],-1)*(1+.04*ramp(t,0,2.))
    g=.35+.65*ramp(t,.15,1.90); C0,_,_,f,F=R.cam(min(t,a)); C=C0*(1-g)+np.array([0,-EYE,0])*g; r,up,f=basis(f*(1-g)+np.array([0,1.,0])*g); return P,(C,r,up,f,F),g
_rk=[None]
def rank():
    """order of the rings by their size on the screen when we stand on the axis"""
    if _rk[0] is None: P,(C,r,u,f,F),_=_open(2.05); q=P-C; _rk[0]=np.argsort(np.argsort(np.log(np.hypot(q@r,q@u)/soft(q@f)).mean(1)))
    return _rk[0]
def dive(t):
    """threads in the world NR x NT x 3, thickness NR x NT, light per ring (0 plaster .. 1 a line of light), camera (C,r,u,f,F), how far on the axis, how far away.
    The ring torus opens wide while it turns towards us (never a small dark hole with folds round it); from there its threads lie down one by one as flat circles, the innermost first; the empty middle closes by them (H)"""
    P,(C,r,up,f,F),g=_open(t); q=P-C; d=q@f; x,y=q@r,q@up; dd=soft(d); rad=np.log(np.maximum(np.hypot(x,y),1e-3)*F/dd); th=np.arctan2(y,x)
    rk=rank(); kk=np.floor(rk/246*CIRC)-6; r0=np.maximum(tl.LAM*(kk+.25+tl.OM*Tw(t)/(2*np.pi))*266.7,.4); rr=np.sqrt(r0**2+(HOLE*(1-ramp(t,2.30,3.38)))**2)      # crest number kk of the first wave, 1080p units
    v=np.array([sm((t-1.98-.72*k/246.)/.62) for k in rk])[:,None]; rad=rad*(1-v)+np.log(rr)[:,None]*v; tw=np.unwrap(th,axis=1); full=np.sign(tw[:,-1]-tw[:,0])[:,None]; reg=tw[:,:1]+full*np.arange(NT)/NT*2*np.pi; th=tw*(1-v)+reg*v      # a thread keeps its angle round the axis: it never crosses the middle
    rho=np.exp(rad); dn=np.maximum(dd*(1-v)+4.*v,.05); X=C+(rho*np.cos(th)*dn/F)[...,None]*r+(rho*np.sin(th)*dn/F)[...,None]*up+dn[...,None]*f
    w=.0125*(1+1.2*ramp(t,.5,2.4)); q_=.5+.5*ramp(t,RG,RG+.42); w=w*(1-q_)+.0052*q_; w=np.minimum(w,1.75*dd/F); w=w*(1-v)+v*(.95*4./F); fa=np.clip((q@f-float(-C@f))/9.+.5,0,1); return X,np.repeat(w,NT,1) if w.shape[1]==1 else w,v[:,0],(C,r,up,f,F),g,fa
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
    if k not in _fc: _fc[k]=tl.fit(dict(enn=tl.enneper,boy=tl.boy)[n](nu,nv))*np.array([-1.,-1.,1.])      # turned by half a turn: the spiral before them turns that much further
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
def slow(t): return hermite(SLOW,t) if t>LOOSE0 else t
def inner(t): return hermite(EARLY,t)
EARLY=[(12.625,1.545),(13.5,2.818),(13.75,3.182),(14.0,3.545),(14.25,3.905),(14.375,4.072),(14.5,4.226),(14.625,4.369),(14.75,4.5),(15.0,4.75),(15.25,5.0),(15.5,5.25)]      # early(t-SHIFT) of scene.py
def wings(ti): return hermite(WK,ti)
def cam(t):
    """still until the net opens (only the lens goes on in), then it goes over into the camera of the being"""
    C1,_,_,f1,F1=R.cam(max(inner(t),1.5)); g=ramp(t,FOLD[0]+.18,FOLD[1]+.06,0,1,s3); r,u,f=basis(np.array([0,1.,0])*(1-g)+f1*g); return CAM0*(1-g)+C1*g,r,u,f,math.exp(math.log(F0*(1+.22*ramp(t,*GROW,0,1,s3)))*(1-g)+math.log(F1)*g)
def _net0(t):
    P,_=skin(t); st=NU//NT; B=P[:-1:st,1::SUB].transpose(1,0,2); m=loose(t)[:,None,None]; Q,_,_=R.rings(TAU-TRATE*(LOOSE1-slow(t))); return B*(1-m)+al(up(Q,NT))*m
def skin(t,nu=NU+1,sub=SUB): P,h=net(t,nu,sub); return P@pose(t).T+shift(t),h
LAG=np.random.default_rng(4).random(246)*.06+.94*np.arange(246)[::-1]/246
def loose(t):
    t=slow(t); return np.array([sm((t-LOOSE0-.42*(LOOSE1-LOOSE0)*q)/(.58*(LOOSE1-LOOSE0))) for q in LAG])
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
def glass(t): return ramp(t,8.45,8.80)*(1-ramp(t,9.14,9.48))      # spiral to Enneper: the plaster draws back into the threads, there is nothing between them while the form goes through itself, and it runs in again
def see(t): return ramp(t,LOOSE0-.15,LOOSE0+.50,0,1,even)      # the dark skin turns to glass: the lines of the far side shine through, one layer after the other
_x=[None]
def place(n):
    """how late thread n leaves for its place: the eye first, then all wings together"""
    a=R.AS[n]; return .0+.10*R._r[n] if a[0]=='e' else .45 if a[0]=='h' else .16+.10*a[2]+.022*(11-a[4])+.12*R._r[n]
def folded(t): return np.array([sm((t-FOLD[0]-(FOLD[1]-FOLD[0]-LAYT)*min(1.,place(n)/.72))/LAYT) for n in range(NR)])
def lines(t,S,k):
    """from the open net S to the lines of the being. k per thread; while they fly the whole turns: they wind themselves in"""
    ti=inner(t)
    if _x[0] is None:
        X=R.targets(wings(inner(FOLD[1]))); Q=_net0(FOLD[0]+.45)[:,::NT//NS]; Q=Q-Q.mean((0,1)); Q=turn(Q,SWIRL*.6)*.5; o=[]
        for n in range(NR): e=np.array([[((np.roll(X[n][::d],s,0)-X[n].mean(0)-Q[n]+Q[n].mean(0))**2).sum() for s in range(NS)] for d in(1,-1)]); d,q=np.unravel_index(e.argmin(),e.shape); o.append((int(q),(1,-1)[d]))
        _x[0]=o
    X=up(np.stack([np.roll(x[::d],q,0) for x,(q,d) in zip(R.targets(wings(ti)),_x[0])]),NT); m=k[:,None,None]; c=CAM0+np.array([0,12.,0]); return turn(S-c,SWIRL*m[...,0])*(1-m)+c*(1-m)+X*m-np.array([0,1.2,0])*np.sin(np.pi*m)
def turn(P,a): c,s=np.cos(a),np.sin(a); return np.stack([c*P[...,0]-s*P[...,2],P[...,1],s*P[...,0]+c*P[...,2]],-1)
def thr(t): return 1.0-2.05*ramp(t,*RISE,0,1,lambda u:cl(u)**.9)      # so high must a point lie to be plaster already
def form(t):
    """skin P NU+1 x n x 3, what of it is not there (0..1, cut at .5), threads B NR x NT x 3, thickness NR x NT, fill between the lines, how loose per thread, camera"""
    P,h=skin(t); st=NU//NT; B=(P[:-1:st,:-1:SUB]+P[:-1:st,1::SUB])/2 if SUB==1 else P[:-1:st,1::SUB]; B=B.transpose(1,0,2).copy(); mo=loose(t); gone=np.zeros(P.shape[:2]) if h is None else np.clip((thr(t)-h)*2+.5,0,1); on=1-gone[:-1:st,1::SUB].T if h is not None else np.ones(B.shape[:2])
    gap=np.linalg.norm(P[::st*4,SUB::SUB]-P[::st*4,:-SUB:SUB],axis=-1).mean(0); w=np.minimum(.26*gap,.024)[:,None]*np.clip(on*2-1,0,1)
    if 8.45<t<9.48: a=glass(t); w=w*np.where(np.arange(NR)%4==2,1+.9*a,1-ramp(a,.25,1.))[:,None]*np.clip((np.arange(NR)/246.-.68*ramp(t,8.80,8.97)*(1-ramp(t,9.09,9.27)))/.06+.5,0,1)[:,None]      # 246 lines so close together still are a skin: every fourth stays, there is air between them; two thirds, the inner ones, stay away while the middle closes, until the front sheet covers it (no small hole)
    if t>LOOSE0-.15:
        u=slow(t); tau=TAU-TRATE*(LOOSE1-u); Q,_,_=R.rings(tau); m=mo[:,None,None]; B=B*(1-m)+al(up(Q,NT))*m; w1=.0125*(1+1.2*ramp(tau,.5,2.4)); w=w*(1-m[...,0])+w1*m[...,0]
        if P is not None: C=cam(t)[0]; P=C+(P-C)*(1+.05*ramp(t,LOOSE0-.15,LOOSE0+.25))      # the skin steps back along the line of sight, so that no thread sinks into it
        if t>FOLD[0]: k=folded(t); B=lines(t,B,k); a=k[:,None]; w=w*(1-a)+.0275*a; w=w*(1-.55*np.sin(np.pi*a)); q=np.array([.3 if R.AS[n][0]=="h" else 1. for n in range(NR)])[:,None]; ti=inner(t); w=np.maximum(w*(1-ramp(ti,R.FILL[0]+.75,R.FILL[1]+.10)*q),0)      # thin while they fly; when the plaster has run in they are gone (as in rings.py)
    seg=np.linalg.norm(np.roll(B,-1,1)-B,axis=-1); far=seg>6*np.median(seg,axis=1)[:,None]; far[:,:-1]&=t>LOOSE0-.15; far=far|np.roll(far,1,1); w=np.where(far&(t<FOLD[0]),0.,w); return P,gone,B,w,(float(np.clip(hermite(FULL,t),0,1)),float(np.clip(hermite(CUT3,t),0,1))),mo,cam(t)      # an open form: no thread runs across the gap
