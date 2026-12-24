"""Everything that moves in the 3D book, as pure functions of time. Used by Blender (book3d.py) and by the compositing (scene.py). Book units: page height = 1. Spine at x=0, page x 0..PW, y -.5..+.5, table z=0."""
import math
PW=1.4224; H=.262; BT=.046; BW=1.508; BH=1.062; HX=-.030; HZ=H-.014; HO=.017; TMAX=math.radians(188.3)
FC=(PW/2,80/2320.)                                  # centre of the miniature on the page
FW=1920/2320.                                       # its width
CANDLE=(-.98,.98)                                   # candle foot
def cl(x,a=0.,b=1.): return a if x<a else b if x>b else x
def sm(u): u=cl(u); return u*u*(3-2*u)
def smr(u): u=cl(u); return u*u*u*(u*(u*6-15)+10)
def pr(t,a,b): return cl((t-a)/(b-a))
def mix(a,b,u): return a+(b-a)*u
def nz(x,s=0):
    def h(i): v=math.sin(i*127.1+s*311.7)*43758.5453; return v-math.floor(v)
    i=math.floor(x); f=x-i; f=f*f*(3-2*f); return (h(i)*(1-f)+h(i+1)*f)*2-1
def spline(t,ks):
    """monotone-ish Catmull-Rom through (time,value) keys, flat at both ends"""
    if t<=ks[0][0]: return ks[0][1]
    if t>=ks[-1][0]: return ks[-1][1]
    n=len(ks); m=[0.]*n
    for i in range(1,n-1):
        a=(ks[i][1]-ks[i-1][1])/(ks[i][0]-ks[i-1][0]); b=(ks[i+1][1]-ks[i][1])/(ks[i+1][0]-ks[i][0]); m[i]=0. if a*b<=0 else 2*a*b/(a+b)
    for i in range(n-1):
        if t<ks[i+1][0]:
            h=ks[i+1][0]-ks[i][0]; u=(t-ks[i][0])/h; return (2*u**3-3*u*u+1)*ks[i][1]+(u**3-2*u*u+u)*h*m[i]+(-2*u**3+3*u*u)*ks[i+1][1]+(u**3-u*u)*h*m[i+1]
def flick(t,a=1.): return 1+a*(.045*nz(t*2.1,1)+.035*nz(t*5.3,2)+.02*nz(t*11.,3))
def strapfall(t,t0):
    """0 closed .. 1 lying on the table: a click, a spring, a fall, one small bounce"""
    d=t-t0
    if d<0: return 0.
    if d<.12: return .10*math.sin(d/.12*math.pi/2)
    if d<.22: return .10+.02*math.sin((d-.12)/.10*math.pi)
    if d<.52: u=(d-.22)/.30; return .10+.90*u*u*(.6+.4*u)
    if d<.70: u=(d-.52)/.18; return 1-.055*4*u*(1-u)
    if d<.80: u=(d-.70)/.10; return 1-.015*4*u*(1-u)
    return 1.
LIFT=1.25
def board_open(t,t0=2.5):
    """radians: a slow heavy lift, over the top, then gravity, a thud and a small bounce"""
    d=t-t0; M=TMAX
    if d<=0: return 0.
    A=math.radians(98)
    if d<LIFT: u=d/LIFT; return A*(u*u*(1.9-.9*u))
    v=A*1.1/LIFT; e=d-LIFT; R=M-A; g=2*(R-v*.50)/.25
    if e<.50: return A+v*e+.5*g*e*e
    e-=.50
    for amp,du in((.075,.24),(.02,.13)):
        if e<du: u=e/du; return M-amp*4*u*(1-u)
        e-=du
    return M
def leaf_t(t,t0,d=1.15):
    """0 right .. 1 left: lifted by the air, floats down"""
    u=pr(t,t0,t0+d); return 1-(1-u**1.55)**1.9
def PUFF(d): return 0. if d<-.06 else math.sin(min(1,(d+.06)/.16)*math.pi/2)*math.exp(-max(0,d-.10)*3.2)*(1+.35*math.sin(d*21)*math.exp(-d*2))
def s01(t):
    lens=50.; hfit=FW*lens/36.                       # height at which the miniature fills the frame
    f=smr(pr(t,5.75,8.42)); u=smr(pr(t,3.6,6.35))
    az=math.radians(spline(t,[(0,32),(3.0,30),(4.4,22),(6.2,0),(8.5,0)])); el=math.radians(spline(t,[(0,16),(2.8,18),(4.3,38),(6.3,90),(8.5,90)]))
    d1=spline(t,[(0,5.2),(2.9,4.80),(4.0,4.85),(5.0,4.2),(6.2,3.15)]); lo=math.log(hfit); d=math.exp(mix(math.log(d1),lo,f))
    k=sm(pr(t,3.2,6.1)); tg=(mix(.42,FC[0],k),mix(.02,FC[1],k),mix(.30,H,k))
    puff=PUFF(t-THUD)
    return dict(az=az,el=el,dist=d,target=tg,lens=lens,fstop=mix(5.6,22,sm(pr(t,4,6))),theta=board_open(t),leaves=[leaf_t(t,3.62,1.10),leaf_t(t,4.02,1.12),leaf_t(t,4.46,1.14)]+[0.]*5,straps=(strapfall(t,1.2),strapfall(t,1.6)),flame=flick(t)*(1-.42*puff),bend=(-.55*puff+.10*nz(t*1.7,5)+.05*nz(t*4.1,6),.12*nz(t*1.3,8)),lit=1.,candle_h=.44,close=0.)
