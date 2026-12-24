"""s10, round 1 of the repairs, 0 to 15.0 s: one set (the tower before the tear), one want: to shut it.
0-3 they rush out over him, he curls up | 3-7.25 he hauls the great flap across the light, a claw takes it from him | 7.25-15 the Compass: the circle, one breath of hope, the line snaps, it rips open twice as wide.
He is the robed actor of scene 9 (actor10.py): his hands and feet go where they are told. Poses in units of a figure 372 high, from the point on the floor under him, for facing LEFT."""
from world import *
import actor10 as Ac
from kit import tear as TR
from kit.tear import tear as ktear
from kit.motion import _mix
def mix_(a,b,u): return tuple(v if i<3 else b[i] for i,v in enumerate(_mix(a,b,u))) if isinstance(b,tuple) else _mix(a,b,u)
TC=(40.,-10.); R0=430.; TX,TY=-20.,300.; TW=740; H=560.; FLOOR=TY+20; END=15.0; KH=H/372.
DIVE,UP,RUN,LEAP,CATCH,FEET=1.0,2.875,3.5,4.0,4.125,4.5
TUG=(4.75,5.125,5.5); CLAW,GRIP,SEEN,PULL,SPRING,LAND=5.75,6.0,6.25,6.75,6.875,7.25
PICK,STAND,DRAW0,DRAW1,SHUT0,SHUT1,HOPE=7.75,8.125,8.375,9.125,9.25,9.75,10.125
LINE,GASP,SLIT,RIP,DROP,WORRY=11.25,11.5,11.625,12.0,12.75,13.5          # the gold line snaps | he sees it | a slit of light | the page rips | the Compass falls | hands on his head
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
def haul(p):
    if p<2.375: return .10+.04*math.sin(p*5)
    if p<CATCH: return pick(p,[(2.375,.26),(2.5,.44),(2.625,.58),(2.75,.64),(2.875,.57),(3.0,.60),(3.125,.585),(3.25,.595),(3.5,.585),(3.75,.595)])           # the last of them knocks the flap loose: it swings down and hangs before the light. That gives him the idea
    if p<PULL: return pick(p,[(CATCH,.60),(4.25,.615),(4.375,.67),(FEET,.72),(TUG[0],.76),(TUG[0]+.125,.81),(TUG[1],.85),(TUG[1]+.125,.89),(TUG[2],.93),(TUG[2]+.125,.97),(6.375,.965),(6.5,.98),(6.625,.965)])
    return pick(p,[(PULL,.88),(SPRING,.66),(7.0,.36),(7.125,.05),(LAND,-.0),(7.375,.12),(7.5,.06),(7.625,.10)])
def shut(p):
    if p<SPRING: return .30*prog(haul(p),.79,1.) if p>=CATCH else 0.
    if p<SHUT0: return pick(p,[(SPRING,.10),(7.0,0.)])
    if p<SLIT: return pick(p,[(SHUT0,.22),(9.375,.50),(9.5,.76),(9.625,.93),(SHUT1,1.)])
    return pick(p,[(SLIT,.96),(SLIT+.125,.90),(SLIT+.25,.86),(RIP,.62),(RIP+.125,.34),(RIP+.25,.12),(RIP+.375,0.)])
