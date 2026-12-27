"""THE FOOL IN THE CHAOS: the king in his closed red gown, his own white eyes, and the few large held poses of the chaos (research/pass3/chaos.md, section 3). Each one reads as a black silhouette.
Sheet: docs/cast/chaosfool.jpg. Test: scenes/t_chaosfool, research/pass3/img/chaosfool_test.mp4.

    from kit import chaosfool as CF           # nothing to load in setup(); the first call loads (0.4 s)
    CF.fool(S,x,y,h,t,'STOP','shock')                          (x,y) the floor under him, h: from the soles to the top of his cap (the crown adds .09 h, a raised palm .25 h)
    CF.fool(S,x,y,h,t,'STOP','shock',flip=True)                he looks to the RIGHT (without flip to the left, like the puppet)
    CF.fool(S,x,y,h,t,[(0,'STAND'),(1.5,'STOP'),(4,'HEAD')],[(0,'worry'),(1.5,'shock')])          a list plays by itself: wind-up, 3 poses, HOLD
    with CF.lit_by(S,T): CF.fool(...)                          the cold light of the hole T=tear(...) on his edges (his only cold light in hell)
    g=CF.fool(...,ret=True)                                    returns where things are: g['L'], g['R'] the hands, g['head'], g['toe'], g['hinge'] (stage units)
POSES (P below; every number can be overwritten: q=dict(lean=5,hL=(-100,-300)))
  STAND WALK     | he stands; walks (move x yourself: 0.30 h a second)
  STOP           | the arm straight up and forward, the PALM TO THE FRONT, five fingers, large. The picture of the chaos. palm=1.0 the size of the hand, up to 1.8 when it is thrust at the lens
  STOPUP         | the arm straight up, higher than the crown            STOP2 | both palms (a V, one knee bent, never a cross)
  PULL           | at an edge on the side he looks to: both fists at CF.edge(...)=(x-.36h, y-.42h), the whole body hangs back
  PUSH           | between the two edges of the hole: back against one, a foot and both palms against the other; edges at x-.36h and x+.20h. x,h=CF.push_between(T,y) fits him into the hole T
  HEAD           | hands on the head     BACKHEAD | the same from BEHIND (gown, cap and crown from the back). BACK | from behind, arms down, BACKSTOP | from behind, palm up
  AFTER          | the arm stretched after something, he leans over his feet, the other arm back
  LIES           | flat on his belly, both hands hold the crown. h stays his standing height, he is 1.15 h long; his head is at x-.75h. SIT | sits on the floor, legs forward
  SHEARS         | the golden Compass held in both fists like garden shears. shears=0..1 how far open; CF.cut(t-T) gives a clean snip: opens, waits, SHUTS (at T), stays shut, opens
  SNIPDOWN       | the same from above: the points look down, 105/372 h in front of him; the crease of a small devil (.45 h) stands at x-.31h
  TOE            | stands on one leg, the other foot stretched: it lies at g['toe']. With comp='toe' the Compass lies under it: move it with CF.toe_pull(u)
  LOOK           | looks where they look: turned head, one hand half raised, breath held      WRAPPED | arms pinned, on tiptoe; CF.wrapped(S,x,y,h,t,open=..) draws it with the garland of kit/paperdevil.py round him (all of them: n=CF.count(h); turn near 0, else the ends hang badly)
  CARRIED        | lies on his back in the air, arms and legs up; CF.carried(...) with paper devils underneath
  SPLIT          | a foot on each of two lands: gap=0..1 how far they are apart; feet at x-+(.12+.20*gap)*h; dy=(left,right) height of the lands. He pulls them together with both hands
FACES: shock worry cry happy wonder (all with his own eyes) + concentrate, blink. look='left'|'right'|'up'|'down' turns the eyes. NEVER power mad cruel blank after the tear.
comp: None | 'R' the Compass in his fist at the back | 'L' in front | 'toe' | (SHEARS brings it by itself).
hold=fn: fn(dict(L=(x,y),R=(x,y))) paints what the fists hold, over his body and under his hands (PULL: a cloth, a rope, the edge of a page).
More: wind 0..1 (cape and gown blow), crown=1, cape=1, rot (degrees, turns all of him), tint, k_light (0..1 the old warm-violet edge light of s10).
Close: head and palm hold at 900 px (h up to 1900). Held poses tremble a little (shake=1), feet never."""
import math,contextlib
import numpy as np
from .motion import step,lerp,smooth,add,dangle,pick,keys,_mix,clamp,rnds
from .puppet import Puppet
from .hands import fists
KD='assets/cut/s09/king'; CD='assets/cut/chaosfool/'
LEG=('legR','shinR','footR','legL','shinL','footL'); AR=dict(L=('foreLo','slFL','slUL'),R=('foreRo','slFR','slUR')); HEAD=('head','crest','earL','tasL','earR','tasR','eyes','brows','mouth','crown'); ALL=('hips','torso')+LEG+AR['L']+AR['R']+HEAD
ANK=(146.,838.); HEEL=(-128.,300.); WRIST=(207.,395.); BAR=(78*0+871.,52.)
SKINT=(1.,1.,1.)
INK='''uniform sampler2D g; uniform vec2 px,Ld; uniform float w,lit,sh; uniform vec3 hot,cool,inkc,mul;
vec4 image(vec2 p){ vec2 u=vec2(p.x*R.y/R.x,p.y)*.5+.5; vec4 c=texture(g,u); float mx=c.a,mn=c.a; for(int i=0;i<16;i++){ float a=6.2832*float(i)/16.; vec2 d=vec2(cos(a),sin(a))*px; mx=max(mx,texture(g,u+d*w).a); mn=min(mn,texture(g,u+d*w*1.25).a); }
 if(mx<.004) return vec4(0.); vec3 k=c.rgb/max(c.a,1e-3)*mul; float e=0.,s=0.; for(int i=1;i<=6;i++){ float q=float(i); e+=1.-texture(g,u+Ld*px*w*1.5*q).a; s+=1.-texture(g,u-Ld*px*w*3.6*q).a; } e/=6.; s/=6.;
 k*=mix(vec3(1.),cool,sh*(.10+.90*s)); k+=hot*lit*pow(e,1.3)*(.35+k); k=mix(inkc,k,smoothstep(.15,.95,mn)*.86+.14); return vec4(mix(inkc,k,smoothstep(.2,.9,c.a)),mx); }'''
