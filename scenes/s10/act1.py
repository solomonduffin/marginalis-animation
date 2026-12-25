"""s10, 0 to 16.125 s: one set (the tower before the tear).
0.5-8.5 six beings push out through the hole, one after the other, he curls up round his Compass; after the third his face (burst.py) | 8.5-16.125 the Compass, always in the same hand: he draws his circle round the tear, it closes, one breath of hope, the line snaps, it rips open twice as wide.
He is the robed actor of scene 9 (actor10.py): his hands and feet go where they are told. Poses in units of a figure 372 high, from the point on the floor under him, for facing LEFT."""
from world import *
import actor10 as Ac,burst as B
from kit import tear as TR
from kit.tear import tear as ktear
from kit.motion import _mix
def mix_(a,b,u): return tuple(v if i<3 else b[i] for i,v in enumerate(_mix(a,b,u))) if isinstance(b,tuple) else _mix(a,b,u)
TC=(40.,-10.); R0=430.; TX,TY=-20.,300.; TW=740; H=560.; FLOOR=TY+20; END=16.125; KH=H/372.
DIVE,UP,LOOK,STAND,DRAW0,DRAW1,SHUT0,SHUT1,HOPE=1.125,8.5,8.75,9.25,9.5,10.25,10.375,10.875,11.25          # he throws himself down | they are gone, he looks up | he looks at the Compass in his hand | he holds it out
LINE,GASP,SLIT,RIP,DROP,WORRY=12.375,12.625,12.75,13.125,14.5,14.625          # the gold line snaps | he sees it | a slit of light | the page rips | the Compass slips out of his hand, close | hands on his head
FC0,FC1=B.FC0,B.FC1          # his face, close, between the third and the fourth of them
FD='assets/cut/fool/motley/'
_kt=ktear
def ktear(S,x,y,r,t,**k):
    """the tear of the kit; for cpu.py (layout check without the GPU) only its outline and the great flap"""
    if not getattr(S,'cpu',0): return _kt(S,x,y,r,t,**k)
    g=lambda n,d:float(k.get(n,d)); T=TR._geo(S,x,y,r,0,1.,g('grow',0),g('shut',0),g('zip',0),1.62,1.); con=TR.contour()[::24]; q=np.array([T.pt(*v) for v in con]); A,b=TR._aff(S); q=q@A.T+b; S.hm=S.polymask(q); 
    with S.group(keep=True) as F: S.fill((.62,.36,.86)); S.disc(x,y,r*.35,(1,.97,1))
    if k.get('between'):
        with S.group(keep=True) as B: S.layer(F); k['between']()
        F=B
    S.layer(F,mask=S.hm['tex']); T.group=S.hm; T.mask=S.hm['tex']; T.light=F['tex']
    if g('ring',1)>0: a=np.linspace(0,2*np.pi*g('ring',1),90); [S.disc(*T.pt(TR.RING*math.sin(u),-TR.RING*math.cos(u)),4,(1,.8,.2)) for u in a]
    P=TR._flap(S,T,0,t,1.,g('haul',0))[0]; S.mesh('assets/cut/page/vellum.png',P[...,:2]*r+np.array([x,y])); return T
# ---------------------------------------------------------------- what the page does
def haul(p): return .03+(.03*math.sin(p*9) if p<UP else 0.)          # the loose piece of the page hangs in the draught; nobody pulls at it
def shut(p):
    if p<SHUT0: return 0.
    if p<SLIT: return pick(p,[(SHUT0,.22),(SHUT0+.125,.50),(SHUT0+.25,.76),(SHUT0+.375,.93),(SHUT1,1.)])
    return pick(p,[(SLIT,.96),(SLIT+.125,.90),(SLIT+.25,.86),(RIP,.62),(RIP+.125,.34),(RIP+.25,.12),(RIP+.375,0.)])
def grow(p): return B.give(p) if p<UP else pick(p,[(0,0.),(RIP+.125,.18),(RIP+.25,.62),(RIP+.375,1.08),(RIP+.5,1.0)])
# ---------------------------------------------------------------- his poses
K=lambda **k:k
def pose(b,**k): return {**b,**k}
def mixp(a,b,u):
    o={}
    for n in {**a,**b}:
        if n=='feet': o[n]=(b if u>=.5 else a).get(n,0); continue
        v,w=a.get(n,b.get(n)),b.get(n,a.get(n)); o[n]=tuple(lerp(i,j,u) for i,j in zip(v,w)) if isinstance(v,tuple) else lerp(v,w,u)
    return o
