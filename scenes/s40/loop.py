"""THE LOOP, film seconds T0 to T1: in the window the red room, in the door of the room the window with its rim, in that window the room, without an end; then all of it bends until the rim is one spiral and the room flows into the window that holds it.
How it bends without a seam: the picture of ONE level is a tile in the plane of log(z), periodic both ways (level.png, made by loopbake.py). Shown is the point w(p) = log p - i a log(1 - p/c) - Z, a = L/2pi, L = the log of the size of a level. For c far away that is plain nesting, for c = 0 Escher's print gallery. Bending a itself tears the picture along a ray; moving c does not: c is a second vanishing point that comes in from outside the frame and melts into the middle. Every step on the way is one whole, unbroken picture (once round c is just one level further).
Z(t) how deep we have gone (log), C(t) the second point, moment(t) the slowed clock of the filmed part before it."""
import numpy as np, math, json
try: import cv2
except ImportError: pass      # Blender needs only moment()
import tl
PL='assets/plates/s40/loop/'; G4='out/frames3d/s40/g4/'
S0=5.4      # from here the filmed part is rendered again (g4/): the glass in the middle of the window stays (r40.py hold), the closing room is slowed
T0,TF=8.3,9.0      # the hub of the window opens; the filmed window has come to rest
TG,TH_,T1=16.6,17.8,18.125      # the panes go out one after the other; the gold draws back into the middle; the clock of the rings begins (first ring .35 later)
moment=tl.spl([(5.,5.),(6.,6.),(6.5,6.36),(7.7,7.15),(8.3,7.5),(TF,7.75)])
def ss(a,b,x): u=min(1.,max(0.,(x-a)/(b-a))); return u*u*(3-2*u)
V=.72       # how fast: a level (2.34) in a little over three seconds; at the end it comes nearly to rest
_t=np.arange(0,16,.001); _e=lambda a,b:(lambda u:u*u*(3-2*u))(np.clip((_t-a)/(b-a),0,1)); _v=V*_e(.3,2.4)*(1-.65*_e(8.6,10.6)); _Z=np.concatenate([[0],np.cumsum((_v[1:]+_v[:-1])/2*.001)])
def Z(t): return float(np.interp(t-T0,_t,_Z))
# the second point comes in from above. Where it melts into the picture there is one place that is stretched; time (U0) and side (2.0) are chosen (research: scenes/s40/pinch.py) so that this place runs over sky, beads and small panes, not over plain red glass
U0=4.6
_c=tl.spl([(0,6.),(U0-1.4,2.9),(U0,1.),(U0+.5,-.25),(U0+1.,-1.5),(U0+2.6,-3.2),(12.,-5.4)])
def C(t):
    u=t-T0; r=math.exp(_c(u)); a=2.0-.16*(u-U0); return r*math.cos(a),r*math.sin(a)
