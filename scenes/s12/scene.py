"""s12 THE TEN THOUSAND FORMS, version 5 (24 Dec, second repairs after a stranger watched it). 31 s. The strangers of the whole world come out of the tear, one at a time, and look at him; he pushes them away and draws his circle; they turn to blank paper; and then something comes that he cannot send away.
IN: last picture of s11 (red sun). OUT: lapis field #101F5C full of small gold stars (first frame of s13). Version 1: scenes/s12/v1/, version 2: out/versions/s12_c1r1/"""
import os,sys,math
H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_); sys.path.insert(0,os.path.join(H_,'..','t_world'))
from kit import *
from kit.acting import beats
from kit.tear import tear,small
from kit.hands import fists
import numpy as np
from moves import flap,bow,tailwave
from form import Form,AX
from world import World
import skia,fall,fool12 as F12
DUR=31.0
A='assets/cut/s12/'; PL='assets/plates/s12/'; W='assets/cut/s12/w/'
# ------------------------------------------------------------------ the shots
N0=3.0       # he in front, the tear behind: they come out of it one after the other and land beside him
B0=6.25      # close: the turtle man leans in and smiles; he is seized with panic and strikes at him with the Compass
C0=10.5      # wide: the ring runs outward from the guest, they turn to blank paper
D0=13.125    # close: he sees what he has done; one finger touches the turtle man; the blue comes up; he feels it and turns
E0=18.125    # wide, the same place: the Form rises before the page; the hole goes away into the depth, up to the left
F0=22.5      # close: wonder; he leans back, the robe slides from his shoulders
G0=25.375    # he stands at the broken edge; the floor breaks under him
LEANS,SMILE,SHRINK=6.625,7.125,7.5                # the turtle man; he draws back from the smile
PANIC,LIFT,DRAW=8.25,8.875,9.625                  # panic: eyes and mouth open, the Compass clutched | he thrusts it at the guest's breast (there at 9.125), and holds | the legs open and draw the circle on the guest
RUN,RING0,RING1,LOWER=10.75,10.75,12.25,12.5      # the circle runs outwards; he takes his arms back
OPEN,REACH,TOUCH,PULL,SAD=13.625,14.125,14.625,15.125,15.5      # he sees it; one finger goes out; touches the cheek, and it gives; he pulls the finger away, the sheet rocks; he understands
BLUE,FEEL,TURN=16.5,16.875,17.375                 # the blue comes up behind him; he lifts his head: something is there; he turns, looks up
RISEN=20.375                                      # the whole Form is there; then its arms open
BACKL,SLIDE=23.125,23.75                          # he leans back to look higher, his arms sink; the robe slides
SPLIT,CRACK,TIPS,I0=fall.SPLIT,fall.CRACK,fall.TIPS,fall.I0   # the floor cracks | gives way | he drops | the camera goes with him (no cut)
RISE=13.375
def ot(t):
    """the Form keeps the clock of version 1, only slower"""
    return float(np.interp(t,[0,E0-.001,E0,RISEN,RISEN+.25,F0-.1,F0,G0],[13.,13.,15.4,17.5,20.0,21.35,21.4,21.5]))
def fclock(t): return float(np.interp(t,[I0,DUR],[22.625,25.0]))   # the clock of the fall
def F_(z): return 1600/(1600+z)
I_OLD=22.625                                         # the clock of the fall begins
def setup(S):
    v,e='out/scenes/s11.mp4',PL+'end11.png' # the last picture of s11 is always the newest one
    if os.path.getmtime(v)>os.path.getmtime(e): import subprocess; subprocess.run([sys.executable,os.path.join(H_,'last11.py')],check=False)
    S.tail=[q for q in (f'out/handover/s11_tail/{i:02d}.jpg' for i in range(18)) if os.path.exists(q)]; S.tail=S.tail if len(S.tail)==18 and os.path.getmtime(S.tail[0])>os.path.getmtime(v)-900 else []; [S.tex(q) for q in S.tail]
    S.P={n:Puppet(S,A+n+'_rig' if n=='oni' else f'assets/cut/cast/{n}') for n in ('oni','mask_lady','lord_jaguar','ethiopian_halo')}; S.form=Form(S); S.tex(A+'form/hair3.png'); S.W=World(S,None,night,BACK,ringtime); S.W.t0,S.W.t1,S.W.radius,S.W.centre=RING0,RING1,RT,RC
    S.hug=F12.load(S)
    S.st=dict(np.load(PL+'stars.npz')); S.star=S.tex('assets/cut/s13/parts/star.png'); S.stw=dict(xy=np.concatenate([S.st['xy']+np.array([3134.*i,2050.*j]) for i in(-1,0,1) for j in(-3,-2,-1,0,1)]),**{k:np.tile(S.st[k],15) for k in('sz','ph','ro')})
    for f in [PL+f for f in('silk.jpg','blue.jpg','stripB.png','sun0.png','sun1.png','dome.png','end11.png')]+[A+f'ftower_{n}.png' for n in('front','back')]+[A+f'fool_back/{n}.png' for n in('robe',)]+['assets/plates/s11/sun.png']: S.tex(f)
# ------------------------------------------------------------------ camera (smooth)
WIDE=(0.,13.,1.10)
def camera(t):
    if t<N0: return -372.,-66.,1.75
    if t<E0: return WIDE
    u=smoother(prog(t,E0+.25,RISEN+.25)); return 0.,lerp(WIDE[1],-252.,u),math.exp(lerp(math.log(WIDE[2]),math.log(.985),u))
def dusk(t): return smooth(prog(ot(t),13.4,17.6))
def night(t,k=1.): d=dusk(t)*k; return (lerp(1.,.97,d),lerp(1.,.95,d),lerp(1.,.93,d))      # the blank crowd keeps its clean cream
# ------------------------------------------------------------------ his circle runs outwards; what it passes is blank paper
RC=(-285.,92.); RR=(46.,)                              # on the breast of the turtle man, where the Compass has drawn it in the close picture
def RT(t): return lerp(RR[0],1330,prog(t,RING0,RING1)**1.35)
def ringtime(x,y):
    """the pose at which the circle has passed this place (plane z=0)"""
    d=math.hypot(x-RC[0],y-RC[1]); return max(RING0+.125,math.ceil((RING0+(RING1-RING0)*clamp((d-46)/1284,0,1)**(1/1.35))*8)/8)
BACK=dict(J=(.92,.89,.81),M=(.92,.86,.75),P=(.80,.735,.585),E=(.79,.70,.53),N=(.70,.60,.47))
INK=lambda name:.62 if name.startswith('ethiopian') else .60 if name=='mask_lady' else .66 # how blank the paper is; the rest is ink that shows through
ZR,ZA,ZT,ZB,ZC=300,260,120,60,-40
DEEP=lambda t,z:lerp(1.,{ZA:1.,ZB:.97}.get(z,.90),dusk(t))
# ------------------------------------------------------------------ the tear
TX_,TY_,TR=-588.,-172.,202.                          # in the picture plane
def tear_at(): return TX_,TY_,TR
def ends(k): return (abs(k)*0+TX_+k*TR,TY_+TR*(1.05-.22*k*k))  # a place on the sill, k -1..1, picture plane
# ------------------------------------------------------------------ the peoples: one of each. Place and height in the wide picture; place and height in the picture where they arrive; when
q_=lambda **k:k
WHO=dict( # name: wide (x,y,h,z), arrival (x,y,h), t0, sill, mirrored, paper, eyes, pose; lean: how he bends towards him when he has landed
 oni=q_(w=(-640,196,270,'ZA'),a=(-840,440,330),t0=0,k=0.,fl=False,pp='J',ey='right',q=q_(head=6,hand=20)),
 lord_jaguar=q_(w=(330,205,300,'ZA'),a=(760,480,450),t0=0,k=.55,fl=False,pp='M',ey='left',q=q_(torso=-2,head=8)),
 mask_lady=q_(w=(-300,200,300,'ZA'),a=(-215,460,465),t0=3.0,k=.45,fl=True,pp='J',ey='left',q=q_(head=6,hand=8),lean=q_(body=-6,head=9,hand=8)),
 ethiopian_halo=q_(w=(735,-95,300,'ZC'),a=(738,-262,330),t0=4.375,k=.12,fl=False,pp='E',ey='left',q={}))