def wob(p,q,a):
    """he trembles: whole body, never the feet"""
    w=lambda f,k,s=0: a*k*math.sin(p*f+s); r=dict(q); r['lean']+=w(17,2.2); r['head']+=w(23,2.6,1); r['hy']+=w(19,2.); r['sk']+=w(13,5); r['c1']+=w(9,5); return r
stand=K(hx=0,hy=6,lean=2,head=-4,crest=0,fL=(-26,1),fR=(20,4),tL=0,tR=0,hL=(-46,-150),hR=(50,-152),sk=0,fw=.04,ls=1.,c1=12)
thrown=K(hx=16,hy=26,lean=20,head=-6,crest=28,fL=(-44,-2),fR=(46,8),tL=-10,tR=0,hL=(-78,-268),hR=(112,-206),sk=16,fw=.26,ls=.97,c1=72)
dive=K(hx=6,hy=62,lean=-26,head=0,crest=24,fL=(-14,2),fR=(46,6),tL=0,tR=20,hL=(-84,-210),hR=(20,-290),eR=1.,sk=4,fw=.55,ls=.86,c1=40,feet=1)
curled=K(hx=30,hy=118,lean=-62,head=46,crest=30,fL=(-4,2),fR=(40,4),tL=0,tR=20,hL=(-66,-112),hR=(-4,-226),eR=1.,sk=-2,fw=.80,ls=.66,c1=26,cl=.50,feet=1)
kneel=K(hx=14,hy=76,lean=-14,head=8,crest=10,fL=(-30,2),fR=(44,4),tL=0,tR=20,hL=(-78,-146),hR=(48,-130),sk=8,fw=.42,ls=.80,c1=20,cl=.66)
see=pose(stand,lean=6,head=12,hL=(-104,-206),hR=(56,-160),crest=8,sk=2,c1=18)
reachc=pose(kneel,lean=-30,head=16,hy=84,ls=.62,hL=(-112,-22),hR=(40,-120),sk=8)
cower=pose(stand,hy=26,lean=8,head=-10,ls=.9,fL=(-30,2),fR=(40,4),hL=(-66,-262),hR=(74,-262),sk=8,c1=22,crest=18)
rise=pose(kneel,lean=10,hL=(-74,-170),hR=(56,-150),head=-4)
aim=pose(stand,lean=-6,head=2,hy=10,fL=(-40,1),fR=(24,4),hL=(-104,-236),hR=(48,-168),sk=6,fw=.12,c1=9)
hope=pose(stand,lean=2,head=2,hy=4,hL=(-92,-244),hR=(58,-160),c1=8)
look=pose(stand,lean=-4,head=-8,hy=22,hL=(-66,-226),hR=(48,-158),ls=.94,fw=.2,c1=10)
gasp=pose(stand,lean=14,head=-6,hy=14,hL=(-98,-262),hR=(92,-206),fL=(-40,0),fR=(30,4),sk=6,fw=.24,c1=14,crest=20)
hands=pose(stand,lean=4,head=4,hy=14,hL=(-25,-322),hR=(36,-318),eL=-1.,eR=1.,fw=.17,c1=7,crest=-12)
torn=pose(gasp,hL=(-96,-300),hR=(92,-226),lean=16)          # it rips open: he still holds the Compass up against it
up_=pose(gasp,hL=(-104,-316),hR=(104,-300),lean=8,head=0)
def hinge(S): return S.tex(FD+'h_compass.png')
def held(S,k,rot):
    """the Compass in his fist, by its hinge"""
    return lambda f,d='R': S.sprite(hinge(S),*f[d],scale=.86*H*k/3130,rot=rot,anchor=(369.16/hinge(S).size[0],275.88/hinge(S).size[1]),shadow=.4,edge=.85,glint=.45)
def him(S,t,x,y,q,face,sw=None,k=1.,comp=None,hand='R',flip=False,grip='',wind=.4,h=H,light=(-1.,0.),**kw):
    """he, at once with the right hands. comp: turn of the Compass in his fist"""
    kk=dict(gripL='L' in grip or (comp is not None and hand=='L'),gripR='R' in grip or (comp is not None and hand=='R'),front='LR')
    if comp is not None: g=held(S,k*h/H,comp); kk['hold']=('front',lambda f:g(f,hand)); q=dict(q,**{'g'+hand:comp-60.})
    return Ac.actor(S,t,x,y,q,h=h*k,face=face,swap=sw,flip=flip,capes=((q.get('c1',10),1.,q.get('cl',.86)),),wind=wind,wave=wind,dim=(1.02,.98,.98),light=light,lit=.55,shade=.30,hot=(1.15,.80,1.25),cool=(.46,.36,.60),eyes=.1,**kw,**kk)
