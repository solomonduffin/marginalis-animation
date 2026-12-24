"""s12 THE TEN THOUSAND FORMS, version 2 (24 Dec, after Solomon's critique). 28.5 s. The strangers of the whole world come out of the tear; he wants them gone; they turn to blank paper; and then something comes that he cannot send away.
IN: last picture of s11 (red sun). OUT: lapis field #101F5C full of small gold stars (first frame of s13). Version 1: scenes/s12/v1/"""
import os,sys,math
H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_); sys.path.insert(0,os.path.join(H_,'..','t_world'))
from kit import *
from kit.acting import beats
from kit.tear import tear
from kit.hands import fists
import numpy as np
from moves import flap,bow,tailwave
from form import Form,AX
from world import World
import skia,fall,fool12 as F12
DUR=28.5
A='assets/cut/s12/'; PL='assets/plates/s12/'; W='assets/cut/s12/w/'
# ------------------------------------------------------------------ the shots
B0=9.0      # close: he between them, the Compass hugged. The turtle man leans in and smiles
C0=12.0     # wide: the ring runs outward, they turn to blank paper
D0=14.0     # close: he opens his eyes; he touches the turtle man
E0=17.25    # medium, then back: the Form rises behind him; he turns and looks up
F0=22.125   # close: wonder; the robe slides from his shoulders
G0=24.625   # from behind: the floor gives way under his foot
I0=26.125   # he falls (fall.py)
SHUT,DRAW,RUN=11.0,11.5,12.0                       # eyes shut; the circle is drawn; it runs
OPEN,REACH,TOUCH,SAD=14.375,15.125,15.5,15.5         # eyes open; the finger goes out; touches; he understands
BLUE=16.375                                          # the blue comes up behind him and he does not see it
TURN_,LOOK=18.25,18.5                                 # he feels it; he looks up
PULL0,PULL1=19.25,20.75
SLIDE=22.875                                         # the robe
RING0,RING1=RUN,13.5                                  # the circle runs outwards
SHIFT=3.5                                            # the last seconds are those of version 1, so much later
RISE=13.375
def ot(t):
    """the Form keeps the clock of version 1, only slower: it rises from 16.4 to 20.75, its arms open from 20.75 to 22.1"""
    return float(np.interp(t,[16.25,E0,20.7,20.75,F0,G0,I0,DUR],[13.375,14.7,17.5,20.0,21.4,21.5,22.625,25.0]))
def F_(z): return 1600/(1600+z)
I_OLD=22.625                                         # version 1: he is in the air
def setup(S):
    v,e='out/scenes/s11.mp4',PL+'end11.png' # the last picture of s11 is always the newest one
    if os.path.getmtime(v)>os.path.getmtime(e): import subprocess; subprocess.run([sys.executable,os.path.join(H_,'last11.py')],check=False)
    S.tail=[q for q in (f'out/handover/s11_tail/{i:02d}.jpg' for i in range(18)) if os.path.exists(q)]; S.tail=S.tail if len(S.tail)==18 and os.path.getmtime(S.tail[0])>os.path.getmtime(v)-900 else []; [S.tex(q) for q in S.tail]
    S.P={n:Puppet(S,A+n+'_rig' if n=='oni' else f'assets/cut/cast/{n}') for n in PEOPLE}; S.form=Form(S); S.tex(A+'form/hair3.png'); S.W=World(S,None,night,BACK,ringtime); S.W.t0,S.W.t1,S.W.radius,S.W.centre=RING0,RING1,RT,RC
    S.hug=F12.load(S); S.fool=fists(S,Puppet(S,'assets/cut/fool/motley')); S.foolo=fists(S,Puppet(S,'assets/cut/fool/motley')); [S.foolo.parts[n].update(img='../../s12/fool_back/'+n+'.png') for n in('robe','torso','hips','shinL','shinR')]; S.foolo.parts['robe']['pivot']=[587.,51.]
    S.st=dict(np.load(PL+'stars.npz')); S.star=S.tex('assets/cut/s13/parts/star.png'); S.stw=dict(xy=np.concatenate([S.st['xy']+np.array([3134.*i,2050.*j]) for i in(-1,0,1) for j in(-3,-2,-1,0,1)]),**{k:np.tile(S.st[k],15) for k in('sz','ph','ro')})
    for f in [PL+f for f in('silk.jpg','blue.jpg','stripB.png','sun0.png','sun1.png','dome.png','end11.png')]+[A+f'ftower_{n}.png' for n in('front','back')]+[A+f'fool_back/{n}.png' for n in('robe','torso','hips','shinL','shinR')]+['assets/plates/s11/sun.png']: S.tex(f)
# ------------------------------------------------------------------ camera (smooth)
WIDE=(0.,13.,1.10)
def camera(t):
    if t<B0: a=(-372.,-66.,math.log(1.75)); b=(WIDE[0],WIDE[1],math.log(WIDE[2])); u=smoother(prog(t,2.75,4.75)); return lerp(a[0],b[0],u),lerp(a[1],b[1],u),math.exp(lerp(a[2],b[2],u))
    if t<D0: return WIDE
    z0=keys(t,[(E0,3.05),(18.5,3.05),(20.0,2.95)]); u=smoother(prog(t,PULL0,PULL1)); x0=keys(t,[(E0,-46),(18.0,-46),(19.25,0)]); y0=keys(t,[(E0,-74),(18.0,-74),(19.25,-128)]); z=math.exp(lerp(math.log(z0),math.log(.985),u)); w=(1/z-1/.985)/(1/z0-1/.985); return x0*w,lerp(-252,y0,w),z