JUMPQ=dict(mask_lady=q_(footL=12,footR=-12,hand=16,sleeve=-14),lord_jaguar=q_(legL=16,legR=-16,torso=4),oni=q_(legL=12,legR=-12,sleeve=-14,hand=20))
def put(S,n,x,y,h,z,t,p,flip,seed,paper,q,f,sq=1.,hot=0.,**fx):
    """one of them at a place of the picture plane. When his circle has passed he spins once like a card and is blank paper; and there he stays, as he stood"""
    tn=tuple(DEEP(t,z)*c for c in night(t)); T=ringtime(x,y-h*.5); k=round((p-T)*8) if p>=RUN else -9; bk=k>=2; w=1. if k<0 or k>4 else (.62,.14,.30,.62,.90)[k]
    if RUN<=p<T-.01 and n!='mask_lady': f='shock'
    a={**dict(shadow=.38,shadow_off=(4,7),shadow_blur=9,rim=.35),**fx}; a['tint']=tuple(c*d for c,d in zip(a.get('tint',(1,1,1)),tn))
    if n=='mask_lady' and p>=RUN: f='happy'                       # he smiled to the last, and the paper smiles still
    if w<1: q=dict(q); r=q.get(S.P[n].root,0); r=r if isinstance(r,tuple) else (r,); r=tuple(r)+(0,0,0,1,1)[len(r):]; q[S.P[n].root]=(*r[:3],r[3]*w,r[4])
    if hot>0: a['add']=(.10*hot,.03*hot,.12*hot)
    if bk:
        vr=.96+.08*rnd('paper',seed,n); col=tuple(c*d*vr for c,d in zip(BACK[paper],tn))
        def fig():
            if n=='mask_lady': backing(S,x-8,y-h*.278,h*.36*w,h*.30,(1,1,1),z)
            S.P[n].draw(x,y,h,t=t,pose=q,face=f,flip=flip,seed=seed,z=z,squash=sq,jitter=0.,shadow=0,rim=0,edge=0)
        sheet(S,fig,col,INK(n),shadow=.40+.2*dusk(t),shadow_off=(4,7),shadow_blur=9); return
    S.P[n].draw(x,y,h,t=t,pose=q,face=f,flip=flip,seed=seed,z=z,squash=sq,jitter=0. if p>=RUN else .6,**a)
def sheet(S,fig,col,ink,bend=None,**fx):
    """a figure as ONE sheet of blank paper: only the ink of its drawing shows through. bend(x,y) -> dx,dy,shade: the sheet gives"""
    with S.group(keep=True) as g: fig()
    if bend:
        c,r=65,37; X,Y=np.meshgrid(np.linspace(-960,960,c),np.linspace(-540,540,r)); dx,dy,sh=bend(X,Y); g0=g
        with S.group(keep=True) as g: S.mesh(g0['tex'],np.stack([X+dx,Y+dy],-1),shade=sh,uv=np.stack(np.meshgrid(np.linspace(0,1,c),np.linspace(1,0,r)),-1),screen=True)
    tx=g['tex']; tx.build_mipmaps(); S.layer_sprite(tx,0,0,1920,screen=True,sat=0.,contrast=1.3,bright=1.18,flat=ink,flatcol=col,rim=.45,edge=.55,**fx); tx.filter=(9729,9729)
def crowd(S,t,p,names):
    """as they stand round him in the wide picture"""
    for i,n in enumerate(WHO):
        if n in names: w=WHO[n]; x,y,h,z=w['w']; put(S,n,x,y,h,dict(ZA=ZA,ZB=ZB,ZC=ZC)[z],t,p,w['fl'],20+i,w['pp'],flap(n,min(p,RUN)*.62+.2*i,1.) if n=='ethiopian_halo' else w['q'],w['ey'])
# the first of them, alone: the monk with the gong
M_IN,M_ON,M_JUMP,M_LAND=.875,1.5,1.75,2.25
def monk(p):
    X,Y=(-468,196); H=232; x0,y0=ends(.30); y0+=3
    def inside(u): u=clamp(u/5.); return lerp(TX_+.225*TR,x0,u),lerp(TY_+.34*TR,y0-3+.16*TR,smooth(u)),lerp(.16*H,.56*H,u)
    if p<M_IN: return None
    if p<M_ON: x,y,h=inside((p-M_IN)*8+1); return 'in',x,y,h,ZR,1.,{},'right'
    if p<M_JUMP: return 'on',x0,y0,.62*H,ZR,(.93 if p<M_ON+.125 else 1.),dict(head=5,hand=-10),'right'
    j=(p-M_JUMP)*8/5+.2
    if j<1: return 'air',lerp(x0,X,smooth(j)),lerp(y0,Y,j**1.7)-math.sin(math.pi*j)*70,lerp(.62*H,H,smooth(j)),lerp(ZR,ZA,j),1.,JUMPQ['oni'],'down'
    return 'there',X,Y,H,ZA,(.86 if p<M_LAND+.125 else 1.),dict(head=6,hand=20),'right'
L_IN,L_ON,L_JUMP,L_LAND=2.0,2.125,2.375,3.0
def leap(p):
    """the second: he leaps in one high arc over the tower to the other side, clear of the Fool"""
    X,Y,H,_=WHO['lord_jaguar']['w']; x0,y0=ends(-.38); k=round((p-L_IN)*8)
    if k<0: return None
    if p<L_ON: u=(k+1)/3.; return 'in',lerp(TX_-.15*TR,x0,u),lerp(TY_+.3*TR,y0+20,u),lerp(.2*H,.56*H,u),ZR,1.,{}
    if p<L_JUMP: return 'on',x0,y0+3,.60*H,ZR,.92 if p<L_ON+.125 else 1.,WHO['lord_jaguar']['q']
    j=((p-L_JUMP)*8+1)/6.
    if j<1: return 'air',lerp(x0,X,j),(-70,-165,-196,-196,-40)[min(4,k-round((L_JUMP-L_IN)*8))],H*(.60,.56,.56,.60,.80)[min(4,k-round((L_JUMP-L_IN)*8))],lerp(ZR,ZA,j),1.,JUMPQ['lord_jaguar']
    return 'there',X,Y,H,ZA,.88 if p<L_LAND+.125 else 1.,WHO['lord_jaguar']['q']
# ------------------------------------------------------------------ the tower and the Fool
TX,TY=0,-20; FH=170                                     # his height on the tower
def tower_back(S,t):
    tn=night(t,.8); k=292/792; S.tw=dict(w=292,anchor=(393/792,0),z=ZT,tint=(tn[0]*1.08,tn[1]*1.0,tn[2]*.90),shadow=.4,shadow_off=(6,9),shadow_blur=12,rim=.25); S.ty=TY+18-182*k; S.sprite(A+'ftower_back.png',TX,S.ty,**S.tw)