K=lambda **k:k
B=K(hx=0,hy=6,lean=2,head=-4,crest=0,fL=(-26,1),fR=(20,4),tL=0,tR=0,hL=(-46,-150),hR=(50,-152),sk=0,fw=.05,ls=1.,c1=12,cl=.86,LH='back',RH='back',aL=None,aR=None,zL=1.,zR=1.,front='LR',palm=1.,back=0)
def V(b=None,**k): return {**(b or B),**k}
P=dict(
 STAND=B, WALK=B,
 STOP=V(lean=9,head=6,hy=14,hx=14,fL=(-58,0),fR=(46,4),hL=(-86,-340),LH='palm',zL=3.1,aL=-8,hR=(84,-176),RH='back',sR=0,sk=12,fw=.16,c1=26,crest=16),
 STOPUP=V(lean=4,head=6,hy=4,hx=4,fL=(-46,0),fR=(44,4),hL=(-58,-372),LH='palm',zL=3.0,aL=-3,hR=(88,-186),sk=8,fw=.14,c1=22,crest=10),
 STOP2=V(lean=7,head=2,hy=26,hx=8,fL=(-62,0),fR=(52,4),hL=(-104,-308),LH='palm',zL=2.7,aL=-14,hR=(104,-326),RH='palm',zR=2.7,aR=16,sk=10,fw=.2,c1=30,crest=18,ls=.97),
 PULL=V(lean=36,head=-6,hy=44,hx=40,fL=(-62,0),fR=(-2,4),tL=-14,tR=-4,hL=(-84,-196),hR=(-74,-158),sR=(0,-190,0),LH='fist',RH='fist',zL=1.5,zR=1.5,aL=None,aR=None,sk=20,fw=.12,ls=.96,c1=30,crest=24,cl=.8),
 PUSH=V(lean=30,head=-16,hy=76,hx=38,fL=(-128,-62),fR=(10,4),tL=60,tR=0,hL=(-104,-216),hR=(-98,-172),LH='back',RH='back',zL=1.7,zR=1.7,aL=-14,aR=-22,sk=36,fw=.2,ls=.62,c1=8,cl=.6,crest=10),
 HEAD=V(lean=4,head=5,hy=16,hL=(-40,-330),hR=(50,-326),eL=-1.,eR=1.,LH='back',RH='back',zL=1.65,zR=1.65,aL=44,aR=-44,fL=(-40,0),fR=(36,4),fw=.17,c1=10,crest=-12),
 AFTER=V(lean=-24,head=10,hy=26,hx=-24,fL=(-74,0),fR=(62,6),tR=26,hL=(-168,-268),LH='back',zL=1.75,aL=-72,hR=(66,-196),sk=-8,fw=.2,c1=46,crest=-14),
 LIES=V(lean=-10,head=62,hy=0,hx=0,fL=(-14,-6),fR=(26,2),tL=-52,tR=-52,hL=(-30,-372),hR=(66,-352),eL=-1.,eR=1.,LH='back',RH='back',zL=1.6,zR=1.6,aL=34,aR=-34,off=46.,sk=-5,fw=.10,ls=1.04,c1=6,cl=.9,crest=26,rot=-86),
 SIT=V(lean=10,head=-6,hy=126,hx=22,fL=(-96,-2),fR=(-64,8),tL=20,tR=12,hL=(-40,-120),hR=(74,-30),RH='back',aR=130,sk=74,fw=.10,ls=.42,c1=20,cl=.42,crest=8),
 SHEARS=V(lean=-9,head=10,hy=16,hx=6,fL=(-60,0),fR=(48,4),sk=2,fw=.14,c1=18,LH='fist',RH='fist',zL=1.5,zR=1.5,hinge=(-36,-182),dir=-88.,sR=(0,-250,20),sL=(0,-20,30),eL=-1.,eR=-1.,crest=6),
 SNIPDOWN=V(lean=-15,head=8,hy=16,hx=-6,fL=(-60,0),fR=(52,4),tR=14,sk=-2,fw=.16,c1=26,LH='fist',RH='fist',zL=1.5,zR=1.5,hinge=(-112,-222),dir=-172.,grip=.12,sR=(0,-200,0),eL=1.,eR=-1.,crest=6),
 TOE=V(lean=24,head=-4,hy=46,hx=26,fL=(-112,-3),fR=(34,4),tL=-34,hL=(-40,-236),hR=(112,-204),LH='back',RH='back',zL=1.4,zR=1.4,aL=-40,aR=60,sk=20,fw=.12,c1=14,crest=8),
 LOOK=V(lean=8,head=-10,hy=8,fL=(-22,1),fR=(34,4),hL=(-66,-238),LH='back',zL=1.7,aL=-12,hR=(66,-160),sk=4,fw=.08,c1=10,crest=-4),
 WRAPPED=V(lean=-3,head=-8,hy=-10,fL=(-12,-6),fR=(12,-4),tL=-34,tR=-34,hL=(-30,-168),hR=(36,-166),sk=0,fw=-.05,ls=.98,c1=0,nocape=1,cl=.9,crest=14),
 CARRIED=V(lean=8,head=14,hy=0,fL=(-66,-60),fR=(34,-6),tL=-60,tR=-30,hL=(-92,-330),LH='palm',zL=1.6,aL=-30,hR=(98,-300),RH='palm',zR=1.6,aR=40,sk=16,fw=.12,ls=.86,c1=40,cl=.7,crest=30,rot=78),
 SPLIT=V(lean=3,head=8,hy=40,fL=(-90,0),fR=(90,0),hL=(-96,-150),hR=(96,-142),LH='grab',RH='grab',aL=-150,aR=150,zL=1.6,zR=1.6,sk=0,fw=.42,ls=.80,c1=0,nocape=1,crest=8),
 BACK=V(back=1,lean=0,head=2,fL=(-26,2),fR=(26,2),hL=(-62,-150),hR=(62,-150),fw=.06,c1=0),
 BACKHEAD=V(back=1,lean=3,head=-3,hy=12,fL=(-38,2),fR=(40,4),hL=(-44,-326),hR=(46,-324),eL=-1.,eR=1.,zL=1.65,zR=1.65,aL=44,aR=-44,fw=.16,c1=0,crest=-8),
 BACKSTOP=V(back=1,lean=-4,head=4,hy=10,fL=(-46,2),fR=(42,4),hL=(-78,-356),LH='back',zL=2.0,aL=-8,hR=(74,-170),fw=.14,c1=0,crest=8))