SHOCK=('shock',dict(eyes='wide')); CONC=('concentrate',dict(eyes='left',mouth='flat')); JOY=('happy',dict(eyes='left')); WOE=('worry',dict(eyes='left',brows='sad'))
def face(p): return pick(p,[(0,SHOCK),(UP,CONC),(HOPE,JOY),(GASP,SHOCK),(WORRY,WOE)])
def mag(t):          # the moments that carry the story: he himself is nearer
    return 1.6 if FC0<=t<FC1 else keys(t,[(SHUT1,1.),(SHUT1+.35,1.6),(RIP-.05,1.6),(RIP+.4,1.),(RIP+.95,1.),(RIP+1.3,1.6)])
HEADY=FLOOR-325*KH
CX=125.
def fool(S,t,p,T):
    """draws him; the Compass is in his front hand until it slips out (DROP). returns (x, lying)"""
    fc,sw=face(p); i=lambda t0:int((p-t0)*8+.01)
    def go(x,q,y=FLOOR,**k): S.fist,_=him(S,t,x,y,q,fc,sw,hand='L',**k); return x,0
    if p<DIVE: return go(100,wob(p,thrown,.6),comp=48,wind=1.)
    if FC0<=p<FC1: m=mag(t); return go(250,wob(p,cower,.25),y=HEADY+(FLOOR-HEADY)*m,k=m,comp=14,wind=.8)
    if p<UP: j=min(3,i(DIVE)); q=(thrown,dive,mixp(dive,curled,.7),curled)[j]; return go((104,112,120,124)[j],wob(p,q,.35 if j==3 else 0),comp=(48,40,20,8)[j],wind=.6)
    if p<LOOK: return go(124,(mixp(curled,kneel,.6),kneel)[min(i(UP),1)],comp=6,wind=.4)          # they are gone. he looks up
    if p<STAND: return go(CX,mixp(kneel,look,.6) if i(LOOK)<1 else look,comp=10,wind=.3)          # the Compass: that can help
    m=mag(t); y=HEADY+(FLOOR-HEADY)*m; X=CX+180*(m-1)
    if p<HOPE:
        a=2*math.pi*prog(p,DRAW0,DRAW1); r=0 if p<DRAW0 or p>=DRAW1 else 34; q=mixp(look,aim,.6) if p<STAND+.125 else aim; q=pose(q,hL=(q['hL'][0]+math.sin(a)*r,q['hL'][1]-math.cos(a)*r)); return go(X,q,y=y,k=m,comp=96-40*math.cos(a)*(r>0),wind=.3)
    if p<GASP: return go(X,mixp(aim,hope,.6) if p<HOPE+.125 else hope,y=y,k=m,comp=30,wind=.1)          # it holds. one breath
    if p<RIP: j=i(GASP); return go(X,mixp(hope,gasp,(.6,1.12)[j]) if j<2 else gasp,y=y,k=m,comp=30,wind=.2)
    if p<DROP: return go(X,mixp(gasp,torn,.6) if i(RIP)<1 else wob(p,torn,.25),y=y,k=m,comp=34,wind=.6)
    j=i(DROP); return go(X,(torn,up_,mixp(up_,hands,.6))[j] if j<3 else hands,y=y,k=m,wind=.4)          # it slips out of his hand; both hands to his head
def compass(S,p):
    """it falls out of his open hand, large, down out of the picture"""
    if not DROP<=p<DROP+.5: return
    m=1.6; X=CX+180*(m-1)+torn['hL'][0]*KH*m; Y=HEADY+(FLOOR-HEADY)*m+torn['hL'][1]*KH*m; dx,dy,ro=pick(p,[(DROP,(-6,26,44)),(DROP+.125,(-20,96,74)),(DROP+.25,(-34,214,110)),(DROP+.375,(-46,390,150))]); S.sprite(hinge(S),X+dx,Y+dy,scale=.86*H*m/3130,rot=ro,anchor=(369.16/hinge(S).size[0],275.88/hinge(S).size[1]),shadow=.4,edge=.85,glint=.5)