def tower_front(S): S.sprite(A+'ftower_front.png',TX,S.ty,**S.tw)
HUGQ=dict(F12.HUG,torso=3,head=-6)
PANICF=('shock',dict(eyes='tiny',brows='sad',mouth='o'))                          # eyes wide open, all through the blow
CLUTCH=dict(torso=13,head=9,TL=24)                                             # he shrinks together round it; the tassel flies away from his face
AIM=dict(torso=8,head=7,TL=20,KX=330,KY=215,KG=62.,cl=30,dL=150,dR=235)        # both fists thrust it at the breast of the smiling guest
OPENC=dict(AIM,KG=76.,cl=2)                                                   # the legs have opened: the circle hangs between their points
WSTRIKE=dict(F12.HUG,**OPENC)
def shaken(q,p): i=round(p*8)%2; return {**q,'KG':q['KG']+(.5,-.5)[i],'head':q['head']+(-1,1)[i]}      # he trembles
AWEM=dict(mouth=(0,0,0,.60,.60))                          # wonder is a small open mouth; shock a wide one
def poses(L):
    """beats, each one the last with some numbers changed"""
    o=[]; q=dict(F12.HUG)
    for b in L: q={**q,**b['pose']}; o.append({**b,'pose':dict(q)})
    return o
SENT=poses([dict(t=0,pose=WSTRIKE,face=PANICF[0],swap=PANICF[1]),
            dict(t=LOWER,pose=dict(F12.HUG,torso=8,head=6,TL=0),face=PANICF[0],swap=PANICF[1],mv=3,ant=False)])
def fool_wide(S,t,p):
    lum=night(t,.1)
    if p<N0: F12.draw(S,S.hug,TX+18,TY+26,FH,dict(HUGQ,torso=5,head=-8,HT=5*math.sin(p*1.7)),'worry',t,swap=dict(eyes='left'),z=ZT,lum=lum)     # `worry`: he holds on to the Compass
    elif p<D0: a=beats(t,SENT,soft=0); F12.draw(S,S.hug,TX+18,TY+26,FH,dict(shaken(a['pose'],p) if p<LOWER else a['pose'],HT=3*math.sin(p*1.7)),a['face'],t,swap=a['swap'],z=ZT,lum=lum,jitter=0)
    else: F12.draw(S,S.hug,TX-18,TY+26,FH,UP1,'wonder',t,swap=dict(eyes='up',mouth='o'),flip=True,pose={**F12.rig(S.hug,UP1),**AWEM},z=ZT,lum=lum)
UP1=dict(F12.HUG,torso=4,head=13,TL=12)                         # he has turned to it (flip=True) and looks up
UP2=dict(F12.HUG,torso=10,head=19,KY=62.,KG=-3.,TL=10)          # leans back to look higher; his arms sink
# ------------------------------------------------------------------ shots A, C, E: the wide world
SILK=(1.03,.95,.80)
SUNX,SUNY=-236.,-206.
def sun(S,t):
    sy=0; T=ringtime(SUNX,SUNY); k=clamp((step(t)-T)*8+1,0,3)/3. if t>=RUN else 0.; tn=night(t) # his circle takes the sun as well: a blank paper disc
    S.sprite('assets/plates/s11/sun.png',SUNX,SUNY+sy,w=226,z=600,**(dict(flat=.90*k,flatcol=tuple(a*b for a,b in zip((.80,.765,.67),tn)),sat=1-.9*k,shadow=.30*k,shadow_off=(3,6),shadow_blur=10) if k>0 else {}))
def strip(S,t,p):
    """the ground of the Mexican books: it lies under the sea of the scroll all the time, and is seen when we draw back"""
    y=366; tn=night(t); fb=tuple(a*b for a,b in zip(BACK['M'],tn)); W_=S.tex(PL+'stripB.png').size[0]*.86
    S.W.wash(p,0,W_,y+70,lambda q,c,first:S.sprite(PL+'stripB.png',0,y,anchor=(.5,0),scale=.86,z=ZB,tint=tn,flat=.62*q,flatcol=fb,sat=1-.5*q,crop=c,**(dict(shadow=.4,shadow_off=(0,-6),shadow_blur=14) if first else {})))
def world(S,t,p):
    x,y,zm=camera(t); S.camera(x,y,0,zm); S.W._dt=None; to=ot(t); late=t>=C0
    if to<17.35:                                              # the painted page; in the end the blue has covered all of it, the tear too
        S.sprite(PL+'silk.jpg',-60,0,w=2900,z=900,tint=SILK)
        if t<N0: S.sprite(PL+'silk.jpg',-400,-60,w=1900,z=880,tint=SILK)
        S.W.japan_far(t,0.); sun(S,t); S.W.japan_near(t,0.)
        if late: S.W.ethiopia(t,20.); crowd(S,t,p,('ethiopian_halo',))
        m=monk(p) if t<N0 else None; l=leap(p) if t<N0 else None; k=(p-M_IN)*8
        def lord():
            if l: ph,a,b,h,z,sq,q=l; put(S,'lord_jaguar',a,b,h,z,t,p,False,22,'M',q,'left',sq,.7 if ph=='in' else .2 if ph=='on' else 0.,**(dict(shadow=0,rim=.15,tint=(.70,.64,.78)) if ph=='in' else {}))
        def him():
            if m: ph,a,b,h,z,sq,q,f=m; put(S,'oni',a,b,h,z,t,p,False,20,'J',q,f,sq,.9-.15*k if ph=='in' else .2 if ph=='on' else 0.,**(dict(shadow=0,rim=.15,tint=(.6+.08*k,.52+.10*k,.72+.05*k)) if ph=='in' else {}))
        a,b,r=tear_at(); t<E0 and tear(S,a,b,r,t,z=ZR,amb=(1.,.95,.84),between=(lambda:(m and m[0]=='in' and him(),l and l[0]=='in' and lord())) if (m and m[0]=='in') or (l and l[0]=='in') else None)
    if t>=E0: form(S,to,t,hole=lambda:hole_wide(S,t))
    tower_back(S,t); fool_wide(S,t,p); tower_front(S); S.W.shore(t,0.,174,ZA)
    if t<N0 and m and m[0]!='in': him()
    if t<N0 and l and l[0]!='in': lord()
    if late: crowd(S,t,p,('oni','mask_lady','lord_jaguar'))
    strip(S,t,p)
    dusk_town(S,t)
    if C0<=t<RUN: ring(S,RC[0],RC[1],RR[0],1.,0,w=3.5,emit=.35)
    if RUN<=t<RING1+.1: ring(S,RC[0],RC[1],RT(t),1.,0,w=lerp(3.5,6.,prog(t,RUN,RUN+.4)),emit=.35)
# ------------------------------------------------------------------ the hole stays in the picture to the end (screen places; the last one is the first of s13: (640,-262), radius 66)
def far_hole(S,x,y,r,t,am=1.):
    """the tear, far away in the blue: small and bright"""
    c=list(S.cam); S.camera(0,0,0,1); small(S,x,y,r,t-DUR,amb=tuple(lerp(a,b,am) for a,b in zip((1.,.95,.84),(.80,.72,.74))),white=.22*am); S.cam=c
def hole_wide(S,t):
    """the blue covers the page, but not the hole: it goes away into the depth, up to the left, and hangs there behind the arms"""
    z=WIDE[2]; u=smoother(prog(t,E0+.125,RISEN)); far_hole(S,lerp(TX_*z,-690,u),lerp((TY_-WIDE[1])*z,-345,u),math.exp(lerp(math.log(TR*z),math.log(84),u)),t,u)
def hole_fall(S,t):
    """above him; he falls away from it: at the end it is a third as large, where s13 has it"""
    far_hole(S,*fall.hole(t),t)