def grow(p): return pick(p,[(0,0.),(RIP+.125,.18),(RIP+.25,.62),(RIP+.375,1.08),(RIP+.5,1.0)])
def flaptip(S,T,h,row=-7,col=7): P=TR._flap(S,T,0,T.t,1.,h)[0][row,col]; return float(P[0]*T.r+T.x),float(P[1]*T.r+T.y)
# ---------------------------------------------------------------- the dark shapes that rush out over us
def dark(S,name,x,y,s,rot,flip=False,**k): S.sprite(name,x,y,scale=s,rot=rot,flip=flip,anchor=(.5,.5),tint=(.20,.13,.30),contrast=1.1,edge=0,**k)
def shape(S,k,x,y,s,ro):
    CA='assets/cut/cast/'
    if k=='claw':
        k_=s*1.35; r=math.radians(ro); T_=np.array([math.cos(r),math.sin(r)]); e=np.array([x+(236*T_[0]-78*T_[1])*k_,y+(236*T_[1]+78*T_[0])*k_]); c=np.array([TC[0]-30,TC[1]-60.]); D=np.hypot(*(c-e))
        if D>110:       # the forearm goes on, thinner and thinner, back into the light
            U=np.linspace(0,1,20)[:,None]; q=e*(1-U)**2+2*U*(1-U)*(e+T_*D*.5)+c*U*U; d=np.gradient(q,axis=0); d/=np.maximum(np.hypot(*d.T),1e-6)[:,None]; N=np.stack([-d[:,1],d[:,0]],1); w=lerp(30*k_,4.,1-(1-U)**1.5)*(1+.08*np.sin(U*40)); S.mesh('assets/cut/page/vellum.png',np.stack([q+N*w,q,q-N*w],1),shade=np.full((20,3),1.)*(.8+.2*np.sin(U*44)),tint=(.085,.058,.125))
        dark(S,CA+'sitter/foreR.png',x,y,k_,ro)
    elif k=='wing': dark(S,CA+'simurgh/wingR.png',x,y,s*1.5,ro)
    elif k=='horned': dark(S,'assets/cut/s10/sil_horned.png',x,y+45*s,s,ro)
    elif k=='giant': S.giant.draw(x,y+340*s,760*s,t=S.T,rot=ro,tint=(.17,.11,.26),edge=0,seed=62,pose=dict(armL=20,armR=-20))
    elif k=='sting': dark(S,C+f'sil_{k}.png',x,y,s*.86,ro)
#      start  what      flies to (degrees, 0 right, 90 down)   size  rot0  spin.  Five, one after the other, each to its own side; nothing passes before him while he throws himself down
RUSH=[(.5,'horned',-132,.92,-8,-14),(.875,'wing',-24,1.05,8,20),(1.25,'claw',172,1.1,6,8),(1.625,'giant',-80,.95,-6,10),(2.0,'sting',-148,.95,-20,30)]; FLY=.95
def rush(S,p,off=(0,0),grow_=1.):
    for t0,k,a,sz,r0,sp in RUSH:
        u=(p-t0)/FLY
        if not 0<=u<=1.01: continue
        s=.13*math.exp(2.95*u)*sz; d=1080*(math.exp(2.3*u)-1)/(math.e**2.3-1); r=math.radians(a); shape(S,k,TC[0]-50+math.cos(r)*d+off[0]*s,TC[1]-70+math.sin(r)*d*.72+off[1]*s,s*grow_,r0+sp*u)
# ---------------------------------------------------------------- his poses
K=lambda **k:k
def pose(b,**k): return {**b,**k}
def mixp(a,b,u):
    o={}
    for n in {**a,**b}:
        v,w=a.get(n,b.get(n)),b.get(n,a.get(n)); o[n]=tuple(lerp(i,j,u) for i,j in zip(v,w)) if isinstance(v,tuple) else lerp(v,w,u)
    return o
def wob(p,q,a):
    """he trembles: whole body, never the feet"""
    w=lambda f,k,s=0: a*k*math.sin(p*f+s); r=dict(q); r['lean']+=w(17,2.2); r['head']+=w(23,2.6,1); r['hy']+=w(19,2.); r['sk']+=w(13,5); r['c1']+=w(9,5); return r