NOFLIP=('hinge',)
def _two(S,E,W,T,out):
    A,B_=np.hypot(*(E-S)),np.hypot(*(W-E)); d=T-S; D=min(max(np.hypot(*d),abs(A-B_)+1),A+B_-.3); g=math.atan2(d[1],d[0]); k=math.acos(np.clip((A*A+D*D-B_*B_)/(2*A*D),-1,1)); f1=g+out*k; e=S+A*np.array([math.cos(f1),math.sin(f1)]); w=S+D*np.array([math.cos(g),math.sin(g)]); f2=math.atan2(*(w-e)[::-1]); r1=f1-math.atan2(*(E-S)[::-1]); r2=f2-math.atan2(*(W-E)[::-1]); n=lambda v:(math.degrees(v)+180)%360-180; return n(r1),n(r2-r1)
def _load(S):
    if hasattr(S,'_cf'): return S._cf
    o=type('CF',(),{})(); o.P=Puppet(S,KD); o.P.parts['mouth']['faces']['grit']='../../s10/mouth_grit.png'; o.gown=S.tex(KD+'/gown.png'); o.gownb=S.tex(CD+'gown_back.png'); o.cape=S.tex('assets/cut/s09/cape.png')
    o.B=Puppet(S,KD); b=o.B.parts; b['head'].update(img='../../s02/fool_back/head.png'); b['crest'].update(at=[640.,70.]); b['earL'].update(at=[232.,300.]); b['earR'].update(at=[984.,330.]); b['crown'].update(at=[596.,250.]); S.tex('assets/cut/s02/fool_back/head.png'); S._cf=o; return o