def dusk(t): return smooth(prog(ot(t),13.4,17.6))
def night(t,k=1.): d=dusk(t)*k; return (lerp(1.,.97,d),lerp(1.,.95,d),lerp(1.,.93,d))      # the blank crowd keeps its clean cream
# ------------------------------------------------------------------ his circle runs outwards; what it passes is blank paper
RC=(92.,-128.)                                       # the point of his Compass in the wide picture
def RT(t): return lerp(14,1330,prog(t,RING0,RING1)**1.35)
def ringtime(x,y):
    """the pose at which the circle has passed this place (plane z=0)"""
    d=math.hypot(x-RC[0],y-RC[1]); return max(RING0+.125,math.ceil((RING0+(RING1-RING0)*clamp((d-14)/1316,0,1)**(1/1.35))*8)/8)
BACK=dict(J=(.80,.775,.705),M=(.845,.775,.655),P=(.80,.735,.585),E=(.79,.70,.53),N=(.70,.60,.47))
INK=lambda name:.57 if name.startswith('ethiopian') else .67 if name in('simurgh','elephant_blue','elephant_pink') else .73 # how blank the paper is; the rest is ink that shows through
ZR,ZA,ZT,ZB,ZC=300,260,120,60,-40
DEEP=lambda t,z:lerp(1.,{ZA:1.,ZB:.97}.get(z,.90),dusk(t))
# ------------------------------------------------------------------ the tear
TX_,TY_,TR=-588.,-172.,202.                          # in the picture plane
def tear_at(): return TX_,TY_,TR
def ends(k): return (abs(k)*0+TX_+k*TR,TY_+TR*(1.05-.22*k*k))  # a place on the sill, k -1..1, picture plane
# ------------------------------------------------------------------ the peoples: who, when, from where on the sill, to where (picture plane), height there, depth, mirrored, paper, eyes, pose when he stands and looks
PEOPLE=('oni','red_one','mask_lady','nurikabe','lord_jaguar','lord_plain','borgia_earth','elephant_blue','elephant_pink','simurgh','ethiopian_green','ethiopian_halo')
q_=lambda **k:k
WHO=[ # Japan
 ('red_one',2.875,-.55,(-664,196),186,ZA,True,'J','left',q_(body=4,head=8)),
 ('mask_lady',3.125,.5,(-222,196),248,ZA,True,'J','left',q_(head=6,hand=8)),
 ('nurikabe',3.375,0.,(352,196),176,ZA,True,'J','right',q_(head=-5)),
 # Mexico
 ('lord_jaguar',4.25,-.5,(-250,432),244,ZB,True,'M','left',q_(torso=-2,head=8)),
 ('lord_plain',4.5,.5,(262,432),246,ZB,False,'M','left',q_(torso=-2,head=8)),
 ('borgia_earth',4.75,0.,(600,432),220,ZB,False,'M','left',q_(armL=-14,armR=14)),
 # Persia
 ('elephant_blue',5.625,-.5,(-790,440),262,ZB,False,'P','right',q_(torso=-3,head=-12,trunk=-18,armA=-10,armB=-14)),
 ('elephant_pink',5.875,.45,(-520,440),256,ZB,True,'P','left',q_(torso=3,head=12,trunk=20,armA=12,armB=10)),
 ('simurgh',6.125,0.,(235,-318),232,-60,False,'P','left',{}),
 # Ethiopia
 ('ethiopian_green',7.25,-.4,(486,-76),194,ZC,False,'E','left',{}),
 ('ethiopian_halo',7.0,.3,(764,-50),240,ZC,False,'E','left',{})]
FLY=('simurgh','ethiopian_green','ethiopian_halo')
def inside(k,k0,kx,h,n=4.):
    """he comes nearer in the light: k poses of n. foot (picture plane), height"""
    u=clamp(k/n); x1,y1=ends(kx); return lerp(TX_+.75*kx*TR,x1,u),lerp(TY_+.34*TR,y1+.16*TR,smooth(u)),lerp(.16*h,.56*h,u)
def state(w,p):
    """(phase, x, y, h, z, squash, pose) of one of them: 'in' the light, 'on' the edge, in the 'air', 'there'"""
    n,t0,kx,(X,Y),H,Z,fl,pp,ey,q=w; k=round((p-t0)*8); fly=n in FLY
    if k<0: return None
    ns=1 if fly else 2; na=7 if fly else 5
    if k<3: x,y,h=inside(k+1,0,kx,H,3.); return 'in',x,y,h,ZR,1.,{}
    x0,y0=ends(kx); h0=.60*H; y0+=4
    if k<3+ns: return 'on',x0,y0,h0,ZR,(.90 if k==3 else .84),{}
    j=clamp((k-2-ns)/na); e=ease_out(j,1.6) if fly else j
    if j<1:
        if fly: a=(lerp(x0,X,.45),min(y0,Y)-{'simurgh':120,'ethiopian_halo':270}.get(n,150)); u=1-e; x=u*u*x0+2*u*e*a[0]+e*e*X; y=u*u*(y0-h0*.5)+2*u*e*a[1]+e*e*Y
        else: x=lerp(x0,X,smooth(j)); y=lerp(y0,Y,j**1.7)-math.sin(math.pi*j)*(60+.21*abs(X-x0))
        return 'air',x,y,lerp(h0,H,smooth(j)),lerp(ZR,Z,j),1.,{}
    return 'there',X,Y,H,Z,(.86 if k==2+ns+na and not fly else 1.),q