stand=K(hx=0,hy=6,lean=2,head=-4,crest=0,fL=(-26,1),fR=(20,4),tL=0,tR=0,hL=(-46,-150),hR=(50,-152),sk=0,fw=.04,ls=1.,c1=12)
thrown=K(hx=16,hy=26,lean=20,head=-6,crest=28,fL=(-56,-4),fR=(46,8),tL=-14,tR=0,hL=(-58,-292),hR=(112,-186),sk=24,fw=.22,ls=.93,c1=80)
dive=K(hx=6,hy=62,lean=-26,head=0,crest=24,fL=(-34,2),fR=(56,6),tL=0,tR=20,hL=(-84,-246),hR=(20,-300),eR=1.,sk=22,fw=.2,ls=.78,c1=40)
curled=K(hx=30,hy=122,lean=-62,head=46,crest=30,fL=(-22,2),fR=(34,4),tL=0,tR=20,hL=(-40,-212),hR=(22,-212),eL=1.,eR=1.,sk=30,fw=.30,ls=.40,c1=30)
kneel=K(hx=14,hy=76,lean=-14,head=8,crest=10,fL=(-34,2),fR=(48,4),tL=0,tR=20,hL=(-70,-150),hR=(48,-130),sk=14,fw=.2,ls=.70,c1=24)
see=pose(stand,lean=6,head=12,hL=(-104,-206),hR=(56,-160),crest=8,sk=2,c1=18)
RUNS=[pose(stand,lean=-20,head=6,hy=16,fL=(-64,-8),fR=(52,-20),tL=-18,tR=44,hL=(-100,-214),hR=(70,-196),sk=26,fw=.2,c1=70),pose(stand,lean=-16,head=6,hy=2,fL=(4,-2),fR=(-14,-30),tL=0,tR=30,hL=(-66,-170),hR=(20,-160),sk=16,fw=.12,c1=54),pose(stand,lean=-20,head=6,hy=16,fL=(52,-20),fR=(-64,-6),tL=44,tR=-18,hL=(-40,-190),hR=(60,-150),sk=26,fw=.2,c1=70),pose(stand,lean=-14,head=6,hy=2,fL=(-12,-30),fR=(8,-2),tL=30,tR=0,hL=(-60,-180),hR=(40,-160),sk=16,fw=.12,c1=54)]
squat=pose(stand,hy=48,lean=-10,head=16,fL=(-30,2),fR=(30,4),hL=(-30,-120),hR=(60,-110),sk=6,fw=.16,ls=.84,c1=10)
hang=pose(stand,hx=4,hy=-4,lean=4,head=14,crest=16,fL=(-14,12),fR=(30,2),tL=30,tR=44,sk=10,fw=.12,c1=26)
heave=pose(stand,hx=-4,hy=30,lean=30,head=-8,crest=-10,fL=(-66,0),fR=(-10,4),tL=-22,tR=-6,sk=16,fw=.16,ls=.90,c1=40)
stepq=pose(stand,hx=4,hy=20,lean=18,head=-4,crest=4,fL=(-40,2),fR=(48,0),tL=0,tR=-14,sk=8,fw=.2,ls=.93,c1=28)
flung=[pose(stand,hx=0,hy=10,lean=34,head=-14,fL=(-96,-60),fR=(-70,-28),tL=-30,tR=-30,hL=(-20,-300),hR=(110,-250),sk=-44,fw=.2,c1=-40,crest=-30),pose(stand,hx=10,hy=60,lean=66,head=-14,fL=(-110,-96),fR=(-84,-60),tL=-50,tR=-40,hL=(60,-240),hR=(150,-190),sk=-64,fw=.22,c1=-60,crest=-30)]
back=pose(stand,hx=0,hy=128,lean=66,head=-30,crest=10,fL=(-116,-4),fR=(-66,2),tL=-30,tR=0,hL=(40,-6),hR=(134,-20),sk=-74,fw=.14,ls=.74,c1=-70)
reachc=pose(back,hR=(66,6),head=-6,lean=54)
rise=pose(kneel,lean=10,hL=(-74,-170),hR=(56,-150),head=-4)
aim=pose(stand,lean=-6,head=2,hy=10,fL=(-40,1),fR=(24,4),hL=(-104,-236),hR=(48,-168),sk=6,c1=20)
hope=pose(stand,lean=2,head=2,hy=4,hL=(-52,-176),hR=(66,-172),c1=8)
gasp=pose(stand,lean=14,head=-6,hy=14,hL=(-88,-236),hR=(92,-196),fL=(-44,0),fR=(30,4),sk=10,fw=.12,c1=40,crest=20)
hands=pose(stand,lean=4,head=4,hy=14,hL=(-27,-338),hR=(35,-342),eL=-1.,eR=1.,c1=24,crest=-12)
fallc=pose(gasp,hR=(98,-214))
def hinge(S): return S.tex(FD+'h_compass.png')
def held(S,k,rot):
    """the Compass in his fist, by its hinge"""
    return lambda f,d='R': S.sprite(hinge(S),*f[d],scale=.86*H*k/3130,rot=rot,anchor=(369.16/hinge(S).size[0],275.88/hinge(S).size[1]),shadow=.4,edge=.85,glint=.45)