# hand pictures: file, middle of the wrist, height in units of a figure 372 high, thumb on the left?
HANDS=dict(palm=(CD+'palm.png',(.487,.90),31.),back=(CD+'back.png',(.487,.90),31.),fist=('assets/cut/fool/motley/handR_v4.png',(.30,.42),15.),grab=(CD+'back.png',(.487,.90),31.))
@contextlib.contextmanager
def _mirrored(S,x):
    f=S.cammat; c=S._cams; cam=list(S.cam); Mx=np.array([[-1.,0,2*x],[0,1,0],[0,0,1]]); S._cams={}
    def g(z=0,screen=False):          # he may be turned (rot) by the camera of his own: turn first, mirror afterwards
        C=f(z,screen)
        if C is None or screen: return C
        now=S.cam; S.cam=cam; C0=f(z); S.cam=now; return C0@Mx@np.linalg.inv(C0)@C
    S.cammat=g; S._plain=f
    try: yield
    finally:
        del S.cammat; del S._plain; S._cams=c
def _plain(S,fn):
    """inside _mirrored: draw something with the ordinary camera"""
    g=S.cammat; c=S._cams; S.cammat=S._plain; S._cams={}
    try: fn()
    finally: S.cammat=g; S._cams=c
def mixq(a,b,u):
    o={}
    for n in {**a,**b}:
        v,w=a.get(n,b.get(n)),b.get(n,a.get(n)); o[n]=(tuple(lerp(i,j,u) for i,j in zip(v,w)) if isinstance(w,tuple) and isinstance(v,tuple) else lerp(v,w,u) if isinstance(v,(int,float)) and isinstance(w,(int,float)) and not isinstance(v,bool) and n not in('back',) else (w if u>=.5 else v))
    if a.get('aL') is None or b.get('aL') is None: o['aL']=b.get('aL') if u>=.5 else a.get('aL')
    if a.get('aR') is None or b.get('aR') is None: o['aR']=b.get('aR') if u>=.5 else a.get('aR')
    return o
def _get(p): return V(**P[p]) if isinstance(p,str) else V(**({**P[p.get('pose','STAND')],**p}))
def play(t,L,mv=3):
    """pose at t from a list [(time,pose[,mv])]: wind-up, mv poses, hold. Returns (q, seconds held, name)"""
    p=step(t); i=max([k for k,b in enumerate(L) if p>=b[0]-1e-6] or [0]); b=_get(L[i][1]); n=L[i][2] if len(L[i])>2 else mv; k=round((p-L[i][0])*8)+1
    if i==0 or k>=n: return b,max(0.,(k-n)/8.) if i else p+1,L[i][1]
    a=_get(L[i-1][1]); u=k/n
    if a.get('back')!=b.get('back') or a.get('rot',0)!=b.get('rot',0) and n<4: return (mixq(a,b,1. if u>.4 else 0.)),0.,L[i][1]
    return mixq(a,b,-.12 if k==1 and n>=3 else u*u*(3-2*u)),0.,L[i][1]
def cut(t,wait=.375,T=0.):
    """how far the shears are open, for a clean snip: the blades meet at t=0. Opens from -.75, waits wide open, shuts in one pose, stays shut .5 s"""
    p=step(t); return pick(p,[(-9,.18),(-.75,.10),(-.625,.55),(-.5,.95),(-.375,1.),(-.125,1.08),(0,0.),(.625,.12),(.75,.18)])
def toe_pull(u):
    """for TOE with comp='toe': u 0..1 -> q that draws the foot (and the Compass under it) near"""
    u=clamp(u); return dict(fL=(lerp(-118,-44,u),-3),lean=lerp(26,10,u),hx=lerp(28,8,u),hy=lerp(50,22,u))