# ------------------------------------------------------------------ shot N: he in front, afraid; behind him they come out of the tear, one at a time, land round him and look at him
NTX,NTY,NTR=-650.,-175.,300.
NF=[dict(t=0,pose=dict(HUGQ,torso=3,head=-6),x=300),dict(t=WHO['mask_lady']['t0']+1.125,pose=dict(HUGQ,torso=8,head=-3),x=325,mv=3)]      # the first lands close to him: he draws back
NFY,NFH=1010,1190
def ground(S):
    S.sprite(PL+'silk.jpg',-60,40,w=2500,tint=SILK); S.sprite('assets/plates/s11/sun.png',-95,-215,w=400)
    S.sprite(W+'cloud4.png',60,215,w=2700,anchor=(.5,0),shadow=.35,shadow_off=(0,-6),shadow_blur=16,rim=.2,tint=(1.04,.99,.92))
def newcomer(S,n,t,p,i):
    """two poses in the light, two on the torn edge, four in the air; lands, and a little later bends towards him: who are you?"""
    w=WHO[n]; X,Y,H=w['a']; k=round((p-w['t0'])*8); fly=n=='ethiopian_halo'; kx=w['k']; x1,y1=NTX+kx*NTR,NTY+NTR*(1.05-.22*kx*kx); fx={}; sq=1.; hot=0.; q=w['q']
    if k<2: u=(k+1)/2.5; x,y,h=lerp(NTX+.6*kx*NTR,x1,u),lerp(NTY+.34*NTR,y1+.10*NTR,smooth(u)),lerp(.2*H,.55*H,u); hot=.8-.35*k; fx=dict(shadow=0,rim=.15,tint=(.66+.14*k,.60+.16*k,.76+.1*k)); q={}
    elif k<4: x,y,h=x1,y1+4,.62*H; sq=.92 if k==2 else 1.; hot=.2
    elif k<(9 if fly else 8):
        j=(k-3)/(6. if fly else 5.); q=JUMPQ.get(n,{}); h=lerp(.62*H,H,smooth(j)) if not fly else H*(.62,.60,.62,.70,.84)[k-4]; x=lerp(x1,X,smooth(j) if fly else j)
        y=lerp(y1,Y,j)-math.sin(math.pi*j)*(60+.14*abs(X-x1)) if not fly else (-60,-262,-372,-380,-300)[k-4]
    else:
        x,y,h=X,Y,H; sq=.88 if k==8 and not fly else 1.; e=clamp((k-9)/3.,0,1); e=e*e*(3-2*e)
        if 'lean' in w: q={a:lerp(q.get(a,0),w['lean'].get(a,0),e) for a in {**q,**w['lean']}}
    if fly: q=flap(n,p*.62+.2*i,1.); y+=0 if k<9 else 5*math.sin(2*math.pi*p*.31)
    S.P[n].draw(x,y,h,t=t,pose=q,face=w['ey'],flip=w['fl'],seed=20+i,squash=sq,jitter=.5,**{**dict(shadow=.42,shadow_off=(7,11),shadow_blur=14,rim=.35,add=(.10*hot,.03*hot,.12*hot)),**fx}); return k
def arrive(S,t,p):
    """nothing but the tear, the sun, he, and those who come: no scraps of land"""
    S.camera(0,0,0,1); ground(S); STAND=('oni','lord_jaguar'); seq=[n for n in WHO if n not in STAND and p>=WHO[n]['t0']]; K={n:round((p-WHO[n]['t0'])*8) for n in seq}
    inn=[n for n in seq if K[n]<2]; tear(S,NTX,NTY,NTR,t,amb=(1.,.95,.84),between=(lambda:[newcomer(S,n,t,p,i) for i,n in enumerate(WHO) if n in inn]) if inn else None)
    for i,n in enumerate(STAND): w=WHO[n]; X,Y,H=w['a']; S.P[n].draw(X,Y,H,t=t,pose=w['q'],face=w['ey'],seed=20+i,jitter=.5,shadow=.42,shadow_off=(7,11),shadow_blur=14,rim=.35)
    [newcomer(S,n,t,p,i) for i,n in enumerate(WHO) if n in seq and K[n]>=2]
    a=beats(t,poses(NF),soft=0); F12.draw(S,S.hug,a['x'],NFY,NFH,dict(a['pose'],HT=5*math.sin(p*1.7)),'worry',t,swap=dict(eyes='left'),shadow=.45,shadow_off=(12,18),shadow_blur=22)
# ------------------------------------------------------------------ shots B and D: close, he and the turtle man. The camera stands still
CX,CY,CH=120.,1290.,1600.                             # where he stands
def backing(S,x,y,w,h,col,z=0):
    """paper behind the gaps of a blank figure, so that no blue looks through him"""
    S.draw2d(lambda c:c.drawOval(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*[float(v) for v in col],1))),x=x,y=y,w=w+10,h=h+10,res=1,z=z)
CREAM=(1.0,.955,.85)
CHEEK=(-338.,-66.)                                     # where his finger meets the paper
def give(p):
    """how far the paper cheek gives under his hand: he presses, it bends away and stays bent; then it springs back and rocks"""
    return keys(p,[(0,0),(TOUCH-.01,0),(TOUCH,20),(TOUCH+.125,58),(TOUCH+.25,84),(PULL,84),(PULL+.125,-44),(PULL+.25,32),(PULL+.375,-20),(PULL+.5,11),(PULL+.625,-3),(PULL+.75,0)],ease=lambda u:u)
def turtle(S,t,p,blank):
    """he leans in and smiles; afterwards he is one sheet of paper, in the same pose, and still smiles"""
    a=beats(t,[dict(t=0,pose=dict(body=2,head=0),x=-570),dict(t=LEANS,pose=dict(body=-7,head=5,sleeve=-6),x=-470,mv=4)],soft=0); q=a['pose']; f='left' if p<SMILE else 'happy'; x=a['x']
    if not blank: S.P['mask_lady'].draw(x,640,900,t=t,pose=q,face=f,flip=True,seed=3,jitter=.5,shadow=.45,shadow_off=(10,16),shadow_blur=22,rim=.35); return
    g=give(p)
    def bend(X,Y):
        w=np.clip((420-Y)/900,0,1); d=np.exp(-(((X-CHEEK[0])/230)**2+((Y-CHEEK[1])/170)**2)); r=np.clip((X+960)/700,0,1); return -g*(1.1*w**1.6+.55*d)*r,g*.22*w*r,1-abs(g)/84*.30*np.sin(np.clip((X-CHEEK[0]+330)/330,0,1)*math.pi)*w**.5
    sheet(S,lambda:(backing(S,x-25,390,330,270,(1,1,1)),S.P['mask_lady'].draw(x,640,900,t=t,pose=q,face='happy',flip=True,seed=3,jitter=0.,shadow=0,rim=0,edge=0)),CREAM,.56,bend if abs(g)>.01 else None,shadow=.45,shadow_off=(10+g*.2,16),shadow_blur=22)
def other(S,t,p,blank):
    kw=dict(t=t,pose=dict(torso=-2,head=8),face='left',seed=4)
    if blank: sheet(S,lambda:S.P['lord_jaguar'].draw(815,700,690,jitter=0.,shadow=0,rim=0,edge=0,**kw),tuple(.96*c for c in CREAM),.72,shadow=.45,shadow_off=(10,16),shadow_blur=22)
    else: S.P['lord_jaguar'].draw(815,700,690,jitter=.5,shadow=.45,shadow_off=(10,16),shadow_blur=22,rim=.35,**kw)