def him(S,t,x,y,q,face,sw=None,k=1.,comp=None,hand='R',flip=False,grip='',wind=.4,h=H,light=(-1.,0.),**kw):
    """he, at once with the right hands. comp: turn of the Compass in his fist"""
    kk=dict(gripL='L' in grip or (comp is not None and hand=='L'),gripR='R' in grip or (comp is not None and hand=='R'),front='LR')
    if comp is not None: g=held(S,k*h/H,comp); kk['hold']=('front',lambda f:g(f,hand)); q=dict(q,**{'g'+hand:comp-60.})
    return Ac.actor(S,t,x,y,q,h=h*k,face=face,swap=sw,flip=flip,capes=((q.get('c1',10),1.,.86),),wind=wind,wave=wind,dim=(1.02,.98,.98),light=light,lit=.55,shade=.30,hot=(1.15,.80,1.25),cool=(.46,.36,.60),eyes=.1,**kw,**kk)
SHOCK=('shock',dict(eyes='wide')); GRIT=('concentrate',dict(eyes='left',brows='angry',mouth='grit')); CONC=('concentrate',dict(eyes='left',mouth='flat')); JOY=('happy',dict(eyes='left')); WOE=('worry',dict(eyes='left',brows='sad'))
def face(p): return pick(p,[(0,SHOCK),(3.125,CONC),(CATCH,GRIT),(SEEN,SHOCK),(PICK,CONC),(HOPE,JOY),(GASP,SHOCK),(WORRY,WOE)])
def mag(t): return keys(t,[(9.75,1.),(10.1,1.6),(RIP-.05,1.6),(RIP+.4,1.),(13.1,1.),(13.42,1.6)])         # the two moments that carry the story: he himself is nearer
HEADY=FLOOR-325*KH
def fool(S,t,p,T):
    """draws him; returns (x, lying)"""
    fc,sw=face(p); go=lambda x,q,y=FLOOR,**k:(him(S,t,x,y,q,fc,sw,**k),(x,k.pop('lie',0)))[1]; i=lambda t0:int((p-t0)*8+.01); u=lambda v:(v[0]/KH,v[1]/KH)
    if p<DIVE: return go(135,wob(p,thrown,.8),comp=-30,wind=1.)
    if p<UP:
        j=min(3,i(DIVE)); q=(thrown,dive,mixp(dive,curled,.7),curled)[j]; q=pose(q,hR=(60,-250)) if j==0 else q; x=(135,120,110,110)[j]; go(x,wob(p,q,.35 if j==3 else 0),wind=.6); return x,0
    if p<RUN: j=i(UP); return go((112,118,122)[min(j,2)],(kneel,mixp(kneel,see,.6),see)[min(j,2)],wind=.5)          # he has seen the flap: that is how to shut it
    if p<LEAP: j=i(RUN); return go((50,-30,-115,-200)[j],RUNS[j],y=FLOOR-(8,0,8,0)[j],wind=.9)          # four running steps to the edge
    if p<PULL:
        fx,fy=flaptip(S,T,haul(p)); 
        if p<CATCH: return go(-236,squat,wind=.3)
        if p<FEET: j=i(CATCH); x=fx+(34,44,48)[j]; y=min(FLOOR,fy+(372,366,362)[j]*KH*.99); q=hang; q=pose(q,lean=(-4,8,4)[j],sk=(-14,18,8)[j])          # he hangs on it, his feet off the floor; it comes down under his weight
        else:
            n=sum(p>=v-1e-6 for v in TUG); mv=n and p<TUG[n-1]+.125; ln=1+.16*n; x=fx+((70,96,112,112)[n] if not mv else (60,84,100)[n-1]); y=FLOOR; q=pose(stepq if mv or not n else heave)
            if not mv and n: q['lean']+=2.*math.sin(p*50); q['hy']+=3*n-3
        a,b=flaptip(S,T,haul(p),-12,6),flaptip(S,T,haul(p),-7,7); q=pose(q,hL=u((a[0]-x,a[1]-y)),hR=u((b[0]-x,b[1]-y)),gL=-20.,gR=-10.); return go(x,q,y=y,grip='LR',wind=.5)
    if p<PICK:
        if p<SPRING: fx,fy=flaptip(S,T,haul(p)); a,b=flaptip(S,T,haul(p),-12,6),flaptip(S,T,haul(p),-7,7); x=fx+128; return go(x,pose(stepq,lean=-8,hx=-10,fL=(-30,0),fR=(56,-10),tR=30,hL=u((a[0]-x,a[1]-FLOOR)),hR=u((b[0]-x,b[1]-FLOOR)),sk=20),grip='LR',wind=.8)          # it is stronger: he is jerked along
        j=min(3,i(SPRING)); x=(70,120,160,150)[j]; q=(flung[0],flung[1],back,back)[j]; q=reachc if p>=7.625 else q; return go(x,q,y=FLOOR-(40,46,0,0)[j],wind=.7 if j<2 else .2)
    CX=175.
    if p<STAND: j=i(PICK); return go((160,165,172)[j],(reachc,rise,mixp(rise,aim,.7))[j],comp=(150,20,60)[j],hand='R' if j<1 else 'L')
    if p<HOPE:
        a=2*math.pi*prog(p,DRAW0,DRAW1); r=0 if p<DRAW0 or p>=DRAW1 else 24; q=pose(aim,hL=(aim['hL'][0]+math.sin(a)*r,aim['hL'][1]-math.cos(a)*r)); m=mag(t); return go(CX+100*(m-1),q,y=HEADY+(FLOOR-HEADY)*m,k=m,comp=96+14*math.sin(a),hand='L',wind=.3)
    m=mag(t); y=HEADY+(FLOOR-HEADY)*m; X=CX+100*(m-1)
    if p<GASP: q=mixp(aim,hope,.6) if p<HOPE+.125 else hope; return go(X,q,y=y,k=m,comp=-14,hand='R',wind=.1)          # it holds. one breath
    if p<DROP: j=i(GASP); q=mixp(hope,gasp,(.6,1.12)[j]) if j<2 else gasp; return go(X,q,y=y,k=m,comp=-24,hand='R',wind=.6 if p>=RIP else .2)
    if p<WORRY: return go(X,fallc,y=y,k=m,wind=.6)          # the Compass has slipped out of his hand
    j=i(WORRY); return go(X,mixp(gasp,hands,(.35,.8)[j]) if j<2 else hands,y=y,k=m,wind=.4)