JUMPQ=dict(red_one=q_(legF=18,legB=-18,body=-5),mask_lady=q_(footL=12,footR=-12,hand=16,sleeve=-14),nurikabe=q_(legL=14,legR=-14,hind=-10),lord_jaguar=q_(legL=16,legR=-16,torso=4),lord_plain=q_(legL=16,legR=-16,torso=4),borgia_earth=q_(legL=10,legR=-10,armL=-36,armR=36),elephant_blue=q_(legL=18,legR=-18,wingA=-16,wingB=-16,armA=-20,armB=16),elephant_pink=q_(legL=-18,legR=18,wingA=16,wingB=-16,armA=20,armB=-16),oni=q_(legL=12,legR=-12,sleeve=-14,hand=20))
def crowd_u(x,p): return smooth(prog(ot(p),14.9+abs(x)/1000*1.5,16.4+abs(x)/1000*1.5))
def put(S,n,x,y,h,z,t,p,flip,seed,paper,q,f,sq=1.,hot=0.,sx=1.,**fx):
    """one of them at a place of the picture plane"""
    tn=tuple(DEEP(t,z)*c for c in night(t)); T=ringtime(x,y-h*.5); k=round((p-T)*8) if p>=RUN else -9; bk=k>=2; w=1. if k<0 or k>2 else (.55,.10,.55)[k]
    if RUN<=p<T-.01: f='shock' if n not in('ethiopian_green',) else 'wide'
    a={**dict(shadow=.38,shadow_off=(4,7),shadow_blur=9,rim=.35),**fx}; a['tint']=tuple(c*d for c,d in zip(a.get('tint',(1,1,1)),tn))
    if bk:
        vr=.94+.12*rnd('paper',seed,n); a.update(flat=INK(n),flatcol=tuple(c*d*vr for c,d in zip(BACK[paper],tn)),sat=.32,rim=.5,shadow=.38+.2*dusk(t)); f='happy' if n=='mask_lady' else f; u=round(crowd_u(x,p)*8)/8 if p>=E0 else 0.
        if u>0:
            if n=='simurgh' and p<19.5: return
            b,_=bow(n,u); m=lambda v:tuple(c*(1-u) for c in v) if isinstance(v,tuple) else v*(1-u); q=add({i:m(v) for i,v in q.items()},b); f='happy' if n=='mask_lady' else 'down'
            if n in FLY: y=y+u*{'simurgh':560,'ethiopian_green':330,'ethiopian_halo':290}[n]
    if w*sx<1: q=dict(q); r=q.get('root0',None); q[S.P[n].root]=add({'a':q.get(S.P[n].root,0)},{'a':0})['a']; r=q[S.P[n].root]; r=r if isinstance(r,tuple) else (r,); r=tuple(r)+(0,0,0,1,1)[len(r):]; q[S.P[n].root]=(*r[:3],r[3]*w*sx,r[4])
    if hot>0: a['add']=(.10*hot,.03*hot,.12*hot)
    S.P[n].draw(x,y,h,t=t,pose=q,face=f,flip=flip,seed=seed,z=z,squash=sq,jitter=0. if RUN<=p<15 else .6,**a)
def someone(S,w,st,t,p,i):
    n,t0,kx,D,H,Z,fl,pp,ey,q=w; ph,x,y,h,z,sq,qq=st; k=round((p-t0)*8); hot={'in':1.-.22*k,'on':.25}.get(ph,0.)
    if n in FLY: s=min(p,RUN); qq=add(flap(n,s+.2*i,.8),tailwave(s)) if n=='simurgh' else flap(n,s*.62+.2*i,1.); y+=(6*math.sin(2*math.pi*s*.31+i) if ph=='there' else 0)
    elif ph in('on','air'): qq=JUMPQ[n] if ph=='air' else {}
    if n=='simurgh' and ph!='there': fl=True                   # it flies away from the tear, over his head, and turns round to look at him
    dk={'in':(.62+.10*k,.55+.12*k,.74+.07*k)}.get(ph,(1.,1.,1.)); fx=dict(tint=dk) if ph=='in' else {}
    if ph=='in': fx.update(shadow=0,rim=.15)
    put(S,n,x,y,h,z,t,p,fl,20+i,pp,qq,ey if ph=='there' else ('right' if n not in('lord_jaguar',) else 'left') if n not in('simurgh','elephant_pink') else 'left',sq,hot,**fx)
# the first of them, alone: the monk with the gong
M_IN,M_ON,M_JUMP,M_LAND=.875,1.5,2.0,2.5
def monk(p):
    X,Y=(-468,196); H=232; x0,y0=ends(.30); y0+=3
    if p<M_IN: return None
    if p<M_ON: u=(p-M_IN)*8+1; x,y,h=inside(u,0,.30,H,5.); return 'in',x,y,h,ZR,1.,{},'right'
    if p<M_JUMP: return 'on',x0,y0,.62*H,ZR,(.93 if p<M_ON+.125 else 1.),dict(head=5,hand=-10),'right'
    j=(p-M_JUMP)*8/5+.2
    if j<1: return 'air',lerp(x0,X,smooth(j)),lerp(y0,Y,j**1.7)-math.sin(math.pi*j)*70,lerp(.62*H,H,smooth(j)),lerp(ZR,ZA,j),1.,JUMPQ['oni'],'down'
    return 'there',X,Y,H,ZA,(.86 if p<M_LAND+.125 else 1.),dict(head=6,hand=20),'right'