CLOSE=[dict(t=0,pose=dict(HUGQ),face='worry',swap=dict(eyes='left')),
       dict(t=SHRINK,pose=dict(torso=8,head=-3),face='worry',swap=dict(eyes='left'),mv=3),                        # he shrinks from the smile
       dict(t=PANIC,pose=CLUTCH,face=PANICF[0],swap=PANICF[1],mv=2,ant=False),                                   # that one comes nearer: panic
       dict(t=LIFT,pose=AIM,face=PANICF[0],swap=PANICF[1],mv=3,ant=False),                                       # away! Both fists thrust the Compass at the smiling face; held
       dict(t=DRAW,pose=OPENC,face=PANICF[0],swap=PANICF[1],mv=4,ant=False)]                                     # its legs open, and between their points hangs the circle
AFTER=[dict(t=0,pose=dict(F12.HUG,torso=8,head=6),face=PANICF[0],swap=PANICF[1]),
       dict(t=OPEN,pose=dict(torso=1,head=-6),face='shock',swap=dict(eyes='left'),mv=3,ant=False),               # they are blank
       dict(t=REACH,pose=dict(torso=-5,head=-7,hL=0.,LX=-250,LY=60,LS=-1,OH=176),face='shock',swap=dict(eyes='left'),mv=5,ant=False),   # one finger goes out to the cheek
       dict(t=PULL,pose=dict(torso=0,head=-9,hL=1.,LX=398.,LY=388.,LS=1,OH=180),face='shock',swap=dict(eyes='left'),mv=3,ant=False),      # he pulls it away, back to the Compass
       dict(t=SAD,pose=dict(torso=-4,head=-12),face='sad',swap=dict(eyes='left'),mv=2,ant=False),                # paper. Both arms round the Compass
       dict(t=FEEL,pose=dict(torso=3,head=6),face='sad',swap=dict(eyes='left'),mv=2,ant=False)]                  # something is behind him: he lifts his head and listens
FING=350*.511                                          # from the wrist to the tip of the finger, on the screen
def aim_finger(S,q):
    """the wrist that brings the tip of the finger exactly to the cheek"""
    M=S.hug.solve(CX,CY,CH,pose=F12.rig(S.hug,q),jitter=0.,seed=5)['torso']; v=np.linalg.inv(M)@np.array([CHEEK[0]+FING,CHEEK[1]+4,1.]); return float(v[0]),float(v[1])
def closeup(S,t,p):
    blank=t>=D0; S.camera(0,0,0,1); S.sprite(PL+'silk.jpg',-60,40,w=2500,tint=SILK)
    sf=dict(flat=.90,flatcol=(.80,.765,.67),sat=.1,shadow=.30,shadow_off=(5,9),shadow_blur=16) if blank else {}
    S.sprite('assets/plates/s11/sun.png',-560,-150,w=640,**sf); pf=dict(flat=.62,flatcol=(.80,.775,.705),sat=.45) if blank else {}
    S.sprite(W+'cloud4.png',150,250,w=2700,anchor=(.5,0),shadow=.35,shadow_off=(0,-6),shadow_blur=16,rim=.2,tint=(1.04,.99,.92),**pf)
    if t>=BLUE: S.sprite(PL+'dome.png',0,lerp(600,-330,smooth(prog(t,BLUE,BLUE+1.25))),anchor=(.5,0),w=2800,tint=(.52,.61,.80),shadow=.5,shadow_off=(0,-8),shadow_blur=40,shadow_col=(.10,.06,.04)) # behind him
    b=smooth(prog(t,BLUE+.2,BLUE+1.)); kw=dict(shadow=.45,shadow_off=(12,18),shadow_blur=22,lum=(1-.12*b,1-.07*b,1+.05*b)); ht=5*math.sin(p*1.7)          # and its blue falls on him
    other(S,t,p,blank); turtle(S,t,p,blank)
    if DRAW<=p<C0:                                          # where the circle lies on him the colour is gone at once
        M=S.hug.solve(CX,CY,CH,pose=F12.rig(S.hug,dict(shaken(beats(t,poses(CLOSE),soft=0)['pose'],p),HT=ht)),jitter=0.,seed=5,t=t); (x0,y0),(x1,y1)=F12.tips(S.hug,M); C_=((x0+x1)/2,(y0+y1)/2,math.hypot(x1-x0,y1-y0)/2)
        with S.group(keep=True) as gm: S.draw2d(lambda c:c.drawCircle(0,0,C_[2],skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1,1,1,1))),x=C_[0],y=C_[1],w=2*C_[2]+8,h=2*C_[2]+8,res=1)
        with S.group(mask=gm['tex']): turtle(S,t,p,True)
    if p>=TURN:                                              # he turns round and looks up
        k=round((p-TURN)*8); q=dict(UP1,torso=(3,2,3,4)[min(k,3)],head=(4,0,7,13)[min(k,3)],HT=ht+(20,26,-14,6,0)[min(k,4)]); fl=k>=1; pq={**F12.rig(S.hug,q),**AWEM}
        if k<2: pq['root']=(0,0,0,(.62,.45)[k],1.)
        F12.draw(S,S.hug,CX+(6,14,20)[min(k,2)],CY,CH,q,'wonder',t,swap=dict(eyes='up',mouth='o'),flip=fl,pose=pq,**kw); return
    a=beats(t,poses(AFTER if blank else CLOSE),soft=0); q=dict(shaken(a['pose'],p) if not blank and p>=LIFT+.375 else a['pose'],HT=ht)
    if blank and PULL<=p<TURN:                               # the same way back: off the cheek, down, home
        k=round((p-PULL)*8); q.update(dict(hL=1.,LS=1) if k>2 else dict(hL=0.,LS=-1,LX=(-70,-60,-20)[k],LY=(80,290,430)[k],OH=(180,172,158)[k]))
    if blank and REACH<=p<PULL:                              # under his arm, forward, up to the cheek; four poses, then he follows the paper as it gives
        k=round((p-REACH)*8); X_,Y_=aim_finger(S,{**q,'hL':0.,'LS':-1,'OH':176,'LX':-250,'LY':60})
        if k<1: q.update(hL=1.,LS=1)
        else: q.update(hL=0.,LS=-1,LX=(-40,-130,X_+165)[k-1] if k<4 else X_-give(p)/.511*.78,LY=(430,300,Y_+20)[k-1] if k<4 else Y_,OH=(150,168,176)[k-1] if k<4 else 176)
    M=F12.draw(S,S.hug,CX,CY,CH,q,a['face'],t,swap=a['swap'],open_=False,hand='finger' if q['hL']<.8 else None,jitter=0 if PANIC<=p<C0 else .5,**kw)
    if DRAW<=p<C0: ring(S,*C_,1.,0,w=9.,emit=.5)       # always from point to point: the Compass makes it
# ------------------------------------------------------------------ shot F: his face. The robe slides
FX,FY,FFH=-420.,1320.,1600.
AWECAM=(-155.,-28.,0,2.45)                             # its faces are where he looks
def awe(S,t,p):
    # he leans back to look higher, his arms sink, his shoulders drop: that is why the robe slides
    S.camera(0,0,0,1); form(S,ot(t),t,cam=AWECAM,hole=lambda:far_hole(S,-345,-404,98,t)); S.camera(0,0,0,1)
    g=smooth(prog(t,F0,F0+.9)); lum=(1.02+.16*g,.98+.08*g,.96-.06*g); q=beats(t,[dict(t=0,pose=UP1),dict(t=BACKL,pose=UP2,mv=4,ant=False)],soft=0)['pose']; q=dict(q,HT=5*math.sin(p*1.7)); F=S.hug; pq={**F12.rig(F,q),**AWEM}
    v=round((p-SLIDE)*8); M=F.solve(FX,FY,FFH,pose=pq,flip=True,jitter=.0,seed=5,t=t)
    if v<len(SL): sx=1.24; robe(S,M['torso']@np.array([[1.03*sx,0,328-628*1.03*sx],[0,1.03,97-150*1.03],[0,0,1.]]),max(v,-1),lum)
    F12.draw(S,F,FX,FY,FFH,q,'wonder',t,swap=dict(eyes='up',mouth='o'),flip=True,pose=pq,robe=False,jitter=0,lum=lum,shadow=.45,shadow_off=(12,18),shadow_blur=22,rim=.45)