def tip(S,k,rot): L=(hinge(S).size[1]-300)*.86*H*k/3130; a=math.radians(rot); return np.array(S.fist['L'])+L*np.array([-math.sin(a),math.cos(a)])
def foot_shadow(S,x,y,w): S.points([(x,y)],[(w*2.2,w*.44)],(.04,.02,.07,.55))
# ---------------------------------------------------------------- the gold line that breaks
def goldline(S,q,w=4.6):
    q=np.asarray(q,float); d=np.gradient(q,axis=0); d/=np.maximum(np.hypot(*d.T),1e-6)[:,None]; N=np.stack([-d[:,1],d[:,0]],1); n=len(q)
    for ww,c,o in((w+3.,(.16,.08,.05),(0,0)),(w,(1.5,1.0,.22),(0,0)),(w*.35,(2.1,1.75,.8),(-1.2,-.6))): S.mesh('assets/cut/page/vellum.png',np.stack([q+N*ww,q-N*ww],1)+np.array(o),shade=np.full((n,2),1.),tint=c)
SN=278.           # where it breaks (degrees clockwise from the top: left, at the height of his eyes)
def snapped(S,T,p):
    """the circle parts at one place; the two ends spring back and roll themselves up"""
    j=int((p-LINE)*8+.01); a=np.radians(np.arange(0,361,2.)); ring=lambda g:np.array([T.pt(TR.RING*math.sin(v),-TR.RING*math.cos(v)) for v in g])
    fr=(0,5,13,22,30,38)[min(j,5)]; roll=(0,150,300,420,500,560)[min(j,5)]; ln=(0,110,190,230,240,240)[min(j,5)]
    for s in(-1,1):
        g=np.radians(np.arange(SN+s*fr,SN+s*180,s*2.)); q=ring(g)[::-1]; out=[q]
        if ln:
            e=q[-1]; d=q[-1]-q[-4]; h=math.atan2(d[1],d[0]); n=36; c=[e]
            for i in range(n): h+=math.radians(roll)/n*(i/n*1.9)*(-s)*1.; c.append(c[-1]+ln/n*np.array([math.cos(h),math.sin(h)]))
            out.append(np.array(c[1:]))
        goldline(S,np.vstack(out))
    if p<RIP and j<2: b=ring([math.radians(SN)])[0]; S.points([b,b],[[(170,90)[j]]*2,[(50,20)[j]]*2],[(1.8,1.2,.4,.7),(2.6,2.3,1.6,1.)],blend='add')
# ---------------------------------------------------------------- the shot
def cam(S,t):
    if FC0<=t<FC1: u=t-FC0; S.camera(150-8*u,-150,0,2.2+.05*u); return
    A,Z=SHUT1,RIP
    z=keys(t,[(0,1.12),(.5,1.12),(.9,1.),(UP,1.),(A,.98),(A+.35,2.25),(Z-.05,2.25),(Z+.4,.90),(Z+.95,.90),(Z+1.3,2.2),(END,2.28)])
    x=keys(t,[(0,30),(.5,30),(.9,20),(UP,20),(A,30),(A+.35,92),(Z-.05,92),(Z+.4,40),(Z+.95,40),(Z+1.3,150),(END,156)]); y=keys(t,[(0,20),(.5,20),(.9,0),(UP,0),(A,-10),(A+.35,-150),(Z-.05,-150),(Z+.4,0),(Z+.95,0),(Z+1.3,-160),(END,-164)]); S.camera(x,y,0,z)
def _stars():
    o=[]
    for i in range(700):
        x,y=lerp(-1300,1380,rnd('ax',i)),lerp(-640,640,rnd('ay',i)); sc=.30+.62*rnd('as',i)**1.6
        if abs(x-TC[0])>585+70*rnd('ab',i) and all((x-b)**2+(y-c)**2>(62+70*(sc+d))**2 for _,b,c,d,_ in o): o.append((i,x,y,sc,60*rnd('ar',i)-30))
    return o
STARS=_stars()
def shake(S,t,t0,a,dur=.5):
    if t0<=t<t0+dur: u=(t-t0)/dur; e=a*(1-u)**2; S.shake=(S.shake[0]+e*math.sin(t*61),S.shake[1]+e*math.cos(t*73))