def _comp(S,o,c,dr,op,L,t):
    """the Compass as shears: its hinge at c, pointing to dr (degrees, -90 = left on the screen, clockwise), op degrees between the legs"""
    cp=getattr(S,'_cfcomp',None)
    if cp is None: cp=S._cfcomp=Puppet(S,'assets/cut/fool/compass')
    s=L/2583.; tip=(16.,2575.); hg=(871.,52.); a0=math.degrees(math.atan2(tip[1]-hg[1],tip[0]-hg[0])); full=2*math.degrees(math.atan2(855,2523)); ra=(dr-90)-a0+op/2          # ra turns leg A so that it points to dr, op/2 to one side
    from .puppet import mat
    M=mat(c[0],c[1],ra,s,s,*hg); Mb=M@mat(871.,52.,full-op,1,1,78.,-52.); Mj=M@mat(871.,52.,(full-op)/2,1,1,144.,129.); return cp,M,Mb,Mj
def fool(S,x,y,h,t,pose='STAND',face='worry',flip=False,look=None,swap=None,q=None,palm=None,shears=None,gap=1.,dy=(0.,0.),comp=None,rot=0.,wind=.4,shake=1.,crown=True,cape=True,tint=(1,1,1),k_light=0.,hands=None,hold=None,seed=2,opacity=1.,ret=False,ink=True):
    """the king of the chaos. See the top of this file."""
    if flip:          # a true mirror picture: the camera is mirrored about his upright axis for him alone
        lk={'left':'right','right':'left'}.get(look,look); hf=None if hold is None else (lambda f:_plain(S,lambda:hold({a:(2*x-v[0],v[1]) for a,v in f.items()})))
        with _mirrored(S,x): g=fool(S,x,y,h,t,pose,face,False,lk,swap,q,palm,shears,gap,dy[::-1],comp,-rot,wind,shake,crown,cape,tint,k_light,hands,hf,seed,opacity,ret,ink)
        return None if g is None else {a:((2*x-v[0],v[1]) if isinstance(v,tuple) else v) for a,v in g.items()}
    o=_load(S); p=step(t); k=h/372.; s=h/3130.; held=9.; name=pose
    if isinstance(pose,list): Q,held,name=play(t,pose)
    else: Q=_get(pose)
    if isinstance(name,dict): name=name.get('pose','STAND')
    if isinstance(face,list): face=pick(p,face)
    Q={**Q,**(q or {})}; Q['rot']=Q.get('rot',0.)
    if hands: Q['LH'],Q['RH']=hands
    if name=='WALK':
        u=p*1.0*2*math.pi; sn,cs=math.sin(u),math.cos(u); Q.update(fL=(-4-34*sn,-max(0,cs)*14),fR=(-2+34*sn,4-max(0,-cs)*14),hy=6+4*abs(sn),hL=(-46+26*sn,-160),hR=(40-26*sn,-160),lean=-5,head=2,sk=-3+4*cs,c1=22)
    if name=='SPLIT': g=45+75*gap; Q.update(fL=(-g,dy[0]/k),fR=(g,dy[1]/k),hy=8+44*gap+.5*(dy[0]+dy[1])/k,ls=1-.26*gap,fw=.10+.42*gap)
    if shake: w=lambda f,m,z=0: shake*m*math.sin(p*f+z); Q['lean']+=w(17,.9); Q['head']+=w(23,1.3,1); Q['hy']+=w(19,.9); Q['sk']+=w(13,2.4); Q['c1']+=w(9,3)
    fx=-1 if flip else 1; O=np.array([x,y-Q.get('off',0.)*k],float); x,y=O; G=lambda v:O+np.array(v[:2],float)*k; back=Q.get('back',0); PP=o.B if back else o.P; hs,es,ms=1.25,1.34,1.35
    sw=dict(swap or {})
    if look: sw['eyes']=(look if not flip else {'left':'left','right':'right'}.get(look,look))
    if face=='shock' and not look: sw.setdefault('eyes','wide')
    if face=='worry': sw.setdefault('brows','sad')
    cam0=list(S.cam); ro=Q['rot']+rot
    if ro:          # turn all of him about the point on the floor: the camera is turned the other way round for him alone
        a=math.radians(ro); c=np.array(cam0[:2]); d=c-O; Ri=np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]]); n=O+Ri@d; S.cam=[n[0],n[1],cam0[2],cam0[3],cam0[4]+ro]
    ps=dict(add(dangle(t,.8+.9*wind,1.5),dict(crest=Q.get('crest',0)))); ps={a:b for a,b in ps.items() if a in ALL}; hang=-ro*(fx)*.75
    if ro: ps['tasR']=ps.get('tasR',0)+hang; ps['tasL']=ps.get('tasL',0)+hang*(.1 if ro*fx>0 else .8)
    ps['hips']=(0,Q['hx']*k/s*fx,Q['hy']*k/s); ps['torso']=Q['lean']*fx;  ps['head']=((Q['head']-Q['lean']*.55)*fx,0,0,hs,hs); ps['eyes']=(0,0,0,es,es); ps['brows']=(0,0,-14*(es-1)*5,es,es); ps['mouth']=(0,0,0,ms,ms)
    sh_=lambda d,a:(a,*(Q['s'+d][1:] if isinstance(Q.get('s'+d),tuple) else (0,0)))          # sL sR = (0, dx, dy): a shoulder that is pushed forward, in the pixels of his chest
    zero={**ps,**{n:0 for n in('legL','shinL','legR','shinR','footL','footR','slUL','slFL','slUR','slFR','foreLo','foreRo')}}; zero['slUL']=sh_('L',0); zero['slUR']=sh_('R',0);  M=PP.solve(x,y,h,zero,flip,0,1.,0.); pt=lambda n,v:np.array(PP.point(M,n,*v)); pv=lambda n:PP.parts[n]['pivot']
    # the golden Compass held like shears: where its hinge is, how far open, and where the fists take the legs
    SHR=None
    if 'hinge' in Q or shears is not None:
        op=6+58*(.5 if shears is None else shears); hg=G(Q.get('hinge',(-46*fx,-196))); dr=Q.get('dir',-86.*fx); LL=215*k; SHR=(hg,dr,op,LL); f=Q.get('grip',.25)*LL
        for d,sg in(('L',-1),('R',1)): a=math.radians(dr-90+sg*op/2); v=hg+f*np.array([math.cos(a),math.sin(a)]); Q['h'+d]=tuple((v-O)/k); Q['a'+d]=dr-90+sg*op/2
    def foot(a): r=math.radians(a); c,q_=math.cos(r),math.sin(r); return np.array([(HEEL[0]*c-HEEL[1]*q_)*s*fx,(HEEL[0]*q_+HEEL[1]*c)*s])
    for d in'LR':
        kn=Q.get('k'+d,1.); r1,r2=_two(pt('leg'+d,pv('leg'+d)),pt('shin'+d,pv('shin'+d)),pt('shin'+d,ANK),G(Q['f'+d])-foot(Q.get('t'+d,0.)),fx*kn); ps['leg'+d],ps['shin'+d]=r1*fx,r2*fx; ps['foot'+d]=(24.+Q.get('t'+d,0.))-(r1+r2)*fx
        r1,r2=_two(pt('slU'+d,pv('slU'+d)),pt('slF'+d,pv('slF'+d)),pt(f'fore{d}o',WRIST),G(Q['h'+d]),Q.get('e'+d,(1. if (d=='L')==flip else -1.))); ps['slU'+d]=sh_(d,r1*fx); ps['slF'+d]=ps[f'fore{d}o']=r2*fx
    M=PP.solve(x,y,h,ps,flip,0,1.,1.,seed,t); at=lambda n,v:np.array(PP.point(M,n,*v))
    # the gown: a sheet of cloth, stiff to the belt, then it hangs, blows and swings
    rows=np.concatenate([np.linspace(0,860,8),np.linspace(910,1950,22)]); cols=np.linspace(0,1256,15); T=M['torso']; m2=lambda u,v:(T@np.stack([(u-587)*1.03+328,(v-51)*1.03+97,np.ones_like(u)]))[:2].T
    wave=wind*1.2; ca=np.interp(rows,[0,860,1950],[520,500,560]); c0=m2(ca,rows); ax0=(m2(ca+1,rows)-c0)[0]; dn=(c0[7]-c0[6])/(rows[7]-rows[6]); a0=math.atan2(dn[1],dn[0]); a1=math.radians(90-Q['sk']); pts=[]; c=c0[7].copy(); fw=Q['fw']; ls=Q['ls']; L0=np.hypot(*dn)
    for i,r in enumerate(rows):
        if i<=7: C=c0[i]; X=ax0
        else:
            u=(r-860)/1090; an=a0+(a1-a0)*min(1,u*1.7)**.8+math.radians(9*wave*u*math.sin(p*9-u*4.2)); c=c+(r-rows[i-1])*L0*ls*np.array([math.cos(an),math.sin(an)]); C=c; X=np.array([math.sin(an),-math.cos(an)])*L0*(1+fw*u*2)*fx
        w=cols-ca[i]; pts.append(C[None]+w[:,None]*X[None])
    pts=np.array(pts); u=np.clip((rows-860)/1090,0,1)[:,None]; w=np.linspace(-1,1,15)[None]; pts=pts+np.stack([0*u*w,k*(7*wave+2)*u**2*np.sin(w*5+p*7)],-1); shd=1+.16*np.sin(w*7.5+p*3*wave)*u-.10*u
    n=at('torso',(318,110)); fx_=dict(face=face,swap=sw,flip=flip,seed=seed,parts_fx=dict(eyes=dict(emit=.1),crown=dict(glint=.4))); nohead=(('eyes','brows','mouth') if back else ())+(() if crown else ('crown',))
    draw=lambda names,**kk:PP.draw(x,y,h,t=t,pose=ps,hide=[n for n in ALL if n not in names or n in nohead],shadow=.34,shadow_off=(2.5*k,4*k),shadow_blur=5*k,rim=0.,edge=.9,**{**fx_,**kk})
    HP={}
    for d in'LR':
        wr=at(f'fore{d}o',WRIST); el=at('slF'+d,pv('slF'+d)); HP[d]=(wr,math.degrees(math.atan2(*(wr-el)[::-1]))+90,el)
    def hand(d,front=0):
        kind=Q[d+'H']; f,an,hh=HANDS[kind]; wr,ar,el=HP[d]; z=Q['z'+d]*(palm if palm is not None and kind=='palm' else 1.); a=Q.get('a'+d); shx=dict(shadow=.4,shadow_off=(2*k,3*k),shadow_blur=3*k,edge=.0)
        if kind=='fist':
            if SHR: rr=(Q['a'+d]) ; S.sprite(f,*G(Q['h'+d]),h=17*k*z,rot=rr+90+(0 if not flip else 0),flip=(d=='L')!=flip,anchor=(.56,.5),**shx); return
            u_=(wr-el)/max(np.hypot(*(wr-el)),1e-6); S.sprite(f,*(wr+u_*7.5*k*z),h=17*k*z,rot=(ar if a is None else a)+90*(1 if not flip else -1),flip=not flip,anchor=(.56,.5),tint=(1.08,1.07,1.05),**shx); return
        rr=ar if a is None else (ar*.0+a); th=(d=='R')!=flip          # the thumb looks to his head
        S.sprite(f,*wr,h=hh*k*z,rot=rr,flip=not th,anchor=an,tint=(1.10,1.09,1.07),**shx)
    big=lambda d:Q[d+'H']=='palm' or Q['z'+d]>1.6
    with S.group(keep=True) as g:
        if cape and not Q.get('nocape') and not back: S.sprite(o.cape,n[0],n[1],h=2568*1.03*s*Q['cl'],rot=-Q['c1']*(1 if not flip else -1)*(1 if not flip else 1)+6*wave*math.sin(p*5.2),flip=not flip,anchor=(.47 if not flip else .53,.03),tint=(.84,.72,.74),wave=(60*wave,900,-p*11,1),wave_pin='top',contrast=1.1,edge=.9)
        draw(LEG,bright=.92); fr=Q['front']
        if comp=='toe' and not back: tc=G(Q['fL']); cc=(tc[0]-2*k*fx,tc[1]+5*k); _shears(S,cc,-98*fx,30.,120*k)
        for d in'LR':
            if d not in fr or (Q.get('under') and d in Q['under']): hand(d); draw(AR[d],bright=.86)
        gw=o.gownb if back else o.gown; S.mesh(gw,pts+np.array([3.,5.])*k,shade=np.zeros(pts.shape[:2]),opacity=.35); S.mesh(gw,pts,shade=shd)
        draw(HEAD,bright=1.10)
        if comp in('L','R'): _held(S,*G(Q['h'+comp]),s,flip)
        if SHR: _shears(S,SHR[0],SHR[1],SHR[2],SHR[3])
        if hold: hold(dict(L=tuple(HP['L'][0]),R=tuple(HP['R'][0])))
        for d in fr:
            if Q.get('under') and d in Q['under']: continue
            if not big(d) and not(SHR): hand(d); draw(AR[d][1:])
            else: draw(AR[d][1:]); hand(d)
    S.cam=cam0
    if ink: S.shader(INK,dict(g=g['tex'],px=(1/S.RW,1/S.RH),Ld=(-1. if not flip else 1.,.2),w=float(np.clip(1.15*S.cam[3]*k,.9,1.9)*S.ss),lit=k_light,sh=.12+.2*k_light,hot=(1.15,.80,1.25),cool=(.46,.36,.60),inkc=(.075,.035,.05),mul=tuple(tint)),opacity=opacity)
    else: S.layer(g,opacity=opacity)
    if ret:
        a=math.radians(ro); R_=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]); tr=lambda v:tuple(O+R_@(np.asarray(v,float)-O)); return dict(L=tr(HP['L'][0]),R=tr(HP['R'][0]),head=tr(at('head',(420,620))),toe=tr(G(Q['fL'])+np.array([-20*k*fx,0])),hinge=tr(SHR[0]) if SHR else None,q=Q)
