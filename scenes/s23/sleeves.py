"""Whole sleeves, wrists and hands painted new for poses the painter never showed (men.py uses them): a tube along shoulder, elbow, cuff in the painter's own cloth, shaded from the upper left, with folds that start at the elbow, thin hatching along the form and a dark, broken rim; the wrist goes INTO the cuff, the fingers lie round the shaft.
All in canvas pixels; every function returns or changes a canvas rgba (0..255, alpha 0..1), RGB order is BGR as in cv2."""
import cv2,numpy as np,math
H,Wd=1880,3160
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
V2=lambda p:np.array(p,float)
def over(a,b): ab,aa=b[...,3:],a[...,3:]; o=ab+aa*(1-ab); return np.dstack([(b[...,:3]*ab+a[...,:3]*aa*(1-ab))/np.maximum(o,1e-4),o])
def blank(): return np.zeros((H,Wd,4),np.float32)
def noise(shape,s,seed): r=np.random.RandomState(seed); g=G(r.randn(*shape).astype(np.float32),s); return g/g.std()
BLUE=dict(base=(166,84,4),dark=(104,44,4),light=(206,122,44),hi=(206,136,104),rim=(66,34,12),spark=(224,206,190),n=1.)
RED=dict(base=(78,70,196),dark=(52,34,140),light=(112,108,216),hi=(120,196,226),rim=(40,30,84),spark=(110,200,232),n=1.7)
SKIN=dict(base=(122,150,188),dark=(56,74,112),light=(166,192,216),rim=(34,42,62))
def curve(S,E,Hd,r):
    """shoulder, elbow, hand as one line with a round elbow"""
    S,E,Hd=V2(S),V2(E),V2(Hd); a,b=S-E,Hd-E; la,lb=np.hypot(*a),np.hypot(*b); ra,rb=min(r,la*.8),min(r,lb*.8); p,q=E+a/la*ra,E+b/lb*rb; u=np.linspace(0,1,40)[:,None]; c=np.vstack([S+(p-S)*np.linspace(0,1,60)[:-1,None],(1-u)**2*p+2*u*(1-u)*E+u*u*q,q+(Hd-q)*np.linspace(0,1,60)[1:,None]]); s=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; n=int(s[-1]); t=np.linspace(0,s[-1],n); c=np.stack([np.interp(t,s,c[:,k]) for k in(0,1)],-1); return c,float(np.interp(1,[0,1],[0,s[59]+(s[98]-s[59])/2]))/s[-1]
