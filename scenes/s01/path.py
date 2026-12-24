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