def wide_people(S,t,p):
    """[(phase, depth, draw)]"""
    L=[]; m=monk(p)
    if m: ph,x,y,h,z,sq,q,f=m; k=(p-M_IN)*8; L.append((ph,z,lambda:put(S,'oni',x,y,h,z,t,p,False,7,'J',q,f,sq,.9-.15*k if ph=='in' else .2 if ph=='on' else 0.,**(dict(shadow=0,rim=.15,tint=(.6+.08*k,.52+.10*k,.72+.05*k)) if ph=='in' else {}))))
    for i,w in enumerate(WHO):
        st=state(w,p)
        if st: L.append((('behind' if st[0]=='air' and w[3][0]>0 and st[1]<165 else st[0]),w[5],lambda w=w,st=st,i=i:someone(S,w,st,t,p,i)))
    return L
# ------------------------------------------------------------------ the tower and the Fool
TX,TY=0,-20; FH=150; FW=186                             # FW: his height while they arrive, FH: before the Form
def tower_back(S,t):
    tn=night(t,.8); k=292/792; S.tw=dict(w=292,anchor=(393/792,0),z=ZT,tint=(tn[0]*1.08,tn[1]*1.0,tn[2]*.90),shadow=.4,shadow_off=(6,9),shadow_blur=12,rim=.25); S.ty=TY+18-182*k; S.sprite(A+'ftower_back.png',TX,S.ty,**S.tw)
def tower_front(S): S.sprite(A+'ftower_front.png',TX,S.ty,**S.tw)
SHUTF=('concentrate',dict(eyes='tight',brows='sad',mouth='wobble'))
SEND=q_(root=(0,0,0),torso=-3,head=-8,armL=22,foreL=26,armR=-106,foreR=-4,h_compass=-6,crest=8)  # the arm out, the Compass drawing
LAST=dict(pose=dict(torso=-7,head=-12,LX=-150,LY=300,LS=-1,OH=196,crest=-16),swap=dict(eyes='left'))
def fool_wide(S,t,p):
    lum=night(t,.1)
    if p<B0:                                               # `worry`, all the time: he draws back from them and holds on to the Compass
        a=beats(t,[dict(t=0,pose=dict(torso=3,head=-4),face='worry'),dict(t=2.75,pose=dict(torso=8,head=-10),face='worry',mv=4)],soft=0); q=a['pose']; F12.draw(S,S.hug,TX+18,TY+26,FW,{**q,'HT':5*math.sin(p*1.7)},'worry',t,swap=dict(eyes='left'),z=ZT,lum=lum)
    elif p<D0:
        f,sw=SHUTF; M=S.fool.draw(TX+18,TY+26,FW,t=t,pose=add(SEND,dangle(p,.25)),face=f,swap=sw,show=('robe','crown','compass'),z=ZT,shadow=.4,rim=.4,tint=lum,jitter=0,parts_fx={'h_compass':dict(emit=.25,glint=.4)}); S.tip=S.fool.point(M,'h_compass',3,1168)
    elif p<TURN_: F12.draw(S,S.hug,TX,TY+24,FH,{**LAST['pose'],'HT':3*math.sin(p*1.7)},'sad',t,swap=LAST['swap'],open_=True,z=ZT,lum=lum)
    else: q=behind(p); S.foolo.draw(TX,TY+24,FH,t=t,pose=add(q,dangle(p,.3)),face='wonder',swap=dict(eyes='up',mouth='o'),show=('robe','crown','compass'),flip=True,seed=5,z=ZT,shadow=.4,rim=.4,tint=lum,jitter=.5,parts_fx={'h_compass':dict(emit=.25,glint=.4),'crown':dict(glint=.5)})
def behind(p):
    """he has turned to it: we see his back, and his face over the shoulder, looking up. One pose, held"""
    if p<LOOK: return dict(root=(2,0,0,.42,1.),torso=2,head=4,armL=16,foreL=8,armR=-20,foreR=-12,h_compass=70)
    return dict(root=(-3,0,0),torso=-3,head=(29,0,6),armL=16,foreL=10,armR=-20,foreR=-16,h_compass=70,crest=16)
# ------------------------------------------------------------------ shots A, C, E: the wide world
SILK=(1.03,.95,.80)
SUNX,SUNY=-236.,-206.
def sun(S,t):
    sy=ramp(ot(t),13.0,16.0,0,420,ease_in) if t>=E0 else 0; T=ringtime(SUNX,SUNY); k=clamp((step(t)-T)*8+1,0,3)/3. if t>=RUN else 0.; tn=night(t) # his circle takes the sun as well: a blank paper disc
    S.sprite('assets/plates/s11/sun.png',SUNX,SUNY+sy,w=226,z=600,**(dict(flat=.90*k,flatcol=tuple(a*b for a,b in zip((.80,.765,.67),tn)),sat=1-.9*k,shadow=.30*k,shadow_off=(3,6),shadow_blur=10) if k>0 else {}))