def frame(c): t=np.gradient(c,axis=0); t=np.stack([np.convolve(np.pad(t[:,k],8,mode='edge'),np.ones(17)/17,'valid') for k in(0,1)],-1); t/=np.linalg.norm(t,axis=1)[:,None]; return t,np.stack([-t[:,1],t[:,0]],-1)
def tube(c,w,P,seed=1,cap=0,cloth=None,light=(-.55,-.83),bend=None,folds=(),end=7.,lines=26,rim=1.,cuff=True,r0=False,r1=False):
    """c: centre line, w: half width at every point; folds: [(u, side, reach, lean)] dark creases running in from the edge (side -1 or 1); end: how far the cuff line bows out; cap: length at the start that fades into the body"""
    n=len(c); t,N=frame(c); R=np.random.RandomState(seed); w=np.asarray(w,float); wob=np.convolve(np.pad(R.randn(n),20,mode='edge'),np.hanning(41)/np.hanning(41).sum(),'valid')*6*(w/40); wL,wR=w+wob,w-wob*.6
    x0,y0=np.maximum(0,np.floor(c.min(0)-w.max()-14)).astype(int); x1,y1=np.ceil(c.max(0)+w.max()+14).astype(int); x1,y1=min(Wd,x1),min(H,y1); Y,X=np.mgrid[y0:y1,x0:x1]; Q=np.stack([X.ravel(),Y.ravel()],-1).astype(np.float32); st=2; cc=c[::st].astype(np.float32); d=((Q[:,None]-cc[None])**2).sum(-1); i=d.argmin(1)*st; dv=Q-c[i]; v=(dv*N[i]).sum(1); a=(dv*t[i]).sum(1); u=i+a; ww=np.where(v>0,wR[i],wL[i]); q=v/ww; ds=np.sqrt(d.min(1)); rd=((i<=1)&r0)|((i>=n-3)&r1); inside=ww-np.where(rd,ds,np.maximum(np.abs(v),np.where((i<=1)|(i>=n-3),0,ds)))+.6*noise((y1-y0,x1-x0),2.6,seed+21).ravel()
    over_=np.where((i>=n-3)&(not r1),u-(n-1)-end*(1-q*q)*(1 if cuff else 0),-9.); sh=X.shape; q=q.reshape(sh); inside=inside.reshape(sh); over_=over_.reshape(sh); u=u.reshape(sh); al=np.clip(inside+.5,0,1)*np.clip(.5-over_,0,1)*(1. if r0 else np.where(u<-1,np.clip(1+(u+1)/6.,0,1),1.))
    if cap: al=al*np.clip((u+2)/cap,0,1)**.8
    nl=(N[i]@V2(light)).reshape(sh); lam=nl*np.clip(q,-1,1)*.95+.42*np.sqrt(np.clip(1-q*q,0,1))-.12; lam=G(lam.astype(np.float32),2.2)+.10*noise(sh,9,seed+3)
    k=np.clip(lam,0,1)[...,None]; m=np.clip(-lam*1.5,0,1)[...,None]; col=np.array(P['base'],np.float32)*(1-k*.62)+np.array(P['light'],np.float32)*k*.62; col=col*(1-m*.85)+np.array(P['dark'],np.float32)*m*.85
    if cloth is not None:          # the grain of his own cloth
        ch,cw=cloth.shape[:2]; tri=lambda z,L:np.abs(np.mod(z,2*(L-1))-(L-1)); col=col+cv2.remap(cloth,tri(u.astype(np.float32)+seed*37,cw).astype(np.float32),tri((q*w.mean()+200).astype(np.float32),ch).astype(np.float32),cv2.INTER_LINEAR)*1.25
    at=lambda uu,vv:(lambda j,k:(c[j]+N[j]*(vv*(wR[j] if vv>0 else wL[j])))-[x0,y0])(int(np.clip(uu*(n-1),0,n-1)),0)
    def stroke(pts,colr,wd,a,bl=.7,tap=False):
        nonlocal col
        z=np.zeros(sh,np.float32); p=np.array([at(*b) for b in pts]); m_=len(p)
        for j in range(m_-1): f=math.sin(math.pi*min(.96,max(.05,(j+.5)/(m_-1)))) if not tap else (1-(j+.5)/(m_-1))**.7*(1-.35*(j+.5)/(m_-1)); cv2.line(z,tuple(np.round(p[j]*16).astype(int)),tuple(np.round(p[j+1]*16).astype(int)),1.,max(1,int(round(wd*f))),cv2.LINE_AA,4)
        z=(G(z,bl)*a)[...,None]; col=col*(1-z)+np.array(colr,np.float32)*z
    s0=nl.ravel()[0] if 0 else float(np.median(nl)); lit=-1 if s0<0 else 1          # which side of the tube the light meets
    for j in range(lines):          # hatching along the form: pale on the lit side, dark on the other
        a0=R.uniform(.02,.86); l=R.uniform(.08,.22); v0=R.uniform(-.85,.85); dr=R.uniform(-.12,.12); on=v0*lit>-.05; stroke([(a0+l*z,v0+dr*z) for z in np.linspace(0,1,9)],P['hi'] if on and R.rand()<.55*P['n'] else P['light'] if on else P['dark'],R.uniform(1,2.6),R.uniform(.25,.6) if on else R.uniform(.3,.6))
    for uu,side,reach,lean in folds:
        L=[(uu+lean*z*z,side*(1.02-reach*z)) for z in np.linspace(0,1,14)]; stroke([(a_+.010,b_) for a_,b_ in L],P['light'],5,.6,1.3,True); stroke(L,P['dark'],7,.8,1.5,True); stroke(L,P['rim'],3.2,.5,.7,True)
    e=np.clip(1-inside/5.5,0,1)*rim*(.45+.35*np.clip(noise(sh,7,seed+9)*.6+.3,0,1)); e=e[...,None].clip(0,.85); col=col*(1-e)+np.array(P['rim'],np.float32)*e
    if cuff: h_=np.clip(1-np.abs(over_+4.5)/2.2,0,1)[...,None]*.55; col=col*(1-h_)+np.array(P['light'],np.float32)*h_; h_=np.clip(1-np.abs(over_+9)/1.8,0,1)[...,None]*.5; col=col*(1-h_)+np.array(P['dark'],np.float32)*h_
    for j in range(3): p=at(R.uniform(.1,.95),R.uniform(-.7,.7)); cv2.circle(col,tuple(np.round(p).astype(int)),1,tuple(float(b) for b in P['spark']),-1,cv2.LINE_AA) if 0 else col.__setitem__((slice(*[int(p[1]),int(p[1])+2]),slice(int(p[0]),int(p[0])+1)),np.array(P['spark'],np.float32)*.8+col[int(p[1]),int(p[0])]*.2)
    o=blank(); o[y0:y1,x0:x1]=np.dstack([col.clip(0,255),al]); return o