SL=[(0,0,0.),(70,0,.25),(190,40,.5),(300,150,.8),(300,230,1.),(300,230,1.),(420,360,1.),(640,600,1.),(960,930,1.),(1400,1380,1.),(1900,1880,1.),(2500,2500,1.),(3200,3200,1.)]
def robe(S,M,v,lum):
    """a red cloth with its weight: first one shoulder, then the other; it hangs a moment at his elbows; then it goes down"""
    dl,dr,c=SL[max(0,v)]; n,m=46,17; vv=np.linspace(0,1,n)[:,None]; u=np.linspace(0,1,m)[None]; X=u*1256+c*34*np.sin(vv*22+u*3.)*(1-vv)+(.5-u)*c*190*np.exp(-vv*5.); Y=vv*2568*(1-.10*c)+dl*u+dr*(1-u)+c*26*np.sin(u*9+vv*4)*(1-vv)+c*150*(4*u*(1-u))*np.exp(-vv*7.)
    x=M[0,0]*X+M[0,1]*Y+M[0,2]; y=M[1,0]*X+M[1,1]*Y+M[1,2]; sh=1.-.34*c*(.5-.5*np.cos(vv*22+u*3.+.7))*np.exp(-vv*1.6)*np.ones_like(u); S.mesh(A+'fool_back/robe.png',np.stack([x,y],-1),shade=sh,tint=lum)
# ------------------------------------------------------------------ shot G: from behind. The broken edge of the floor crumbles under his foot
def ragged(P_,seed=5,n=5,a=1.5):
    g=np.random.default_rng(seed); o=[]
    for i,(x0,y0) in enumerate(P_):
        x1,y1=P_[(i+1)%len(P_)]; l=math.hypot(x1-x0,y1-y0); nx,ny=-(y1-y0)/l,(x1-x0)/l
        for j in range(n): u=j/n+(g.uniform(-.06,.06) if j else 0); d=g.uniform(-a,a) if j else 0; o.append((x0+(x1-x0)*u+nx*d,y0+(y1-y0)*u+ny*d))
    return o
CHUNK=ragged([(22,24),(40,16),(66,18),(82,27),(74,41),(52,46),(30,41)])        # the piece of floor that breaks off (stage units about the tower)
def poly(c,P_,col=(1,1,1,1)): q=skia.Path(); q.addPoly([skia.Point(float(a),float(b)) for a,b in P_],True); c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col)))
GCAM=(40.,-40.,0.,3.7); GFORM=(-85.,172.,0,3.3)
def broken(S,t,p,him):
    """the tower with the broken floor; him(): he, between its back and its front"""
    fell=p>=CRACK; x0,y0=50,30
    if fell:
        with S.group(keep=True) as h: S.draw2d(lambda c:poly(c,[(a-x0,b-y0) for a,b in CHUNK]),key='chunkm',x=TX+x0,y=TY+y0,w=80,h=60,res=8,z=ZT)
        with S.group(mask=h['tex'],invert=True): tower_back(S,t)
        S.draw2d(lambda c:poly(c,[(a-x0,b-y0) for a,b in CHUNK],(.10,.05,.03,.9)),key='chunkd',x=TX+x0,y=TY+y0,w=80,h=60,res=8,z=ZT)
    else:
        tower_back(S,t)
        if p>=SPLIT: n=(len(CHUNK)*(round((p-SPLIT)*8)+1))//4; S.draw2d(lambda c,n=n:split(c,[(a-x0,b-y0) for a,b in CHUNK][:n+1]),key=f'split{n}',x=TX+x0,y=TY+y0,w=80,h=60,res=8,z=ZT)     # first it cracks
    heap(S,t,p); him()
    if fell:
        with S.group(mask=h['tex'],invert=True): tower_front(S)
    else: tower_front(S)
    if fell:
        w=max(0.,p-TIPS); X,Y,rt=TX+x0+fall.VX/3.7*w,TY+y0+4+fall.V0/3.7*w+(fall.G/3.7+45)*w*w,7+34*w+60*w*w; k=292/792; kw=dict(x=X,y=Y,z=ZT,rot=rt)
        S.draw2d(lambda c:poly(c,[(a-x0,b-y0+6) for a,b in CHUNK],(.30,.19,.11,1)),key='slabside',w=80,h=70,res=8,shadow=.45,shadow_off=(3,6),shadow_blur=6,**kw)
        with S.group(keep=True) as h2: S.draw2d(lambda c:poly(c,[(a-x0,b-y0) for a,b in CHUNK]),key='chunkm',w=80,h=60,res=8,**kw)
        f2={**S.tw,'anchor':((393*k+x0)/292,(TY+y0-S.ty)/(852*k)),'shadow':0}
        with S.group(mask=h2['tex']): S.sprite(A+'ftower_back.png',X,Y,rot=rt,**f2)
        S.draw2d(lambda c:outline(c,[(a-x0,b-y0) for a,b in CHUNK]),key='slabline',w=80,h=60,res=8,**kw)
        for i,(dx_,dy_,r_,vx) in enumerate(((40,34,3.6,12),(56,30,2.6,26),(30,36,2.0,-10),(66,34,1.8,34))): w=max(0.,t-CRACK-.05*i); S.draw2d(lambda c,r_=r_,i=i:stone(c,r_,i),key=f'stone{i}',x=TX+dx_+vx*w,y=TY+dy_+200*w*w+14*w,w=14,h=14,res=8,z=ZT,rot=200*w*(1 if i%2 else -1),shadow=.3,shadow_off=(1,2),shadow_blur=3)
def split(c,P_): q=skia.Path(); q.addPoly([skia.Point(float(a),float(b)) for a,b in P_],False); c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.09,.04,.03,1),Style=skia.Paint.kStroke_Style,StrokeWidth=2.6,StrokeJoin=skia.Paint.kRound_Join))
def edge_shot(S,t,p):
    """he stands at the broken edge and looks up; the floor cracks round his feet, gives way, and he drops. One puppet from here to the end"""
    S.camera(*GCAM); form(S,I_OLD,t,cam=GFORM); hole_fall(S,t); S.camera(*GCAM); lum=(1.08,1.05,1.0)
    if p<CRACK: q=dict(UP1,torso=5,head=15,legL=-9,shinL=4,legR=9,shinR=-4,HT=6*math.sin(p*1.7)); him=lambda:F12.draw(S,S.hug,TX+fall.FEET[0],TY+fall.FEET[1],FH,q,'wonder',t,swap=dict(eyes='up',mouth='o'),flip=True,pose={**F12.rig(S.hug,q),**AWEM},robe=False,z=ZT,lum=lum,seed=13,jitter=.3)
    else: him=lambda:None
    broken(S,t,p,him)
    if p>=CRACK: S.camera(0,0,0,1); fall.body(S,t,p,lum)