def strip(S,t,p):
    """the ground of the Mexican books: it lies under the sea of the scroll all the time, and is seen when we draw back"""
    y=366; tn=night(t); fb=tuple(a*b for a,b in zip(BACK['M'],tn)); W_=S.tex(PL+'stripB.png').size[0]*.86
    S.W.wash(p,0,W_,y+70,lambda q,c,first:S.sprite(PL+'stripB.png',0,y,anchor=(.5,0),scale=.86,z=ZB,tint=tn,flat=.62*q,flatcol=fb,sat=1-.5*q,crop=c,**(dict(shadow=.4,shadow_off=(0,-6),shadow_blur=14) if first else {})))
def world(S,t,p):
    x,y,zm=camera(t); S.camera(x,y,0,zm); S.W._dt=None; S.tip=None; to=ot(t)
    S.sprite(PL+'silk.jpg',-60,0,w=2900,z=900,tint=SILK); c=smooth(prog(zm,1.3,1.7))
    if c>0 and t<9: S.sprite(PL+'silk.jpg',-400,-60,w=1900,z=880,tint=SILK,opacity=c)
    if E0<=t<20.2: S.sprite(PL+'silk.jpg',-135,-60,w=1520,z=880,tint=SILK)
    seen=t<PULL1+.2
    if seen: S.W.japan_far(t,0.)
    sun(S,t)
    if seen: S.W.japan_near(t,0.); S.W.ethiopia(t,p+7.25-7.0)
    L=wide_people(S,t,p)
    if t<19.: a,b,r=tear_at(); tear(S,a,b,r,t,z=ZR,amb=(1.,.95,.84),between=lambda:[d() for ph,z,d in L if ph=='in'])
    if t>=E0: form(S,to,t)
    [d() for ph,z,d in L if ph=='behind']                     # who goes to the other side passes behind his back: he is always in the clear
    tower_back(S,t); fool_wide(S,t,p); tower_front(S)
    S.W.shore(t,0.,174,ZA)
    for f in(lambda ph,z:z==ZA and ph=='there',lambda ph,z:ph=='on',lambda ph,z:z==ZA and ph=='air'): [d() for ph,z,d in L if f(ph,z)]
    S.W.persia(t,p+6.5-5.625,ZC,sink=smooth(prog(to,15.2,17.4))) if p>=5.625 else None
    strip(S,t,p)
    for f in(lambda ph,z:z==ZB and ph=='there',lambda ph,z:z==ZB and ph=='air',lambda ph,z:z not in(ZA,ZB) and ph in('air','there')): [d() for ph,z,d in L if f(ph,z)]
    dusk_town(S,t)
    if RUN<=t<RING1+.1: ring(S,RC[0],RC[1],RT(t),1.,0,w=lerp(3.5,6.,prog(t,RUN,RUN+.4)),emit=.35)
# ------------------------------------------------------------------ shots B and D: close, he and the turtle man. The camera stands still
CX,CY,CH=120.,1290.,1600.                             # where he stands
def turtle(S,t,p,blank):
    """he leans in and smiles; afterwards he is paper, in the same pose, and the smile is only a trace"""
    a=beats(t,[dict(t=0,pose=dict(body=2,head=0),x=-560),dict(t=B0+1.,pose=dict(body=-7,head=5,sleeve=-6),x=-470,mv=4)],soft=0); q=a['pose']; f='left' if p<B0+1.5 else 'happy'; x=a['x']; sway=0.
    if blank: f='happy'; q=dict(q); sway=keys(p,[(0,0),(TOUCH,0),(TOUCH+.125,3.2),(TOUCH+.25,-1.8),(TOUCH+.375,1.),(TOUCH+.5,0)],ease=lambda u:u); q['body']=q['body']+sway; q['head']=q['head']+sway*.8
    fx=dict(shadow=.45,shadow_off=(10,16),shadow_blur=22,rim=.35)
    if blank: fx.update(flat=.84,flatcol=(.83,.80,.72),sat=.25,contrast=1.1,rim=.6)
    S.P['mask_lady'].draw(x,640,900,t=t,pose=q,face=f,flip=True,seed=3,jitter=.0 if blank else .5,**fx)
def other(S,t,p,blank):
    fx=dict(shadow=.45,shadow_off=(10,16),shadow_blur=22,rim=.35)
    if blank: fx.update(flat=.84,flatcol=(.80,.77,.70),sat=.25,contrast=1.1,rim=.6)
    S.P['nurikabe'].draw(760,610,430,t=t,pose=dict(head=-6),face='calm' if blank else 'right',flip=True,seed=4,jitter=0. if blank else .5,**fx)