def sleeve(S,E,Hd,w=(40,37,25),P=BLUE,seed=1,cap=26,cloth=None,back=20,sharp=False,round0=False,**k):
    """returns [upper arm, forearm] back to front (one piece when the elbow is open), and the place and direction of the cuff. The cuff ends `back` px before the hand."""
    S,E,Hd=V2(S),V2(E),V2(Hd); f=(Hd-E)/np.hypot(*(Hd-E)); C_=Hd-f*back; a,b=S-E,C_-E; cr=a[0]*b[1]-a[1]*b[0]; inn=1 if cr<0 else -1          # the side on which the elbow closes
    if sharp:
        e=(E-S)/np.hypot(*(E-S)); c1,_=curve(S,(S+E)/2,E,20); w1=np.interp(np.linspace(0,1,len(c1)),(0,.35,1),(w[0],w[0]*.98,w[1])); up=tube(c1,w1,P,seed,cap,cloth,cuff=False,end=0,r1=True,folds=[(.62,-inn if 0 else inn,.9,-.18),(.78,inn,1.1,-.10),(.90,inn,.8,.02),(.3,inn,.7,.2)],**k)
        c2,_=curve(E,(E+C_)/2,C_,20); w2=np.interp(np.linspace(0,1,len(c2)),(0,.3,1),(w[1]*.98,w[1]*.95,w[2])); lo=tube(c2,w2,P,seed+5,0,cloth,r0=True,folds=[(.13,-inn if 0 else inn,1.0,.16),(.05,inn,1.2,.06),(.26,inn,.75,.22),(.80,-inn,.6,.08)],**k); return [up,lo],C_,f
    c,ue=curve(S,E,C_,70); w1=np.interp(np.linspace(0,1,len(c)),(0,ue*.5,ue,min(.97,ue+.12),1),(w[0],w[0]*.98,w[1],w[1]*.94,w[2])); return [tube(c,w1,P,seed,cap,cloth,folds=[(ue-.02,inn,1.25,.03),(ue-.08,inn,1.0,-.13),(ue+.05,inn,1.05,.14),(ue-.17,inn,.6,-.12),(ue+.17,inn,.55,.16),(.93,-inn,.55,-.07),(.12,inn,.8,.13)],r0=round0,**k)],C_,f
def drop(im,by,off,a,blur=3.,col=(20,10,4)):
    """the shadow that piece `by` throws on what is under it"""
    M=np.float32([[1,0,off[0]],[0,1,off[1]]]); z=G(cv2.warpAffine(by[...,3],M,(Wd,H)),blur)*a*(1-by[...,3]); z=z[...,None]*(im[...,3:]>0); o=im.copy(); o[...,:3]=im[...,:3]*(1-z)+np.array(col,np.float32)*z; return o
# ---------- hands ----------
def paintcap(o,pts,r,seed,lam=.0,rim=.9,P=SKIN):
    """a finger, a wrist: a round stroke through pts with half width r (number or list), lit from the upper left"""
    pts=np.array(pts,float); s=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))]; n=max(4,int(s[-1])); u=np.linspace(0,s[-1],n); c=np.stack([np.interp(u,s,pts[:,k]) for k in(0,1)],-1); r=np.interp(u,s,r) if np.ndim(r) else np.full(n,float(r)); x0,y0=np.floor(c.min(0)-r.max()-4).astype(int); x1,y1=np.ceil(c.max(0)+r.max()+5).astype(int); Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32); d=np.sqrt((X[...,None]-c[:,0])**2+(Y[...,None]-c[:,1])**2); i=(d-r).argmin(-1); ds=np.take_along_axis(d,i[...,None],-1)[...,0]; rr=r[i]; al=np.clip(rr-ds+.5,0,1); nx,ny=(X-c[i,0])/rr,(Y-c[i,1])/rr; l=(-.55*nx-.83*ny)*.8+.30+lam+.20*noise(X.shape,1.3,seed); k=np.clip(l,0,1)[...,None]; m=np.clip(-l*1.3,0,1)[...,None]; q=lambda n_:np.array(P[n_],np.float32); col=q('base')*(1-k*.8)+q('light')*k*.8; col=col*(1-m*.8)+q('dark')*m*.8; e=(np.clip(1-(rr-ds)/2.6,0,1)*rim*.7)[...,None]; col=col*(1-e)+q('rim')*e
    z=np.dstack([col,al]); o[y0:y1,x0:x1]=over(o[y0:y1,x0:x1],z); return o