def eye(P):
    """camera position and its right, up, back axes"""
    a,e=P['az'],P['el']; b=(math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)); r=(math.cos(a),math.sin(a),0.); u=(b[1]*r[2]-b[2]*r[1],b[2]*r[0]-b[0]*r[2],b[0]*r[1]-b[1]*r[0]); T=P['target']; return tuple(T[i]+b[i]*P['dist'] for i in range(3)),r,u,b
def project(P,p,w=1920):
    """book point -> stage units (origin at centre, y down), and distance"""
    c,r,u,b=eye(P); q=[p[i]-c[i] for i in range(3)]; z=-sum(q[i]*b[i] for i in range(3)); f=P['lens']/36*w
    if z<.02: return None
    return f*sum(q[i]*r[i] for i in range(3))/z,-f*sum(q[i]*u[i] for i in range(3))/z,z
def flame_pos(P): return (CANDLE[0],CANDLE[1],.40+P['candle_h']+.055)
THUD=2.5+LIFT+.50

# ---------------------------------------------------------------- scene 19: the same book, later that night
END=(.115,-.352,.335); ENDEL=14.; ENDD=3.62; ENDF=3.05          # the last picture: what the camera looks at (book units), its height in degrees, its distance, what is sharp
T3=11.0; TEND=19.5; THUD19=16.95; CLICKS=(17.45,17.90); OUTAT=19.12
def pg(X,Y): return FC[0]+X/2320.,FC[1]-Y/2320.          # page units (frame centre, y down) -> book units
def zd(z): return 50/36*1920/(2320.*z)                    # page scale on screen -> camera distance
CX=[(0,0),(.7,0),(3.1,-190),(4.7,-165),(7.8,110),(9.4,135),(11.0,0)]; CY=[(0,80),(.7,80),(3.1,862),(9.4,858),(11.0,80)]
CZ=[(0,.4655),(.7,.468),(3.1,1.20),(5.1,1.24),(8.0,1.32),(9.4,1.36),(11.0,.405)]
def close_board(t,t0=15.15):
    d=t-t0; M=TMAX; A=math.radians(84); n=1.20
    if d<=0: return M
    if d<n: u=d/n; return M+(A-M)*(u*u*(1.9-.9*u))
    v=(A-M)*1.1/n; e=d-n; du=THUD19-t0-n; u=e/du
    if u<1: return max(0.,A*(1-u**1.7)*(1-.25*u*(1-u)))
    e-=du
    if e<.20: q=e/.20; return .036*4*q*(1-q)
    e-=.20
    if e<.13: q=e/.13; return .010*4*q*(1-q)
    return 0.
def strapclose(t,tc):
    """lifts off the table, swings over, clicks home at tc"""
    d=tc-t
    if d>.62: return 1.
    if d>0: u=1-d/.62; return 1-smr(u**1.25)*.985
    if d>-.10: return .015*(1+d/.10)
    return 0.
def s19(t):
    X,Y=spline(t,CX),spline(t,CY); w=sm(pr(t,T3,13.4)); lz=[(a,math.log(zd(b))) for a,b in CZ[:-1]]+[(11.0,math.log(zd(.405))),(12.7,math.log(3.75)),(14.6,math.log(4.45)),(16.6,math.log(5.0)),(18.95,math.log(ENDD))]
    x,y=pg(X,Y); el=math.radians(spline(t,[(10.95,90),(12.5,70),(14.4,38),(16.4,18),(19.,ENDEL)])); az=math.radians(spline(t,[(10.95,0),(12.5,8),(14.4,23),(16.4,30.5),(19.,31.5)]))
    k=sm(pr(t,T3,15.8)); tg=(mix(x,.42,k),mix(y,.02,k),mix(H,.27,k)); n=smr(pr(t,16.3,18.95)); tg=tuple(mix(a,b,n) for a,b in zip(tg,END)); w=sm(pr(t,16.0,17.2))          # n: the last move, closer, to the snail and the flame. w: warm light spreads while the book shuts
    lv=[1.,1.,1.]+[leaf_t(t,a,d) for a,d in((12.0,1.15),(12.72,1.05),(13.36,1.0),(13.92,1.0))]
    puff=PUFF(t-THUD19-.03); a=pr(t,OUTAT,OUTAT+.30); fl=flick(t)*(1-.62*puff)*(1-.40*sm(pr(t,19.02,19.12)))*(1-smr(a)); lit=1.; bl=sm(pr(t,19.00,19.16))-.55*sm(pr(t,18.80,18.95))*(1-sm(pr(t,19.0,19.06)))          # bl: the snail draws breath, the flame leans to it; it blows, the flame leans away
    return dict(now=t,az=az,el=el,dist=math.exp(spline(t,lz)),target=tg,lens=50.,fstop=mix(22,5.6,sm(pr(t,13.,16.))),theta=close_board(t),close=1. if t>=15.15 else 0.,leaves=lv,straps=(strapclose(t,CLICKS[1]),strapclose(t,CLICKS[0])),flame=max(0.,fl),bend=(-.8*puff+.12*nz(t*1.7,15)+.05*nz(t*4.1,16)+.62*bl,.12*nz(t*1.3,18)+.42*bl),lit=lit,fill=mix(1.,.30,smr(a)),warm=w,focus=mix(math.exp(spline(t,lz))*.94,ENDF,n),candle_h=.20,ember=mix(2.,14.,smr(a)))

