"""s32 THE BRAKE (version 3). 17.25 s. Everything stops. Then the many-headed one.
All numbers in stop.py and deep.py from the first cut on are the INNER clock of the scene, not the time in the film. now(t) below turns film time into it:
  film 0 to 0.875      inner 0 to 0.875        the page from far, the star, the broom
  film 0.875 to 2.375  inner 1.375 to 2.875    near, the row of faces
  film 2.375 to 12.5   inner 3.625 to 13.75    on the first clap the rays, the folding, the many-headed one, the robe, the quiet look
  film 12.5 to 17.25   inner 13.25 to 18.0     the tower breaks, the fall (its clock begins at DP.E0; awe() runs LONG past it)"""
import os,sys,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import stop as ST, deep as DP
DUR=17.25; X0,X1=5.75,6.375          # X0, X1: inner clock
FAR,CUT,TOWER=.875,2.375,12.5          # film time: the three cuts
def now(t): return t if t<FAR else t+.5 if t<CUT else t+1.25 if t<TOWER else t+.75
def setup(S): ST.setup(S); DP.setup(S)
def early(S,t):
    """the flames of the hole take their colours from the clock of the stage (S.T): it goes on from the end of s31, or they change colour at the cut"""
    T=S.T; S.T=ST.flame(t); (ST.still if t<FAR else ST.faces if t<ST.FOLD else ST.folds)(S,t); S.T=T
MIX="""uniform sampler2D a,g; uniform float k,s,m; uniform vec2 f0,f1,A; vec4 at(sampler2D q,vec2 c){ vec2 u=vec2(c.x/1920.+.5,.5-c.y/1080.); return textureLod(q,u,0.); }
vec4 image(vec2 p){ vec2 c=vec2(p.x*540.,-p.y*540.); vec2 o=f0+(c-A)*s,n=f1+(c-A)*s/m; vec2 e=smoothstep(0.,1.,clamp((vec2(960.,540.)-abs(o))/(1.+vec2(460.,240.)*clamp((s-1.)*7.,0.,1.)),0.,1.)); float w=1.-(1.-k)*e.x*e.y; return vec4(mix(max(at(a,o).rgb,0.),max(at(g,n).rgb,0.),w),1.); }"""
F0_,F1_,GR=(10.,385.),(6.,336.),4.35          # his feet in the last near picture and in the wide one (from the middle of the screen); how much smaller he is there
def draw(S,t):
    fall=t>=TOWER; t=now(t); S.T=t
    if t<X0: early(S,t)
    elif t<X1:
        # no dissolve: we are pulled back from him, on and on. The page with the hole shrinks to the small tower in the great land; both pictures lie on each other, his feet on his feet
        p0=dict(S.post); u=smoother(prog(t,X0,X1)); sc=math.exp(math.log(GR)*u); k=smooth(prog(t,X0+.24,X0+.44))
        with S.group(keep=True) as h: early(S,t)
        a=dict(S.post); S.post.clear(); S.post.update(p0); S.shake=(0.,0.)
        with S.group(keep=True) as g: DP.rise(S,t)
        b=dict(S.post); S.shader(MIX,dict(a=h['tex'],g=g['tex'],k=float(k),s=float(sc),m=GR,f0=F0_,f1=F1_,A=(lerp(F0_[0],F1_[0],u),lerp(F0_[1],F1_[1],u)))); S.post.update({n:tuple(lerp(x,y,k) for x,y in zip(a[n],b[n])) if isinstance(b[n],tuple) else lerp(a[n],b[n],k) for n in b})
    elif t<DP.D0: DP.rise(S,t)
    elif not fall: DP.awe(S,t)
    else: DP.fall_(S,t)