HUGQ=dict(torso=3,head=-6)
def closeup(S,t,p):
    blank=t>=D0; S.camera(0,0,0,1); S.sprite(PL+'silk.jpg',-60,40,w=2500,tint=SILK)
    sf=dict(flat=.90,flatcol=(.80,.765,.67),sat=.1,shadow=.30,shadow_off=(5,9),shadow_blur=16) if blank else {}
    S.sprite('assets/plates/s11/sun.png',-560,-150,w=640,**sf); pf=dict(flat=.62,flatcol=(.80,.775,.705),sat=.45) if blank else {}
    S.sprite(W+'cloud4.png',150,250,w=2700,anchor=(.5,0),shadow=.35,shadow_off=(0,-6),shadow_blur=16,rim=.2,tint=(1.04,.99,.92),**pf)
    if t>=BLUE: S.sprite(PL+'dome.png',0,lerp(600,10,smooth(prog(t,BLUE,E0+.35))),anchor=(.5,0),w=2800,tint=(.52,.61,.80),shadow=.5,shadow_off=(0,-8),shadow_blur=40,shadow_col=(.10,.06,.04)) # behind him, and he does not see it
    other(S,t,p,blank); turtle(S,t,p,blank); S.tip=None; ht=5*math.sin(p*1.7)
    if SHUT+.25<=p<C0 :                                   # go away! The arm goes out, the Compass draws its circle
        f,sw=SHUTF; u=round((p-SHUT-.25)*8); q=dict(SEND)
        if u<1: q=dict(q,armR=-46,foreR=-30,h_compass=30,torso=1)
        M=S.fool.draw(CX,CY,CH,t=t,pose=add(q,dangle(p,.25)),face=f,swap=sw,show=('robe','crown','compass'),shadow=.45,shadow_off=(12,18),shadow_blur=22,rim=.4,jitter=0,seed=5,parts_fx={'h_compass':dict(emit=.25,glint=.4)}); tip=S.fool.point(M,'h_compass',3,1168)
        if p>=DRAW-.125: ring(S,tip[0],tip[1],88,1.,0,arc=min(1.,(p-DRAW+.25)/.375),a0=90,w=9.,emit=.5)
        return
    B=[dict(t=0,pose=dict(HUGQ),face='worry',swap=dict(eyes='left')),
       dict(t=B0+1.0,pose=dict(HUGQ,torso=9,head=-3),face='worry',swap=dict(eyes='left'),mv=3),                     # he shrinks from the smile
       dict(t=SHUT,pose=dict(HUGQ,torso=6,head=-12),face=SHUTF[0],swap=SHUTF[1],mv=2),
       dict(t=D0,pose=dict(HUGQ,torso=6,head=-12),face=SHUTF[0],swap=SHUTF[1],mv=1),
       dict(t=OPEN,pose=dict(HUGQ,torso=1,head=-6),face='shock',swap=dict(eyes='left'),mv=2),                      # they are blank
       dict(t=REACH,pose=dict(HUGQ,torso=-5,head=-7,LX=-268,LY=70,LS=-1),face='shock',swap=dict(eyes='left'),mv=3,ant=False),   # a finger goes out
       dict(t=SAD,pose=dict(HUGQ,torso=-6,head=-12,LX=-268,LY=70,LS=-1),face='sad',swap=dict(eyes='left'),mv=2,ant=False)]     # paper
    i=max(k for k,b in enumerate(B) if p>=b['t']-1e-6); B=[{**b,'pose':{**dict(LX=398,LY=388),**b['pose']}} for b in B]; a=beats(t,B if i<3 or t<D0 else B[3:],soft=0); q=dict(a['pose'],HT=ht,OH=186.); op=p>=REACH
    if op: q['LS']=-1
    if op and q['LX']>40: q['LX'],q['LY']=-40,360
    F12.draw(S,S.hug,CX,CY,CH,q,a['face'],t,swap=a['swap'],open_=op,shadow=.45,shadow_off=(12,18),shadow_blur=22)
# ------------------------------------------------------------------ shot F: his face. The robe slides
FX,FY,FFH=-250.,1300.,1650.
HEADP=('head','crest','earL','tasL','earR','tasR','eyes','brows','mouth','crown')
def awe(S,t,p):
    S.camera(0,0,0,1); form(S,ot(t),t,cam=(30.,76.+6*prog(t,F0,G0),0,3.0)); S.camera(0,0,0,1)
    g=smooth(prog(t,F0,F0+.9)); lum=(1.02+.16*g,.98+.08*g,.96-.06*g); q=dict(root=(-3,0,0),torso=-3,head=(27,0,6),armL=14,foreL=8,armR=-18,foreR=-12,h_compass=72,crest=16); P=S.foolo; kw=dict(t=t,pose=add(q,dangle(p,.35)),face='wonder',swap=dict(eyes='up',mouth='o'),flip=True,seed=5,shadow=.45,shadow_off=(12,18),shadow_blur=22,rim=.45,tint=lum,jitter=.4)
    v=round((p-SLIDE)*8); M=P.draw(FX,FY,FFH,show=('crown','compass'),hide=HEADP,parts_fx={'h_compass':dict(emit=.2,glint=.4)},**kw)
    if v<14: robe(S,M['robe'],max(v,-1),lum)
    P.draw(FX,FY,FFH,show=('crown',),hide=[n for n in P.parts if n not in HEADP],parts_fx={'crown':dict(glint=.5)},**kw)
SL=[(0,0,0.),(70,0,.25),(190,40,.5),(300,150,.8),(300,230,1.),(300,230,1.),(300,230,1.),(420,360,1.),(640,600,1.),(960,930,1.),(1400,1380,1.),(1900,1880,1.),(2500,2500,1.),(3200,3200,1.)]
def robe(S,M,v,lum):
    """a red cloth with its weight: first one shoulder, then the other; it hangs a moment at his elbows; then it goes down"""
    dl,dr,c=SL[max(0,v)]; n,m=46,17; vv=np.linspace(0,1,n)[:,None]; u=np.linspace(0,1,m)[None]; X=u*1256+c*34*np.sin(vv*22+u*3.)*(1-vv)+(.5-u)*c*190*np.exp(-vv*5.); Y=vv*2568*(1-.10*c)+dl*u+dr*(1-u)+c*26*np.sin(u*9+vv*4)*(1-vv)+c*150*(4*u*(1-u))*np.exp(-vv*7.)
    x=M[0,0]*X+M[0,1]*Y+M[0,2]; y=M[1,0]*X+M[1,1]*Y+M[1,2]; sh=1.-.34*c*(.5-.5*np.cos(vv*22+u*3.+.7))*np.exp(-vv*1.6)*np.ones_like(u); S.mesh(A+'fool_back/robe.png',np.stack([x,y],-1),shade=sh,tint=lum)