_c,_s=math.cos(math.radians(31)),math.sin(math.radians(31)); SNOUT=(.55-.70*_c+.80*_s,-.70*_s-.80*_c,.15)          # the snail's mouth on the table (tb(-.70,-.80) in book3d.py)
def snail19(t):
    """the real snail on the desk, on the clock of the 3D frames. h1,h2: how far each eye horn is out (the thud drives them in); head, body: a small step; duck: head pulled in; cand: head up, horns turned to the candle. Then it draws breath (back and up), blows (forward), the candle goes out, and it goes to bed: horns and head in"""
    a=THUD19+.05; inn=smr(pr(t,a,a+.10)); h1=1-inn*(1-smr(pr(t,17.70,17.92))); h2=1-inn*(1-smr(pr(t,17.84,18.06))); duck=inn*(1-smr(pr(t,17.72,17.98))); bed=smr(pr(t,OUTAT+.14,OUTAT+.34))
    air=smr(pr(t,18.74,18.95))*(1-smr(pr(t,18.98,19.06))); blow=smr(pr(t,18.98,19.07))*(1-.6*smr(pr(t,19.14,19.30))); step_=.050*smr(pr(t,18.06,18.34))
    return dict(h1=h1*(1-.6*bed),h2=h2*(1-.6*bed),head=step_-.045*air+.040*blow,body=.050*smr(pr(t,18.20,18.48))-.008*air,duck=min(1.,duck+.55*bed),cand=smr(pr(t,18.36,18.60))*(1+.35*air)*(1-.35*blow)*(1-.7*bed))

# ================================================================ s19 as it is cut now (16 s): 0 to T3N flat over the big light picture, then the 3D frames, SH seconds earlier than their own clock
T3N=149/24; ZP=.35
def _frames():
    """which 3D frame is seen when: two steps at a time while only the camera moves, one at a time while leaves and board are in the air; the speed changes slowly (broken numbers: the mix of two frames)"""
    F=[264.]; st=lambda n,v:[F.append(F[-1]+v) for _ in range(n)]; rp=lambda n,u,v:[F.append(F[-1]+u+(v-u)*(i+.5)/n) for i in range(n)]
    st(8,2); rp(8,2,1); F[-1]=round(F[-1]); n1=int(331-F[-1]); st(n1,1); st(15,2); [F.append(F[-1]+v) for v in(1,2,1,1)]          # whole numbers from the first leaf on: a mix of two frames shows a moving leaf or board twice. The last two leaves hurry (steps of two)
    while F[-1]<468: F.append(F[-1]+1)
    return F
FR=_frames()
def clock(t):
    """film time -> the clock of the 3D frames"""
    n=(t-T3N)*24; k=int(math.floor(n+1e-6)); w=n-k
    if k<0: return T3+(t-T3N)
    if k>=len(FR)-1: return FR[-1]/24+(n-len(FR)+1)/24
    return (FR[k]*(1-w)+FR[k+1]*w)/24
def film(o): return next(T3N+k/24 for k in range(2000) if clock(T3N+k/24)>=o-1e-6)          # the other way round, for the sound cues
def plate(t=0):
    """the camera of the big light picture: straight down, a little wider than the widest view"""
    P=s19(T3); P.update(el=math.pi/2,az=0.,dist=zd(ZP),target=(*pg(0,40),H)); return P
VX=[(0,0),(1.,0),(1.4,0),(2.5,-95),(3.85,-88),(4.55,-345),(5.16,-345),(T3N,0)]; VY=[(0,80),(1.,0),(1.4,0),(2.5,868),(3.85,864),(4.55,915),(5.16,915),(T3N,80)]; VZ=[(0,.4655),(1.,.361),(1.4,.363),(2.5,1.13),(3.85,1.22),(4.55,1.46),(5.16,1.49),(T3N,.405)]          # out, down to the snail, over to the Fool who looks at us, out again
def flat19(t):
    """out from the page of s18 to the view of s01 at 6 s, down to the foot of the page, out again"""
    P=s19(T3); P.update(el=math.pi/2,az=0.,dist=zd(math.exp(spline(t,[(a,math.log(b)) for a,b in VZ]))),target=(*pg(spline(t,VX),spline(t,VY)),H)); return P