def outline(c,P_): q=skia.Path(); q.addPoly([skia.Point(float(a),float(b)) for a,b in P_],True); c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.20,.10,.05,1),Style=skia.Paint.kStroke_Style,StrokeWidth=.6))
# ------------------------------------------------------------------ small drawings
def heap(S,t,p):
    """the robe falls in on itself: the hem stays where it is, the cloth comes down in folds, spreads, and stays on the floor"""
    v=9.; sy,sx=pick(v,[(0,(.99,1.)),(.125,(.86,1.03)),(.25,(.60,1.12)),(.375,(.33,1.30)),(.5,(.17,1.52)),(.625,(.23,1.40)),(.75,(.20,1.46))]); n,m=60,15; w,h=61.,124.7; c=1-sy; tn=(1.,.97,.95)
    S.draw2d(lambda q:q.drawOval(skia.Rect.MakeXYWH(-40,-7,80,14),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.10,.03,.02,.62),ImageFilter=skia.ImageFilters.Blur(4,4))),key='heapsh',x=TX+1,y=TY+24,w=130,h=50,res=3,z=ZT,opacity=c)
    u=np.linspace(0,1,m)-.5; r=np.linspace(0,1,n); f=np.sin(r*2*math.pi*4.5+.6); y=-h*sy*(1-r)+f*5.2*c**1.5; bulge=(1+.30*c*np.cos(r*2*math.pi*4.5)*.6)*(.62*c+(1-c)+.75*c*r**.6); X=TX-2+w*sx*u[None]*bulge[:,None]+(4.*c*np.sin(r*19+1.))[:,None]; Y=TY+27+y[:,None]+(3.4*c*np.sin(u*17+r[:,None]*9)+6.*c*(1-4*u**2)*r[:,None]**2)
    sh=1.02-.50*c*(.5-.5*np.cos(r*2*math.pi*4.5+.5))[:,None]*np.ones(m)+.16*c*np.sin(u*17+r[:,None]*9+1); S.mesh(A+'fool_back/robe.png',np.stack([X,Y],-1),shade=np.clip(sh,.3,1.2),z=ZT,tint=tn)
def stone(c,r,i):
    g=np.random.default_rng(40+i); a=np.sort(g.uniform(0,2*math.pi,7)); P=skia.Path(); P.addPoly([skia.Point(float(r*math.cos(q)*g.uniform(.8,1.15)),float(r*.8*math.sin(q)*g.uniform(.8,1.15))) for q in a],True)
    c.drawPath(P,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.80,.62,.42,1))); c.drawPath(P,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.22,.13,.08,1),Style=skia.Paint.kStroke_Style,StrokeWidth=.45)); [c.drawLine(-r*.4+j*r*.35,-r*.3,-r*.1+j*r*.35,r*.4,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.28,.17,.1,.8),StrokeWidth=.3)) for j in range(3)]
def ring(S,x,y,r,a=1.,z=0,arc=1.,a0=-90.,w=3.,emit=.10):
    """w: width on the screen in pixels, however near the camera is"""
    if a<=0 or r<2: return
    w=w/(S.cam[3]*F_(z))
    def fn(c):
        O=skia.Rect.MakeLTRB(-r,-r,r,r); P=lambda col,wd,bl=0: skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=wd,Color4f=skia.Color4f(*col),StrokeCap=skia.Paint.kRound_Cap,**({'ImageFilter':skia.ImageFilters.Blur(bl,bl)} if bl else {})); g=lambda p: c.drawOval(O,p) if arc>=1 else c.drawArc(O,a0,360*arc,False,p)
        g(P((.16,.07,.02,.55*a),w*1.5,w*.55)); g(P((.93,.62,.12,a),w)); g(P((1.,.90,.52,a),w*.42))
    d=int(2*r+60); S.draw2d(fn,x=x,y=y,w=d,h=d,z=z,emit=emit*a)
# ---------------------------------------------------------------- the Universal Form (smooth 24; it has its own calm camera)
K0=.272; HY=190.; IN0,IN1=22.1,25.0; MEND=19.6; HX_,HY_=70.4,109.1 # an open place of pure night at the Form's own left side, where the heart is
def near(t): return fall.near(t,smoother(prog(t,IN0,IN1+.05))) if t>=I_OLD else 0.
FZ,FY0=2.15,62.
def formcam(S,main,t):
    """it is far away and huge: when we stand close to him it is only twice as large, and when we draw back it comes into the picture whole"""
    w=math.log(main[3]/.985)/math.log(2.95/.985); z=FZ**w; v=(1/z-1)/(1/FZ-1); S.camera(1.27*main[0],FY0*v,0,z)
def form(S,t,T,cam=None,hole=None):
    """t: the Form's own clock (ot), T: the clock of the film; cam: a camera of its own (close shots)"""
    if t<=RISE: return
    main=list(S.cam); u=near(t); M=math.exp(math.log(MEND)*u); q=(1-smoother(prog(u,.35,1)))/M; S.camera(*cam) if cam else S.camera(*fall.cam(t),0,M) if t>=I_OLD else formcam(S,main,t); M=max(M,S.cam[3] if cam and t<=I_OLD else 0); closer=cam is not None and t<I_OLD; g=smooth(prog(t,23.95,24.9))
    F=S.form; F.im['hair']='assets/cut/s12/form/'+('hair3.png' if t>=I_OLD else 'hair2.png'); rise=smoother(prog(t,RISE,17.5)); Y=HY+(1-rise)*780; k=K0; al=1-g
    dm=smoother(prog(t,RISE,17.3)); veil=dict(flat=.90*(1-smooth(prog(t,15.5,17.2))),flatcol=(.085,.145,.29)) # it comes out of the blue, and clears as it rises above him
    if g<1:
        S.sprite(PL+'blue.jpg',0,-960,anchor=(.5,0),w=2700,tint=(.52,.61,.80)) if dm>=1 else S.sprite(PL+'dome.png',0,lerp(400,-940,dm),anchor=(.5,0),w=2800,tint=(.52,.61,.80),shadow=.5,shadow_off=(0,-8),shadow_blur=40,shadow_col=(.10,.06,.04)); ga=smooth(prog(t,14.4,17.6)); breath=lambda ph:.5+.5*math.sin(2*math.pi*(T-19.)/4.6-ph)
        for i,ph in ((1,.9),(0,0.)): b=breath(ph); S.sprite(PL+f'sun{i}.png',0,Y-60,w=2520*(.985+.015*b)*lerp(.55,1.,ga),opacity=ga*(.62+.38*b)*lerp(1.,.62,smooth(prog(t,20.,21.))),bright=1.+.5*b,gild=.45,rot=(1. if i else -1.)*(T-23)*.12)   # long rays in one stroke from the shoulders to the edge
        S.points([(0,Y-80)],2300,(.95,.60,.20,.06*ga*(.6+.4*breath(.4))),blend='add')
        if hole: hole()
        if M<7:
            sh_=dict(shadow=.5,shadow_off=(3,8),shadow_blur=14); F.halo(0,Y,k,t,20.55,.045,.5,dict(sh_,flat=.42,flatcol=(.08,.14,.27),sat=1.1,shadow=.35),((1.5,.72,.42),(1.45,1.12,.45),(1.2,1.2,1.2),(1.0,1.12,.52),(1.4,1.05,.72)))
            F.wheel(0,Y,k,t,20.0,.08,.55,dict(sh_,bright=1.22,sat=1.28,contrast=1.04),dict(bright=1.08))
    F.body(0,Y,k,**veil,bright=1.06,sat=1.05,shadow=.5*al,shadow_off=(0,10),shadow_blur=24)
    if M>1.02: F.part('breast',0,Y-F.YH*k,k,bright=1.06,sat=1.05,opacity=smooth(prog(M,1.02,1.4)))
    if M<7: S.draw2d(lambda c:c.drawOval(skia.Rect.MakeXYWH(-36,-13,72,26),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.062,.108,.345,1),ImageFilter=skia.ImageFilters.Blur(1.5,1.5))),key='neck',x=2,y=Y-223,w=90,h=44,res=6,opacity=smooth(prog(t,16.6,17.4)))       # the bare lilac under the lowest chin becomes night
    if M<7: F.heads(0,Y,k,lambda r:smoother(prog(t,14.2+(3-r)*.22,16.6+(3-r)*.28)),dict(**veil,shadow=.32,shadow_off=(3,4),shadow_blur=8,bright=1.1,sat=1.08))
    dk=smooth(prog(t,16.3,17.5))*(1-smooth(prog(u,.05,.35)))*(t<I_OLD)
    if dk>0: S.draw2d(lambda c:c.drawOval(skia.Rect.MakeXYWH(-96,-120,192,240),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(0.045,.032,.055,.70),ImageFilter=skia.ImageFilters.Blur(52,52))),key='dark',x=2,y=150,w=620,h=660,opacity=dk) # a quiet dark place in the breast, right behind him
    # the stars inside: the strands are night from the start, the very stars of the next scene kindle between them
    n=1.; st=.72*smooth(prog(t,15.2,17.2))+.28*smooth(prog(t,19.9,21.6))
    if t>RISE:
        with S.group(keep=True) as h: F.part('hair',0,Y-F.YH*k,k)
        with S.group(mask=h['tex'] if g<1 else None):
            F.part('hair',0,Y-F.YH*k,k,opacity=n)
            if g>0: S.draw2d(flat_lapis,key='lapis',screen=True,opacity=g)
            stars(S,t,math.exp(math.log(5.)*(u-1))*(3.3 if closer else 1.),st)
    if M<(7 if t<I_OLD else 15): X,Y_=(3622-AX)*k,Y+(3352-F.YH)*k; b=F.P['R0']['box']; F.arm_at('R0',X,Y_,k,-40,True,img='w_R0',p=(b[0]+145/F.K,b[1]+171/F.K),crop=(0,0,1,.545),**veil,bright=1.06,sat=1.05,shadow=0. if closer or t>=I_OLD else .4,shadow_off=(2,5),shadow_blur=10) # near, its shadow would end in a hard edge on the forearm
    S.camera(*main)