HUB=.066      # radius of the middle pane of the resting window
def size(t): return math.exp(math.log(HUB/_RHO)*(1-ss(.35,2.35,t-T0)))
_RHO=.5
SRC='''
uniform sampler2D tile,gold,pid,plate,sil,rho; uniform float L,Z0,g,g0,open_,intro,px,N,lr,soft,ou,back; uniform vec2 c,pu,su; const float PI=3.14159265;
vec2 cl(vec2 z){ return vec2(.5*log(max(dot(z,z),1e-14)),atan(z.y,z.x)); }
vec2 dv(vec2 a,vec2 b){ return vec2(a.x*b.x+a.y*b.y,a.y*b.x-a.x*b.y)/max(dot(b,b),1e-12); }
vec3 lev(vec2 w,float d,float rp){ vec2 u=vec2(w.y/(2.*PI),(w.x-lr)/L); float l=max(0.,log2(N/(2.*PI)*d*px)-.25); vec3 o=textureLod(tile,u,l).rgb; if(ou<=0.) return o;
  float k=.55*textureLod(pid,u,max(0.,l-2.)).r+.45*(1.-min(rp/1.9,1.)); return mix(o,textureLod(gold,u,l).rgb*1.4,smoothstep(k,k+.16,ou*1.16)); }
vec3 one(vec2 p){ float a=L/(2.*PI); vec2 m=cl(vec2(1.,0.)-dv(p,c)); vec2 w=cl(p)+a*vec2(m.y,-m.x)-vec2(Z0,0.); vec2 d=dv(vec2(1.,0.),p)+a*vec2(dv(vec2(1.,0.),p-c).y,-dv(vec2(1.,0.),p-c).x); float D=length(d);
  if(intro<.5) return lev(w,D,length(p));
  float r=exp(w.x); vec2 e=vec2(cos(w.y),sin(w.y)),q=r*e; float ro=textureLod(rho,vec2(w.y/(2.*PI),.5),0.).r,R=.93,h=ro*g0,rg=ro*g;      // the panes round the hub make way: half of them slip behind the gold front, the others are pushed towards the rim
  h+=.5*(rg-h); float rs=r<R?h+max(r-rg,0.)*(R-h)/(R-rg):r; vec2 u=rs*e/pu*.5+.5; float el=(R-h)/(R-rg);
  vec3 o=textureLod(plate,vec2(u.x,1.-u.y),max(0.,log2(float(textureSize(plate,0).y)*.5/pu.y*D*r*px*(r<R?mix(1.,el,.5):1.)))).rgb;
  o*=1.-.6*smoothstep(g0,g0*1.6,g)*exp(-max(r-rg,0.)/(.02+.10*g));
  vec2 s=q/g/su*.5+.5; float k=max(abs(s.x-.5),abs(s.y-.5))>.499?0.:textureLod(sil,vec2(s.x,1.-s.y),max(0.,log2(float(textureSize(sil,0).y)*.5/su.y*D*r/g*px))).r;
  k*=1.-smoothstep(open_-.18,open_,r/rg); return mix(o,lev(w-vec2(log(g),0.),D,0.),k); }
vec4 image(vec2 p){ vec3 o=vec3(0.); for(int i=0;i<4;i++){ vec2 j=vec2(i==0?.125:i==1?-.375:i==2?.375:-.125,i==0?.375:i==1?.125:i==2?-.125:-.375); vec3 x=one(p+j*px*soft); o+=x*x; }
  return vec4(sqrt(o*.25)*(1.-smoothstep(back*.45,back,length(p))),1.); }
'''
def setup(S):
    global _RHO
    S._lp=json.load(open(PL+'level.json'))
    def rep(f): t=S.tex(cv2.cvtColor(cv2.imread(PL+f),cv2.COLOR_BGR2RGBA),key='s40'+f); t.repeat_x=t.repeat_y=True; return t
    S._lt=rep('level.png'); S._lg=rep('level_gold.png'); S._li=rep('pane_id.png'); S._lpl=S.tex(PL+'pause.png'); S._lsi=S.tex(PL+'sil.png')
    a=cv2.imread(PL+'sil.png',0); n=len(a); R=S._lp['sil'][0]; th=(np.arange(720)+.5)/720*2*np.pi; rr=np.linspace(0,.995,1500); v=a[((1-rr[:,None]*np.sin(th))*n/2).astype(int).clip(0,n-1),((1+rr[:,None]*np.cos(th))*n/2).astype(int).clip(0,n-1)]>127; ro=rr[1499-np.argmax(v[::-1],0)]*R; _RHO=float(ro.mean())
    k=np.exp(-(np.arange(-12,13)/5.)**2); ro=np.convolve(np.concatenate([ro[-12:],ro,ro[:12]]),k/k.sum(),'valid'); b=np.ones((2,720,4),'f4'); b[...,:3]=ro[None,:,None]; t=S._gl.texture((720,2),4,b.tobytes(),dtype='f4'); t.repeat_x=True; S._lr1=t
def draw(S,t,base,**kw):
    """base: the texture of the filmed window while it still moves (t < TF), else None"""
    q=S._lp; z=Z(t); ip=1. if z<1.75 else 0.
    S.shader(SRC,dict(tile=S._lt,gold=S._lg,pid=S._li,plate=base or S._lpl,sil=S._lsi,rho=S._lr1,L=q['L'],lr=q['lr'],N=float(q['N']),Z0=z,g=size(t) if ip else 1.,g0=HUB/_RHO,open_=1.2*ss(0.,.75,t-T0),intro=ip,px=2./S.RH,soft=ss(0,.12,z) if ip else 1.,ou=ss(TG,TG+1.5,t)*.999 if t>TG else 0.,back=5.*(1-ss(TH_,TH_+1.3,t))+1e-3,c=C(t),pu=(16/9.,1.) if base else tuple(q['pause']),su=tuple(q['sil'])),**kw)