def compass(S,p):
    """on the floor, or falling out of his hand"""
    q=None
    if DIVE<=p<PICK: q=pick(p,[(DIVE,(290,120,60)),(1.125,(300,260,110)),(1.25,(262,FLOOR+20,170)),(1.375,(248,FLOOR+30,200))])
    elif DROP<=p<13.2: q=pick(p,[(DROP,(318,60,20)),(DROP+.125,(326,210,60)),(DROP+.25,(300,FLOOR+26,110)),(DROP+.375,(290,FLOOR+32,120))])
    if q: foot_shadow(S,q[0],FLOOR+44,130) if q[1]>FLOOR else None; S.sprite(FD+'h_compass.png',q[0],q[1],scale=.86*H/3130,rot=q[2],anchor=(.5,.5),shadow=.4,edge=.85,glint=.4)
def foot_shadow(S,x,y,w): S.points([(x,y)],[(w*2.2,w*.44)],(.04,.02,.07,.55))
# ---------------------------------------------------------------- the claw that comes round the edge
def claw(S,p,T,front=False):
    """the arm lies behind the flap; only the ends of its fingers come round the edge of the cloth and hold it"""
    if not CLAW<=p<7.25: return
    x,y=flaptip(S,T,haul(min(p,7.0)),-13,1); k=pick(p,[(CLAW,.62),(CLAW+.125,.20),(GRIP,0.),(PULL,.0),(SPRING,-.0),(7.0,.10),(7.125,.6)]); ro=pick(p,[(0,-4),(GRIP,6),(PULL,-10),(SPRING,-18)]); x+=52-430*k; y+=-112+60*k
    if front and (p<GRIP or p>=7.0): return
    S.sprite('assets/cut/cast/sitter/foreR.png',x+56,y,w=640,rot=ro,flip=True,anchor=(0.,.22),edge=.85,tint=(.96,.95,.98),**(dict(crop=(0,0,.20,1)) if front else {}))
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
    if j<2: b=ring([math.radians(SN)])[0]; S.points([b,b],[[(170,90)[j]]*2,[(50,20)[j]]*2],[(1.8,1.2,.4,.7),(2.6,2.3,1.6,1.)],blend='add')
