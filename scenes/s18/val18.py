"""the valley of scene 02 as one picture for the middle of the page: castle left, river, crooked house right. Uses s02's own planes, set and people, so its improvements arrive here too."""
import sys,importlib.util,math,copy
sys.path.insert(0,'scenes/s02')
from kit import *
from kit.puppet import mat
import numpy as np
import valley,zonec
def _load(name,path): sp=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
s02=_load('s02_scene','scenes/s02/scene.py'); s02.back=lambda t:0.          # no cloud over the flock here: the sheep are cream again
CX=2560.
class NS:
    """a private shelf for s02's puppets, in front of the real stage"""
    def __init__(s,S): object.__setattr__(s,'_S',S)
    def __getattr__(s,k): return getattr(object.__getattribute__(s,'_S'),k)
def setup(S):
    N=NS(S); s02.setup(N); N.poet=Puppet(S,'assets/cut/cast/poet_rig'); return N          # the man in blue of scene 08, who was turned to gold there
def planes():
    P=dict(valley.PLANES); g=lambda n,**k:P.__setitem__(n,tuple(k.get(a,v) for a,v in zip(('f','x','y','s','z','h','fl'),P[n])))
    g('castle',x=P['castle'][1]+1010.,y=P['castle'][2]-10); return P
PL=planes(); SKIP=('near_tree','near_branch','near_grass2','fg_hedge','cliff','patmos'); FX,FY,FH=-164.,372.,408.        # the poet's place in the picture
def pong(t,a=8.,n=2.): u=t%(2*n); return a+(u if u<n else 2*n-u)                                       # there and back, so that s02's people loop in 4 s
def at(N,fn,t,X,sx,z=0.): c=list(N._S.cam); N._S.camera(x=(X-sx)/(1600./(1600+z)) if z else X-sx); fn(N,t); N._S.cam=c
def poet(N,t,cx,k=1.,u=0.):
    """he comes straight from scene 08, a gold statue bent over his flower. k: 0 gold, 1 flesh again. u 0..1: the sniff. Then he looks up, pleased."""
    S=N; p=step(t); x,y,H=cx+FX,FY,FH; live=k>=.86; zonec.ground(S,x,y+1,150,18); w=math.sin(TAU*p/4) if live else 0.; o=0.; nm=getattr(N,'offer',None)
    if nm: return holdout(S,x,y,H,nm)
             # o: he looks at the Fool and holds the daisy out to him
    po=dict(torso=4+5*u+.6*w+2*o,head=9+10*u+1.6*w-27*o,armL=8+4*u,foreR=(13-13*u+1.2*w-16*o,46*o,-10*o)); kw=dict(t=t if live else 0.,pose=po,seed=4,hide=('book',),jitter=1. if live else 0.)
    M=S.poet.draw(x,y,H,shadow=.42,shadow_blur=10,shadow_off=(5,8),**kw)
    if k<1:                                                             # blue comes back from where the brush touches him (helper18.py): spots that grow and run together; the gold chips off along their edges
        bl=[(cx+a,b,r) for a,b,r in N.blots]; n=72; an=np.linspace(0,2*math.pi,n); d=np.stack([np.cos(an),np.sin(an)],1); sq=S.tex(np.full((4,4,4),255,np.uint8),'s18sq')
        with S.group(keep=True) as m:
            for i,(a,b,r) in enumerate(bl):
                e=1+.10*np.sin(an*5+i*2+p*3)+.06*np.sin(an*11+i+p*5)+.03*np.sin(an*23+i*3); q=np.array([a,b]); S.mesh(sq,np.stack([np.tile(q,(n,1)),q+d*(r*e)[:,None]*[.92,1.]]))
        with S.group(mask=m['tex'],invert=True): S.poet.draw(x,y,H,gild=1.,contrast=1.25,bright=1.22,glint=.5,shadow=0,rim=.4,**kw)
        if bl:
            R=np.random.RandomState(int(p*8)); a,b,r=bl[-1] if bl[-1][2]>50 or len(bl)<2 else bl[-2]; q=R.rand(70,5); g=q[:,0]*TAU; X=a+np.cos(g)*r*(.92+.18*q[:,1]); Y=b+np.sin(g)*r*(.98+.18*q[:,1])+26*q[:,4]**2; ok=(abs(X-x)<84)&(Y>y-H+20)&(Y<y-30); q=q[ok]
            if len(q): S.points(np.stack([X[ok],Y[ok]],1),np.stack([5+9*q[:,2],3+6*q[:,3]],1),np.array([(1.5,1.08,.36,.95),(1.1,.78,.25,.9)])[(q[:,2]>.5).astype(int)],rot=q[:,3]*360)
    F=M['foreR']@mat(66,96,14+22*o,1+.12*o,1+.12*o)@mat(0,0,-4,.56,.56,372,640+90*o); S.sprite_m('assets/cut/s08/flower.png',F,shadow=.4,shadow_off=(4,6),rim=.25)
    return M