# ------------------------------------------------------------------ shot G: from behind. The broken edge of the floor crumbles under his foot
STEP,CRACK,TIPS=25.0,25.375,25.75                      # one step back; the edge breaks; he goes over
def ragged(P_,seed=5,n=5,a=1.5):
    g=np.random.default_rng(seed); o=[]
    for i,(x0,y0) in enumerate(P_):
        x1,y1=P_[(i+1)%len(P_)]; l=math.hypot(x1-x0,y1-y0); nx,ny=-(y1-y0)/l,(x1-x0)/l
        for j in range(n): u=j/n+(g.uniform(-.06,.06) if j else 0); d=g.uniform(-a,a) if j else 0; o.append((x0+(x1-x0)*u+nx*d,y0+(y1-y0)*u+ny*d))
    return o
CHUNK=ragged([(27,22),(44,17),(66,19),(80,27),(72,40),(52,45),(34,40)])        # the piece of floor that breaks off (stage units about the tower)
def poly(c,P_,col=(1,1,1,1)): q=skia.Path(); q.addPoly([skia.Point(float(a),float(b)) for a,b in P_],True); c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col)))
def edge_shot(S,t,p):
    S.camera(17.,-52.,0,3.55); form(S,ot(t),t,cam=(-9.,145.,0,3.6)); S.camera(17.,-52.,0,3.55); fell=p>=CRACK
    x0,y0=50,30; hole=None
    if fell:
        with S.group(keep=True) as h: S.draw2d(lambda c:poly(c,[(a-x0,b-y0) for a,b in CHUNK]),key='chunkm',x=TX+x0,y=TY+y0,w=80,h=60,res=8,z=ZT)
        with S.group(mask=h['tex'],invert=True): tower_back(S,t); 
        S.draw2d(lambda c:poly(c,[(a-x0,b-y0) for a,b in CHUNK],(.10,.05,.03,.9)),key='chunkd',x=TX+x0,y=TY+y0,w=80,h=60,res=8,z=ZT)
    else: tower_back(S,t)
    heap(S,t,p)
    q,f,sw=stance(p); lum=(1.08,1.05,1.0); S.foolo.draw(TX,TY+24,FH,t=t,pose=add(q,dangle(p,.3)),face=f,swap=sw,show=('crown','compass'),flip=True,seed=5,z=ZT,shadow=.4,rim=.4,tint=lum,jitter=.3,parts_fx={'h_compass':dict(emit=.25,glint=.4),'crown':dict(glint=.5)})
    if fell:
        with S.group(mask=h['tex'],invert=True): tower_front(S)
    else: tower_front(S)
    if fell:
        w=max(0.,p-CRACK-.125); X,Y,rt=TX+x0+7*w,TY+y0+4+230*w*w,5+60*w; k=292/792; kw=dict(x=X,y=Y,z=ZT,rot=rt)
        S.draw2d(lambda c:poly(c,[(a-x0,b-y0+6) for a,b in CHUNK],(.30,.19,.11,1)),key='slabside',w=80,h=70,res=8,shadow=.45,shadow_off=(3,6),shadow_blur=6,**kw)
        with S.group(keep=True) as h2: S.draw2d(lambda c:poly(c,[(a-x0,b-y0) for a,b in CHUNK]),key='chunkm',w=80,h=60,res=8,**kw)
        f2={**S.tw,'anchor':((393*k+x0)/292,(TY+y0-S.ty)/(852*k)),'shadow':0}
        with S.group(mask=h2['tex']): S.sprite(A+'ftower_back.png',X,Y,rot=rt,**f2)
        S.draw2d(lambda c:outline(c,[(a-x0,b-y0) for a,b in CHUNK]),key='slabline',w=80,h=60,res=8,**kw)
        for i,(dx_,dy_,r_,vx) in enumerate(((40,34,3.6,12),(56,30,2.6,26),(30,36,2.0,-10),(66,34,1.8,34))): w=max(0.,t-CRACK-.05*i); S.draw2d(lambda c,r_=r_,i=i:stone(c,r_,i),key=f'stone{i}',x=TX+dx_+vx*w,y=TY+dy_+200*w*w+14*w,w=14,h=14,res=8,z=ZT,rot=200*w*(1 if i%2 else -1),shadow=.3,shadow_off=(1,2),shadow_blur=3)