def wrist(o,C_,f,Hd,r=11.,seed=3): C_,f,Hd=V2(C_),V2(f),V2(Hd); return paintcap(o,[C_-f*14,C_+f*6,Hd],(r*1.02,r*.96,r*1.12),seed)
def grip(Hd,d,f,seed=4,s=1.):
    """a hand closed round a shaft that runs along d; the arm comes in along f. Returns (behind the shaft, before the shaft)"""
    Hd,d,f=V2(Hd),V2(d),V2(f); d=d/np.hypot(*d); n=np.array([-d[1],d[0]]); n=n if n@f>0 else -n          # n: from the wrist's side over to the far side
    if abs(n@f)<.35: n=n if n[0]>0 else -n
    A,B=blank(),blank(); paintcap(A,[Hd-n*9*s-f*5,Hd+n*3*s],(12.5*s,11*s),seed,-.05); paintcap(B,[Hd-n*10*s-d*9*s,Hd-n*10*s+d*10*s],(8.5*s,8.*s),seed+1,.05,.55)          # back of the hand
    for j,(z,l) in enumerate(((-13.5,9.),(-4.5,11.5),(4.5,11.),(13.,8.5))): paintcap(B,[Hd+d*z*s-n*8*s,Hd+d*(z+.8)*s+n*2*s,Hd+d*(z+1.5)*s+n*l*s],(5.4*s,5.3*s,4.3*s),seed+j+2,.10-.05*j)
    paintcap(B,[Hd-n*12*s-d*2*s,Hd-n*5*s-d*13*s,Hd+n*1*s-d*20*s],(5.4*s,5.*s,4.*s),seed+8,.12); return A,B
def flathand(Hd,f,seed=5,s=1.,curl=.35):
    """a hand laid on something: back of the hand to us, four fingers together, f = where it points"""
    Hd,f=V2(Hd),V2(f); f=f/np.hypot(*f); n=np.array([-f[1],f[0]]); o=blank(); g=lambda a,b:Hd+f*a*s+n*b*s; paintcap(o,[g(-6,9),g(6,15),g(15,16)],(5*s,5*s,4*s),seed+9,-.05)
    for j,(b,l) in enumerate(((9.,17),(3.,21),(-3.2,22),(-9.,18))): paintcap(o,[g(2,b*.9),g(2+l*.55,b*1.08),g(2+l,b*1.1+l*curl)],(5.*s,4.9*s,3.9*s),seed+j,.06)
    paintcap(o,[g(-7,0),g(4,-.5)],(11.5*s,12.*s),seed+7,.10,.35); return o
def pointing(Hd,f,seed=6,s=1.):
    """a closed hand with one long finger out along f"""
    Hd,f=V2(Hd),V2(f); f=f/np.hypot(*f); n=np.array([-f[1],f[0]]); o=blank(); g=lambda a,b:Hd+f*a*s+n*b*s; paintcap(o,[g(2,-7),g(22,-8),g(40,-9.5)],(5.6*s,5.*s,3.6*s),seed,.16); paintcap(o,[g(-6,0),g(6,0)],(12.*s,12.5*s),seed+1,.05,.5)
    for j,b in enumerate((8.,2.)): paintcap(o,[g(5,b),g(15,b+.5),g(12,b+3)],(5.4*s,5.2*s,4.*s),seed+2+j,.02)
    paintcap(o,[g(-3,4),g(8,-2),g(17,-3)],(5.2*s,4.8*s,3.8*s),seed+6,.16); return o
def shade(im,p,r,a=.55,col=(40,16,4)):
    """darker where the arm comes out from behind the body"""
    Y,X=np.mgrid[0:H,0:Wd].astype(np.float32); z=(a*np.exp(-((X-p[0])**2+(Y-p[1])**2)/(2*r*r)))[...,None]; o=im.copy(); o[...,:3]=im[...,:3]*(1-z)+np.array(col,np.float32)*z; return o