TAU=2*math.pi
import json,os as _os
_J=json.load(open('assets/cut/s08/bk/bk_poet.json')); STEM=dict(hear=(8,133),lift2=(44,160),hold=(-8,168))          # how the flower leans in his hand, how tall it is
def holdout(S,x,y,H,n):
    """the poet of scene 8 in his own later drawings (scenes/s08/bake_folk.py): he looks up; he holds the daisy out to the right"""
    from PIL import Image
    f_=f'assets/cut/s18/poet/{n}.png'; w,h=S.tex(f_).size; n=n.split('_')[0]; q=_J['poet_'+n]; k=H/q['h']; f=q['p']['foot']; S.sprite(f_,x,y,scale=k,anchor=((f[0]+150)/w,f[1]/h),shadow=.42,shadow_blur=10,shadow_off=(5,8))          # bake_smile.py: the red book shut in his other hand; _b as he was, _s he smiles, _t with his head bent to the Fool, _n he nods
    if n!='hold' and not getattr(S,'given',False): bloom(S,x,y,H,n)
def bloom(S,x,y,H,n):
    """the daisy in his hand, and his fingers over the stem. Held out, it is drawn after the Fool (scene.py): his nose is behind it"""
    q=_J['poet_'+n]; k=H/q['h']; f=q['p']['foot']; hx,hy=q['p']['hand']; sz=lambda m:S.tex(f'assets/cut/s08/bk/poet_{m}.png').size
    r,t=STEM[n]; X,Y=x+(hx-f[0])*k,y+(hy-f[1])*k; S.sprite('assets/cut/s08/flower.png',X,Y,h=t,anchor=(372/560,640/960),rot=r,shadow=.4,shadow_off=(4,6),shadow_blur=7,rim=.25)
    g=_J['poet_'+n+'_h']['p']['foot']; w,h=sz(n+'_h'); S.sprite(f'assets/cut/s08/bk/poet_{n}_h.png',x,y,scale=k,anchor=(g[0]/w,g[1]/h),shadow=0,bright=1.45,tint=(1.08,1.,.92))
def cream(S,t):
    """s02's flock, without the shadow that falls on it there"""
    r=s02.ramp; s02.ramp=lambda *a,**k:0.
    try: s02.flock(S,t)
    finally: s02.ramp=r
def acts(N,poet_k=1.,poet_u=0.,cx=None,people=True):
    cx=CX if cx is None else cx
    def river(S,t): 
        if people: at(S,s02.river_acts,pong(t,6.),1239,-606,430)
    def stage(S,t):
        zonec.house(S,t)
        for i in range(15):                                              # the grass has grown up along the foot of the wall: the house stands in the meadow, not on it
            u=i/14.; S.sprite(f'assets/plates/s02/tuft{i%3}.png',cx+150+366*u+rnds(-8,8,'tf',i),178+134*u**1.05+rnds(4,14,'tg',i),scale=rnds(.42,.60,'ts',i),anchor=(.5,.86),flip=bool(i%2),rot=6+rnds(-5,5,'tr',i),tint=(1.10,1.02,.86))
        if not people: return
        q=pong(t); c=list(N._S.cam); qb=getattr(N,'frz',None); qb=q if qb is None else qb          # while the Fool is in the picture the two builders stand still behind him
        at(S,cream,(q if getattr(N,'frz',None) is None else 8.5+.25*math.sin(step(t)*1.571))-4.,900,-470+getattr(N,'flockx',0.)); at(S,s02.painter,pong(t,5.),1262,-800); N._S.cam=c; poet(S,t,cx,poet_k,poet_u); at(S,zonec.builders,qb,2908,632); N._S.cam=c
    return dict(river=river,stage=stage)
def draw(N,t,ac=None,cx=CX):
    S=N; N._S.camera(x=cx); valley.draw_valley(S,t,S.V,acts=ac if ac is not None else acts(N,cx=cx),skip=SKIP,planes=PL)