def outline(c,P_): q=skia.Path(); q.addPoly([skia.Point(float(a),float(b)) for a,b in P_],True); c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.20,.10,.05,1),Style=skia.Paint.kStroke_Style,StrokeWidth=.6))
def stance(p):
    leg=dict(legL=-8,shinL=6,legR=9,shinR=-7)
    if p<STEP: return dict(leg,root=(-2,-14,2),torso=-3,head=(27,0,6),armL=14,foreL=8,armR=-20,foreR=-14,h_compass=72,crest=16),'wonder',dict(eyes='up',mouth='o')
    if p<CRACK: return dict(root=(-2,-34,12),torso=-2,head=(25,0,6),armL=20,foreL=12,armR=-24,foreR=-16,h_compass=70,crest=12,legL=-20,shinL=8,legR=18,shinR=-14),'wonder',dict(eyes='up',mouth='o') # one step back, still looking up
    S_=dict(eyes='down',mouth='o')
    if p<CRACK+.25: return dict(root=(-10,-42,28),torso=2,head=(-14,0,8),armL=84,foreL=16,armR=-70,foreR=-30,h_compass=50,crest=-24,legL=-34,shinL=2,legR=14,shinR=-6),'shock',S_                             # the floor is gone under his foot
    if p<TIPS+.125: return dict(root=(-24,-48,30),torso=-6,head=(-8,0,6),armL=126,foreL=12,armR=-104,foreR=-16,h_compass=36,crest=-34,legL=-52,shinL=-8,legR=2,shinR=14),'shock',S_
    return dict(root=(-40,-52,38),torso=-8,head=(-2,0,6),armL=30,foreL=88,armR=-34,foreR=-70,h_compass=60,crest=-40,legL=-62,shinL=-14,legR=-6,shinR=24),'shock',S_                                          # over; he pulls the Compass to him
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
def form(S,t,T,cam=None):
    """t: the Form's own clock (ot), T: the clock of the film; cam: a camera of its own (close shots)"""
    if t<=RISE: return
    main=list(S.cam); u=near(t); M=math.exp(math.log(MEND)*u); q=(1-smoother(prog(u,.35,1)))/M; S.camera(*fall.cam(t),0,M) if t>=I_OLD else S.camera(*cam) if cam else formcam(S,main,t); M=max(M,S.cam[3] if cam else 0); closer=cam is not None; g=smooth(prog(t,24.45,24.8))
    F=S.form; F.im['hair']='assets/cut/s12/form/'+('hair3.png' if t>=I_OLD else 'hair2.png'); rise=smoother(prog(t,RISE,17.5)); Y=HY+(1-rise)*780; k=K0; al=1-g
    dm=smoother(prog(t,RISE,17.3)); veil=dict(flat=.90*(1-smooth(prog(t,15.5,17.2))),flatcol=(.085,.145,.29)) # it comes out of the blue, and clears as it rises above him
    if g<1:
        S.sprite(PL+'blue.jpg',0,-960,anchor=(.5,0),w=2700,tint=(.52,.61,.80)) if dm>=1 else S.sprite(PL+'dome.png',0,lerp(400,-940,dm),anchor=(.5,0),w=2800,tint=(.52,.61,.80),shadow=.5,shadow_off=(0,-8),shadow_blur=40,shadow_col=(.10,.06,.04)); ga=smooth(prog(t,14.4,17.6)); breath=lambda ph:.5+.5*math.sin(2*math.pi*(T-19.)/4.6-ph)
        for i,ph in ((1,.9),(0,0.)): b=breath(ph); S.sprite(PL+f'sun{i}.png',0,Y-60,w=2520*(.985+.015*b)*lerp(.55,1.,ga),opacity=ga*(.62+.38*b)*lerp(1.,.62,smooth(prog(t,20.,21.))),bright=1.+.5*b,gild=.45,rot=(1. if i else -1.)*(T-23)*.12)   # long rays in one stroke from the shoulders to the edge
        S.points([(0,Y-80)],2300,(.95,.60,.20,.06*ga*(.6+.4*breath(.4))),blend='add')
        if M<7:
            sh_=dict(shadow=.5,shadow_off=(3,8),shadow_blur=14); F.halo(0,Y,k,t,20.55,.045,.5,dict(sh_,flat=.42,flatcol=(.08,.14,.27),sat=1.1,shadow=.35),((1.5,.72,.42),(1.45,1.12,.45),(1.2,1.2,1.2),(1.0,1.12,.52),(1.4,1.05,.72)))
            F.wheel(0,Y,k,t,20.0,.08,.55,dict(sh_,bright=1.22,sat=1.28,contrast=1.04),dict(bright=1.08))
    F.body(0,Y,k,**veil,bright=1.06,sat=1.05,shadow=.5*al,shadow_off=(0,10),shadow_blur=24)
    if M>1.02: F.part('breast',0,Y-F.YH*k,k,bright=1.06,sat=1.05,opacity=smooth(prog(M,1.02,1.4)))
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
def edge_x(t): return keys(t,[(.12,1090),(1.5,-1120)],ease=lambda u:ease_io(u,1.8))
def dusk_town(S,t):
    """the evening over the town (the last picture of s11, one sheet of paper) lies on a painted scroll; it is rolled away, and the sun was on the scroll all the time"""
    if t>=1.5: return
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
def draw(S,t):
    p=step(t)
    if t>=I0: # he falls: nothing but the Form and him
        to=t-SHIFT; S.camera(0,0,0,1); form(S,to,t); S.cam=[0.,0.,0.,1.,0.]; fall.draw(S,to); w=smooth(prog(to,24.0,24.4)); S.post.update(bloom=lerp(.4,.45,w),paper=lerp(.5,.42+.08*(25-to),w),vig=lerp(.34,.30,w)); return
    if B0<=t<C0 or D0<=t<E0: closeup(S,t,p)
    elif F0<=t<G0: awe(S,t,p)
    elif t>=G0: edge_shot(S,t,p)
    else: world(S,t,p)
    g=smooth(prog(t,.15,1.3)); S.post.update(bloom=.4*g,paper=.5*g,vig=.34*g,sharpen=.12*g,grain=.022*g) # frame 0 is the finished last frame of s11, so its finish is not laid on twice