def flat_lapis(c): import skia; c.drawColor(skia.Color4f(.063,.122,.361,1.))
def stars(S,t,z,a):
    """what s13 draws on its first frame, seen from further away"""
    d=S.st if t<I_OLD or t>24.75 else S.stw; xy=d['xy']*z+(0. if t<I_OLD else np.array([0.,fall.star_off(t)])); T=t-25.; tw=(.78+.32*np.sin(T*1.7+d['ph'])*np.sin(T*.63+d['ph']*3))*a; sz=d['sz']*z**.7; m=(np.abs(xy[:,0])<1000)&(np.abs(xy[:,1])<570); xy,tw,sz,ro=xy[m],tw[m],sz[m],d['ro'][m]
    k=S.cam[3]; w=(xy/k)+np.array([S.cam[0],S.cam[1]]); s=1/k # drawn through the Form's camera, so give stage sizes
    S.points(w,sz*2.6*s,np.stack([.9*tw,.62*tw,.22*tw,.16+0*tw],1),blend='add'); S.points(w,sz*.42*s,np.stack([1.5*tw,1.15*tw,.6*tw,a+0*tw],1)); S.points(w,sz*1.9*s,np.stack([1.7*tw,1.32*tw,.70*tw,a+0*tw],1),rot=ro,img=S.star)
# ------------------------------------------------------------------ the evening of s11 is a sheet of paper
def edge_x(t): return keys(t,[(.3,1090),(1.6,-1120)],ease=lambda u:ease_io(u,1.8))
def dusk_town(S,t):
    """the evening over the town (the last picture of s11, one sheet of paper) lies on a painted scroll; it is rolled away, and the sun was on the scroll all the time"""
    if t>=1.6: return
    e=edge_x(t); im=S.tail[min(17,int(t*24+.5))] if S.tail else PL+'end11.png' # s11 goes on living on the sheet: its next 18 frames, then still
    S.sprite(im,-960,0,w=1920,anchor=(0,.5),screen=True,crop=(0,0,clamp((e+960)/1920),1)) if e<960 else S.sprite(im,0,0,w=1920,screen=True)
    S.draw2d(lambda c:roll(c,27),key='roll',x=e,y=0,w=260,h=1120,screen=True)
def roll(c,r):
    import skia
    P=skia.Paint(AntiAlias=True); P.setShader(skia.GradientShader.MakeLinear([(r,0),(r+70,0)],[skia.Color4f(.05,.03,.03,.42).toColor(),skia.Color4f(.05,.03,.03,0).toColor()])); c.drawRect(skia.Rect.MakeLTRB(r-4,-560,r+70,560),P)
    cs=[(.30,.25,.20),(.66,.61,.52),(.88,.85,.77),(.80,.76,.68),(.50,.45,.38),(.26,.21,.17)]; P=skia.Paint(AntiAlias=True); P.setShader(skia.GradientShader.MakeLinear([(-r,0),(r,0)],[skia.Color4f(*q,1).toColor() for q in cs],[0,.16,.42,.62,.86,1])); c.drawRect(skia.Rect.MakeLTRB(-r,-560,r,560),P)
    P=skia.Paint(AntiAlias=True,Color=skia.Color(90,70,52,90),StrokeWidth=1.2,Style=skia.Paint.kStroke_Style)
    for i,u in enumerate((-.72,-.35,.2,.6)): c.drawLine(r*u,-560,r*u+2*math.sin(i*3),560,P)
# ------------------------------------------------------------------
def falling(S,t,p):
    """no cut: he goes over the edge, the tower slides away up and to the left, and there is nothing but the Form and him"""
    to=fclock(t); w=smoother(prog(t,I0,I0+1.1)); M=fall.M_(to); a=fall.cam(to,t); z=math.exp(lerp(math.log(GFORM[3]),math.log(M),w)); b=(1/z-1/GFORM[3])/(1/M-1/GFORM[3]) if abs(M-GFORM[3])>1e-3 else w; b=lerp(w,b,.5)
    S.camera(0,0,0,1); form(S,to,t,cam=(lerp(GFORM[0],a[0],b),lerp(GFORM[1],a[1],b),0,z)); hole_fall(S,t); u=t-I0
    if u<1.4: dx,dy=fall.tower(t); S.camera(GCAM[0]-dx/GCAM[3]*1720/1600,GCAM[1]-dy/GCAM[3]*1720/1600,0,GCAM[3]); broken(S,t,p,lambda:None)
    S.cam=[0.,0.,0.,1.,0.]; fall.draw(S,to,t,p); w=smooth(prog(to,24.0,24.4)); S.post.update(bloom=lerp(.4,.45,w),paper=lerp(.5,.42+.08*(25-to),w),vig=lerp(.34,.30,w))
def draw(S,t):
    p=step(t)
    if t>=I0: falling(S,t,p); return
    if N0<=t<B0: arrive(S,t,p)
    elif B0<=t<C0 or D0<=t<E0: closeup(S,t,p)
    elif F0<=t<G0: awe(S,t,p)
    elif t>=G0: edge_shot(S,t,p)
    else: world(S,t,p)
    g=smooth(prog(t,.3,1.4)); S.post.update(bloom=.4*g,paper=.5*g,vig=.34*g,sharpen=.12*g,grain=.022*g) # frame 0 is the finished last frame of s11, so its finish is not laid on twice