# ---------------------------------------------------------------- the shot
def cam(S,t):
    z=keys(t,[(0,1.16),(.9,1.16),(1.9,1.04),(2.3,1.04),(3.0,1.22),(7.0,1.22),(7.6,.98),(9.75,.98),(10.1,2.25),(RIP-.05,2.25),(RIP+.4,.84),(13.1,.84),(13.42,2.2),(END,2.28)])
    x=keys(t,[(0,30),(.9,30),(1.9,10),(2.3,10),(3.0,-50),(7.0,-40),(7.6,30),(9.75,30),(10.1,92),(RIP-.05,92),(RIP+.4,40),(13.1,40),(13.42,150),(END,156)]); y=keys(t,[(0,20),(.9,20),(1.9,0),(2.3,0),(3.0,-62),(7.0,-62),(7.6,-10),(9.75,-10),(10.1,-150),(RIP-.05,-150),(RIP+.4,0),(13.1,0),(13.42,-160),(END,-164)]); S.camera(x,y,0,z)
def shake(S,t,t0,a,dur=.5):
    if t0<=t<t0+dur: u=(t-t0)/dur; e=a*(1-u)**2; S.shake=(S.shake[0]+e*math.sin(t*61),S.shake[1]+e*math.cos(t*73))
def act1(S,t):
    p=step(t); S.hm=None; cam(S,t); [shake(S,t,a,b) for a,b in((1.25,5),(TUG[0]+.125,3),(TUG[1]+.125,3),(TUG[2]+.125,3),(PULL,5),(LAND,9),(LINE,4),(RIP,8),(RIP+.25,16))]
    c0=S.cam[:]; far=SHUT0<=p<RIP+.375 and not getattr(S,'cpu',0)
    hl,sh,gr=haul(p),shut(p),grow(p); dr=DRAW0<=p<LINE; br=LINE<=p<RIP; ring=prog(p,DRAW0-.125,DRAW1-.125) if dr else 0. if br else 1.; hot=(1. if p<SHUT1 else .45) if dr else 0.
    fx=dict(between=(lambda:claw(S,p,S.TT)) if CLAW<=p<7.25 else None,haul=max(0.,hl),shut=sh,grow=gr,ring=ring,snap=0. if dr else 1.,ringhot=hot,ringw=1.25 if dr else 1.,white=1-smooth(prog(t,.04,.5)))
    S.TT=TT=TR.Tear(); TT.x,TT.y,TT.r,TT.shut,TT.zp,TT.op,TT.t=TC[0],TC[1],R0,sh,0.,1.,t; TT.G=1+gr*(TR.GROW-1); TT.Gw=TT.G**.55
    def page(): S.sprite(S.sky3,40,10,w=2560 if not far else 2900,bright=.86,glint=.55); return ktear(S,TC[0],TC[1],R0,t,**fx)
    if far:
        zb=min(max(c0[3]*.55,.78),1.3); S.camera(c0[0],c0[1],0,zb)
        with S.group(keep=True) as gp: T=page()
        S.camera(*c0[:4]); gp['tex'].build_mipmaps(); S.layer_sprite(gp,w=1920*c0[3]/zb,screen=True)
        with S.group(keep=True) as gm: S.layer_sprite(T.group,w=1920*c0[3]/zb,screen=True)
        T.group=gm; T.mask=gm['tex']; S.hm=gm
    else: T=page()
    T.t=t; L=S.project(*TC)
    if br: snapped(S,T,p)
    if dr and p<DRAW1: a=2*math.pi*ring; q=T.pt(TR.RING*math.sin(a),-TR.RING*math.cos(a)); S.points([q,q],[[150,150],[46,46]],[(1.6,.9,.25,.55),(2.4,1.9,1.1,.95)],blend='add')
    close=mag(t)>1.05
    with S.group(keep=True) as G:
        tw=lambda im:S.sprite(im,TX,TY-150*TW/660,w=TW,anchor=(.5,0))
        with S.group(keep=True) as gb: tw(S.twb)
        gb['tex'].build_mipmaps(); lit(S,gb,L,rw=5,rim=.7,dark=.12,amb=(.96,.90,.90))
        fw_=1. if not (CATCH<=p<FEET) else .55
        with S.group(keep=True) as gA: x_,_=fool(S,t,p,T)
        if not close: foot_shadow(S,x_+(0 if not LAND<=p<PICK else 30),FLOOR+8,(130 if not (1.25<=p<UP or LAND<=p<PICK) else 210)*fw_)
        compass(S,p)
        if not getattr(S,'cpu',0): gA['tex'].build_mipmaps()
        dropsh(S,gA,(9,14),.34,T.group); S.layer(gA)
        with S.group(keep=True) as gf: tw(S.twf)
        gf['tex'].build_mipmaps(); lit(S,gf,L,rw=6,rim=.75,dark=.22,amb=(.96,.89,.88))
    G['tex'].build_mipmaps(); dropsh(S,G,(18,30),.42,T.group,3.2); S.layer(G)
    if GRIP<=p<7.0:
        with S.group(keep=True) as gc: claw(S,p,T,True)
        S.layer(gc)
    if .45<p<3.05:
        with S.group(keep=True) as gs: rush(S,p,off=(-50,150),grow_=1.05)
        gs['tex'].build_mipmaps(); S.layer_sprite(gs,opacity=.50,flat=1.,flatcol=(.03,.015,.07),sharp=4.,screen=True,mask=G['tex'])
        with S.group(mask=T.mask,invert=True): dropsh(S,gs,(-40,60),.45,None,4.6)
        with S.group(keep=True) as gr_: rush(S,p)
        lit(S,gr_,L,rw=7,rim=.8,dark=.0,hem=0,inhole=True,amb=(1,1,1),rr=3.)
    S.post.update(fade=1-smooth(prog(t,0.,.34)),fcol=VIO,vig=.26,vcol=(.30,.22,.36),bloom=.34,paper=.26,sat=1.06)