def _shears(S,c,dr,op,L):
    cp,M,Mb,Mj=_comp(S,None,c,dr,op,L,0); sh=dict(shadow=.4,shadow_off=(L*.012,L*.02),shadow_blur=L*.02,glint=.6,emit=.12,edge=.6)
    for n,m in(('legA',M),('legB',Mb),('joint',Mj)): S.sprite_m(f'assets/cut/fool/compass/{n}.png',m,**sh)
def _held(S,x,y,s,flip): S.sprite('assets/cut/fool/motley/h_compass.png',x,y,scale=.86*s,rot=20,flip=flip,anchor=(369.16/906,275.88/1170),shadow=.4,edge=.85,glint=.45)
def wrapped(S,x,y,h,t,face='cry',flip=False,hd=None,turns=1.5,rx=.34,rise=None,open=None,turn=0.,dface='glee',act='stand',wrong=None,look=None,dn=None,q=None,**k):
    """a chain of paper devils wound round him from the feet to the breast, behind him and in front. hd: height of one devil (default .34 h; the whole then needs about 15 devils); open: how many have arrived (count(...) = all of them)"""
    from . import paperdevil as PD
    hd=hd or .34*h; n=count(h,hd,turns,rx); rx=rx*h; rise=max(0.,turns-.25)*hd*.92 if rise is None else rise; a=dict(turns=turns,rise=rise,n=n,t=t,turn=turn,open=open,face=dface,act=act,wrong=wrong,taper=.86,pitch=.2,shadow=.45,**(dn or {}))
    PD.garland(S,x,y+.02*h,rx,hd,part='back',**a); r=fool(S,x,y,h,t,'WRAPPED',face,flip=flip,look=look,q=q,ret=True,**k); PD.garland(S,x,y+.02*h,rx,hd,part='front',**a); return r
