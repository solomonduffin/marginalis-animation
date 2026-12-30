"""THE LOOP, film seconds T0 to T1: in the window the red room, in the door of the room the window with its rim, in that window the room, without an end; then all of it bends until the rim is one spiral and the room flows into the window that holds it.
How it bends without a seam: the picture of ONE level is a tile in the plane of log(z), periodic both ways (level.png, made by loopbake.py). Shown is the point w(p) = log p - i a log(1 - p/c) - Z, a = L/2pi, L = the log of the size of a level. For c far away that is plain nesting, for c = 0 Escher's print gallery. Bending a itself tears the picture along a ray; moving c does not: c is a second vanishing point that comes in from outside the frame and melts into the middle. Every step on the way is one whole, unbroken picture (once round c is just one level further).
Z(t) how deep we have gone (log), C(t) the second point, moment(t) the slowed clock of the filmed part before it."""
import numpy as np, math, json
try: import cv2
except ImportError: pass      # Blender needs only moment()
import tl
PL='assets/plates/s40/loop/'; G4='out/frames3d/s40/g4/'
S0=6.0      # from here the filmed part is the slowed one (g4/)
T0,TF,T1=8.9,9.6,17.75      # the red room begins to open in the window; the filmed window has come to rest; black
moment=tl.spl([(5.,5.),(6.,6.),(6.5,6.36),(8.1,7.25),(8.8,7.55),(TF,7.75)])
def ss(a,b,x): u=min(1.,max(0.,(x-a)/(b-a))); return u*u*(3-2*u)
V=.82       # how fast: a level (2.34) in a little under three seconds
_t=np.arange(0,16,.001); _v=V*np.clip((_t-0.)/1.9,0,1)**2*(3-2*np.clip(_t/1.9,0,1)); _Z=np.concatenate([[0],np.cumsum((_v[1:]+_v[:-1])/2*.001)])
def Z(t): return float(np.interp(t-T0,_t,_Z))
_c=tl.spl([(0,6.),(3.4,2.6),(4.7,.75),(6.9,-1.6),(9.,-3.3),(13.,-4.6)])
def C(t):
    u=t-T0; r=math.exp(_c(u)); a=-.55-.16*u; return r*math.cos(a),r*math.sin(a)
def size(t): return math.exp(-4.4*(1-ss(0.,1.75,t-T0)**.8)) if t>T0 else 1e-6      # the red room opens out of nothing in the middle of the window
SRC='''
uniform sampler2D tile,plate,sil; uniform float L,Z0,g,intro,px,N,lr; uniform vec2 c,pu,su; const float PI=3.14159265;
vec2 cl(vec2 z){ return vec2(.5*log(max(dot(z,z),1e-14)),atan(z.y,z.x)); }
vec2 dv(vec2 a,vec2 b){ return vec2(a.x*b.x+a.y*b.y,a.y*b.x-a.x*b.y)/max(dot(b,b),1e-12); }
vec3 lev(vec2 w,float d){ return textureLod(tile,vec2(w.y/(2.*PI),(w.x-lr)/L),max(0.,log2(N/(2.*PI)*d*px)-.25)).rgb; }
vec3 one(vec2 p){ float a=L/(2.*PI); vec2 m=cl(vec2(1.,0.)-dv(p,c)); vec2 w=cl(p)+a*vec2(m.y,-m.x)-vec2(Z0,0.); vec2 d=dv(vec2(1.,0.),p)+a*vec2(dv(vec2(1.,0.),p-c).y,-dv(vec2(1.,0.),p-c).x); float D=length(d);
  if(intro<.5) return lev(w,D);
  vec2 q=exp(w.x)*vec2(cos(w.y),sin(w.y)); vec2 u=q/pu*.5+.5; vec3 o=textureLod(plate,vec2(u.x,1.-u.y),max(0.,log2(float(textureSize(plate,0).y)*.5/pu.y*D*length(q)*px))).rgb;
  vec2 s=q/g/su*.5+.5; float k=max(abs(s.x-.5),abs(s.y-.5))>.499?0.:textureLod(sil,vec2(s.x,1.-s.y),max(0.,log2(float(textureSize(sil,0).y)*.5/su.y*D*length(q)/g*px))).r;
  return mix(o,lev(w-vec2(log(g),0.),D),k); }
vec4 image(vec2 p){ vec3 o=vec3(0.); for(int i=0;i<4;i++){ vec2 j=vec2(i==0?.125:i==1?-.375:i==2?.375:-.125,i==0?.375:i==1?.125:i==2?-.125:-.375); vec3 x=one(p+j*px); o+=x*x; } return vec4(sqrt(o*.25),1.); }
'''
def setup(S):
    S._lp=json.load(open(PL+'level.json')); t=S.tex(cv2.cvtColor(cv2.imread(PL+'level.png'),cv2.COLOR_BGR2RGBA)); t.repeat_x=t.repeat_y=True; S._lt=t; S._lpl=S.tex(PL+'pause.png'); S._lsi=S.tex(PL+'sil.png')
def draw(S,t,base):
    """base: the texture of the filmed window while it still moves (t < TF), else None"""
    q=S._lp; z=Z(t); ip=1. if z<1.75 else 0.
    S.shader(SRC,dict(tile=S._lt,plate=base or S._lpl,sil=S._lsi,L=q['L'],lr=q['lr'],N=float(q['N']),Z0=z,g=size(t) if ip else 1.,intro=ip,px=2./S.RH,c=C(t),pu=(16/9.,1.) if base else tuple(q['pause']),su=tuple(q['sil'])))