def act1(S,t):
    p=step(t); S.hm=None; cam(S,t); wide=not FC0<=t<FC1; [shake(S,t,a,b) for a,b in((LINE,4),(RIP,8),(RIP+.25,16),*((v,6) for v in B.HIT if v!=B.HIT[3] or wide),*((v,11) for v in B.OUT))]
    c0=S.cam[:]; far=SHUT0<=p<RIP+.375 and not getattr(S,'cpu',0)
    hl,sh,gr=haul(p),shut(p),grow(p); dr=DRAW0<=p<LINE; br=LINE<=p<RIP+.375; ring=prog(p,DRAW0-.125,DRAW1-.125) if dr else 0.; old=1. if p<DRAW1 or p>=RIP+.375 else 0.          # old: the broken circle of scene 9 (kit); his new line is drawn here, the same line from the first stroke until it snaps
    six=p<UP and wide; L0=S.project(*TC); fx=dict(between=(lambda:B.inside(S,p,TC,L0)) if six else None,haul=max(0.,hl),shut=sh,grow=gr,ring=old,snap=1.,white=1-smooth(prog(t,.04,.5)))
    S.TT=TT=TR.Tear(); TT.x,TT.y,TT.r,TT.shut,TT.zp,TT.op,TT.t=TC[0],TC[1],R0,sh,0.,1.,t; TT.G=1+gr*(TR.GROW-1); TT.Gw=TT.G**.55
    def page():
        S.sprite(S.sky0,40,10,w=2900,bright=1.0)          # no star where the page is pulled together: nothing painted gets smeared there
        for q in STARS: star(S,*q,glint=.55,bright=.9)
        return ktear(S,TC[0],TC[1],R0,t,**fx)
    if far:
        zb=min(max(c0[3]*.55,.78),1.3); S.camera(c0[0],c0[1],0,zb)
        with S.group(keep=True) as gp: T=page()
        S.camera(*c0[:4]); gp['tex'].build_mipmaps(); S.layer_sprite(gp,w=1920*c0[3]/zb,screen=True)
        with S.group(keep=True) as gm: S.layer_sprite(T.group,w=1920*c0[3]/zb,screen=True)
        T.group=gm; T.mask=gm['tex']; S.hm=gm
    else: T=page()
    T.t=t; L=S.project(*TC)
    if six: B.swell(S,p,TC,T); B.scraps(S,p,TC,R0)
    if dr: a=np.linspace(0,2*math.pi*ring,max(8,int(200*ring))); goldline(S,np.array([T.pt(TR.RING*math.sin(v),-TR.RING*math.cos(v)) for v in a]))
    if br: snapped(S,T,p)
    if six: B.mid(S,p,TC,L0,T.group)
    if dr and p<DRAW1: a=2*math.pi*ring; q=T.pt(TR.RING*math.sin(a),-TR.RING*math.cos(a)); S.points([q,q],[[150,150],[46,46]],[(1.6,.9,.25,.55),(2.4,1.9,1.1,.95)],blend='add')
    close=mag(t)>1.05
    with S.group(keep=True) as G:
        tw=lambda im:S.sprite(im,TX,TY-150*TW/660,w=TW,anchor=(.5,0))
        with S.group(keep=True) as gb: tw(S.twb)
        gb['tex'].build_mipmaps(); lit(S,gb,L,rw=5,rim=.7,dark=.12,amb=(.96,.90,.90))
        with S.group(keep=True) as gA: x_,_=fool(S,t,p,T)
        if not close: foot_shadow(S,x_,FLOOR+8,130 if not 1.25<=p<LOOK else 210)
        compass(S,p)
        if not getattr(S,'cpu',0): gA['tex'].build_mipmaps()
        dropsh(S,gA,(9,14),.34,T.group); S.layer(gA)
        with S.group(keep=True) as gf: tw(S.twf)
        gf['tex'].build_mipmaps(); lit(S,gf,L,rw=6,rim=.75,dark=.22,amb=(.96,.89,.88))
    G['tex'].build_mipmaps(); dropsh(S,G,(18,30),.42,T.group,3.2); S.layer(G)
    if dr and p<DRAW1:          # the other foot of the Compass: a thin gold thread from its point to the place where the line is being drawn
        a=2*math.pi*prog(p,DRAW0,DRAW1); q0=tip(S,mag(t),96-40*math.cos(a)); u=np.linspace(0,1,12)[:,None]; goldline(S,q0*(1-u)+np.array(q)*u,w=1.5)
    S.post.update(fade=1-smooth(prog(t,0.,.34)),fcol=VIO,vig=.26,vcol=(.30,.22,.36),bloom=.34,paper=.26,sat=1.06)
    if six: B.over(S,p,TC,L0,T.group,G)
    if not wide: B.cross(S,p)