def push_between(T,y,p=.24):
    """(x,h) for PUSH, so that back and feet touch the two edges of the hole T at the height y (stage): h=(right-left)/.56"""
    q=np.array([T.edge(f) for f in range(0,360,2)]); q=q[np.abs(q[:,1]-y)<p*T.r*.5+20]; c=T.x; l=q[q[:,0]<c][:,0]; r=q[q[:,0]>=c][:,0]; l=float(np.max(l)) if len(l) else c-.2*T.r; r=float(np.min(r)) if len(r) else c+.2*T.r; h=(r-l)/.56; return l+.36*h,h
def count(h,hd=None,turns=1.5,rx=.34):
    """devils that wrapped() needs for these numbers"""
    from . import paperdevil as PD
    return PD.how_many(rx*h*.93,hd or .34*h,turns)
def carried(S,x,y,h,t,face='shock',flip=False,hd=None,n=5,dface='glee',v=0.,wrong=None,**k):
    """he lies on the heads of n paper devils who march (x,y) = the ground under the middle one. Move x yourself, or v = stage units a second"""
    from . import paperdevil as PD
    hd=hd or .52*h; p=step(t); x=x+v*p; w=2*PD.halfwidth(hd)*.86; sg=1 if flip else -1
    X=[x+(i-(n-1)/2)*w for i in range(n)]
    for i in range(0,n,2): PD.devil(S,X[i],y-.03*hd,hd,t+.25*(i%2),act='lift',face=dface,fold=16,wrong=i==wrong,bright=.8)
    r=fool(S,x+sg*.50*h,y-1.00*hd-.014*h*(1 if int(p*4)%2 else -1),h,t,'CARRIED',face,flip=flip,ret=True,**k)
    for i in range(1,n,2): PD.devil(S,X[i],y,hd,t+.25*(i%2),act='lift',face=dface,fold=16,wrong=i==wrong)
    return r
@contextlib.contextmanager
def lit_by(S,T,k=1.,amb=(1.10,1.07,1.08),rim=4.,dark=.08):
    """everything drawn inside gets the light of the hole T (kit/tear.py) on the edges that look to it"""
    from . import tear as TR
    with S.group(keep=True) as g: yield g
    TR.lit(S,g,T,k=k,amb=amb,rim=rim,dark=dark)
