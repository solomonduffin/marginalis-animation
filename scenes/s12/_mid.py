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
def ends(k): return (abs(k)*0+TX_+k*TR,TY_+TR*(.93-.25*k*k))  # a place on the sill, k -1..1, picture plane
# ------------------------------------------------------------------ the peoples: who, when, from where on the sill, to where (picture plane), height there, depth, mirrored, paper, eyes, pose when he stands and looks
PEOPLE=('oni','red_one','mask_lady','nurikabe','lord_jaguar','lord_plain','borgia_earth','elephant_blue','elephant_pink','simurgh','ethiopian_green','ethiopian_halo')
q_=lambda **k:k
WHO=[ # Japan
 ('red_one',2.875,-.55,(-775,196),186,ZA,True,'J','left',q_(body=4,head=8)),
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
 ('ethiopian_green',7.0,-.4,(486,-76),194,ZC,False,'E','left',{}),
 ('ethiopian_halo',7.25,.3,(764,-50),240,ZC,False,'E','left',{})]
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
        if fly: a=(lerp(x0,X,.45),min(y0,Y)-(120 if n=='simurgh' else 250)); u=1-e; x=u*u*x0+2*u*e*a[0]+e*e*X; y=u*u*(y0-h0*.5)+2*u*e*a[1]+e*e*Y
        else: x=lerp(x0,X,smooth(j)); y=lerp(y0,Y,j**1.7)-math.sin(math.pi*j)*95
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
        vr=.94+.12*rnd('paper',seed,n); a.update(flat=INK(n),flatcol=tuple(c*d*vr for c,d in zip(BACK[paper],tn)),sat=.32,rim=.5,shadow=.38+.2*dusk(t)); u=round(crowd_u(x,p)*8)/8 if p>=E0 else 0.
        if u>0:
            b,_=bow(n,u); m=lambda v:tuple(c*(1-u) for c in v) if isinstance(v,tuple) else v*(1-u); q=add({i:m(v) for i,v in q.items()},b); f='down'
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
        if st: L.append((st[0],w[5],lambda w=w,st=st,i=i:someone(S,w,st,t,p,i)))
    return L
# ------------------------------------------------------------------ the tower and the Fool
TX,TY=0,-20; FH=150; FW=186                             # FW: his height while they arrive, FH: before the Form
def tower_back(S,t):
    tn=night(t,.8); k=292/792; S.tw=dict(w=292,anchor=(393/792,0),z=ZT,tint=(tn[0]*1.08,tn[1]*1.0,tn[2]*.90),shadow=.4,shadow_off=(6,9),shadow_blur=12,rim=.25); S.ty=TY+18-182*k; S.sprite(A+'ftower_back.png',TX,S.ty,**S.tw)
def tower_front(S): S.sprite(A+'ftower_front.png',TX,S.ty,**S.tw)
SHUTF=('concentrate',dict(eyes='tight',brows='sad',mouth='wobble'))
SEND=q_(root=(0,0,0),torso=-3,head=-8,armL=24,foreL=22,armR=-100,foreR=0,h_compass=0,crest=8)  # the arm out, the Compass drawing
LAST=dict(pose=dict(torso=-7,head=-12,LX=300,LY=520,LF=0,OH=190,crest=-16),swap=dict(eyes='left'))
def fool_wide(S,t,p):
    lum=night(t,.1)
    if p<B0:                                               # `worry`, all the time: he draws back from them and holds on to the Compass
        a=beats(t,[dict(t=0,pose=dict(torso=3,head=-4),face='worry'),dict(t=2.75,pose=dict(torso=8,head=-10),face='worry',mv=4)],soft=0); q=a['pose']; F12.draw(S,S.hug,TX+18,TY+26,FW,{**q,'HT':5*math.sin(p*1.7)},'worry',t,z=ZT,lum=lum)
    elif p<D0:
        f,sw=SHUTF; M=S.fool.draw(TX+18,TY+26,FW,t=t,pose=add(SEND,dangle(p,.25)),face=f,swap=sw,show=('robe','crown','compass'),z=ZT,shadow=.4,rim=.4,tint=lum,jitter=0,parts_fx={'h_compass':dict(emit=.25,glint=.4)}); S.tip=S.fool.point(M,'h_compass',3,1168)
    elif p<TURN_: F12.draw(S,S.hug,TX,TY+24,FH,{**LAST['pose'],'HT':3*math.sin(p*1.7)},'sad',t,swap=LAST['swap'],open_=True,z=ZT,lum=lum)
    else: q=behind(p); S.foolo.draw(TX,TY+24,FH,t=t,pose=add(q,dangle(p,.3)),face='wonder',swap=dict(eyes='up',mouth='o') if p>=LOOK else dict(eyes='right'),show=('robe','crown','compass'),flip=True,seed=5,z=ZT,shadow=.4,rim=.4,tint=lum,jitter=.5,parts_fx={'h_compass':dict(emit=.25,glint=.4),'crown':dict(glint=.5)})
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
    """the ground of the Mexican books comes in from below, with its people"""
    if p<4.25: return
    y=366+(1-back_out(prog(p,4.25,5.0),1.))*170; tn=night(t); fb=tuple(a*b for a,b in zip(BACK['M'],tn)); W_=S.tex(PL+'stripB.png').size[0]*.86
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
        if p>=DRAW-.125: ring(S,tip[0],tip[1],72,1.,0,arc=min(1.,(p-DRAW+.25)/.375),a0=90,w=7.,emit=.35)
        return
    B=[dict(t=0,pose=dict(HUGQ),face='worry',swap={}),
       dict(t=B0+1.0,pose=dict(HUGQ,torso=9,head=-3),face='worry',mv=3),                     # he shrinks from the smile
       dict(t=SHUT,pose=dict(HUGQ,torso=6,head=-12),face=SHUTF[0],swap=SHUTF[1],mv=2),
       dict(t=D0,pose=dict(HUGQ,torso=6,head=-12),face=SHUTF[0],swap=SHUTF[1],mv=1),
       dict(t=OPEN,pose=dict(HUGQ,torso=1,head=-6),face='shock',swap=dict(eyes='left'),mv=2),                      # they are blank
       dict(t=REACH,pose=dict(HUGQ,torso=-5,head=-7,LX=-265,LY=330),face='shock',swap=dict(eyes='left'),mv=3,ant=False),   # a finger goes out
       dict(t=SAD,pose=dict(HUGQ,torso=-6,head=-12,LX=-265,LY=330),face='sad',swap=dict(eyes='left'),mv=2,ant=False)]     # paper
    i=max(k for k,b in enumerate(B) if p>=b['t']-1e-6); B=[{**b,'pose':{**dict(LX=398,LY=388),**b['pose']}} for b in B]; a=beats(t,B if i<3 or t<D0 else B[3:],soft=0); q=dict(a['pose'],HT=ht,OH=178.); op=p>=REACH
    if op and q['LX']>60: q['LX'],q['LY']=60,430
    F12.draw(S,S.hug,CX,CY,CH,q,a['face'],t,swap=a['swap'],open_=op,shadow=.45,shadow_off=(12,18),shadow_blur=22)
# ------------------------------------------------------------------ shot F: his face. The robe slides
FX,FY,FFH=-250.,1300.,1650.
HEADP=('head','crest','earL','tasL','earR','tasR','eyes','brows','mouth','crown')
def awe(S,t,p):
    S.camera(0,0,0,1); form(S,ot(t),t,cam=(30.,40.+6*prog(t,F0,G0),0,3.0)); S.camera(0,0,0,1)
    g=smooth(prog(t,F0,F0+.9)); lum=(1.02+.16*g,.98+.08*g,.96-.06*g); q=dict(root=(-3,0,0),torso=-3,head=(27,0,6),armL=16,foreL=10,armR=-20,foreR=-16,h_compass=70,crest=16); P=S.foolo; kw=dict(t=t,pose=add(q,dangle(p,.35)),face='wonder',swap=dict(eyes='up',mouth='o'),flip=True,seed=5,shadow=.45,shadow_off=(12,18),shadow_blur=22,rim=.45,tint=lum,jitter=.4)
    v=round((p-SLIDE)*8); arms=() if v>=0 else ('armL','foreL','handL','tasA','armR','foreR','handR','tasB'); M=P.draw(FX,FY,FFH,show=('crown',),hide=HEADP+arms,**kw)
    if v<14: robe(S,M['robe'],max(v,-1),lum)
    P.draw(FX,FY,FFH,show=('crown',),hide=[n for n in P.parts if n not in HEADP],parts_fx={'crown':dict(glint=.5)},**kw)
SL=[(0,0,0.),(70,0,.25),(190,40,.5),(300,150,.8),(300,230,1.),(300,230,1.),(300,230,1.),(420,360,1.),(640,600,1.),(960,930,1.),(1400,1380,1.),(1900,1880,1.),(2500,2500,1.),(3200,3200,1.)]
def robe(S,M,v,lum):
    """a red cloth with its weight: first one shoulder, then the other; it hangs a moment at his elbows; then it goes down"""
    dl,dr,c=SL[max(0,v)]; n,m=46,17; vv=np.linspace(0,1,n)[:,None]; u=np.linspace(0,1,m)[None]; X=u*1256+c*34*np.sin(vv*22+u*3.)*(1-vv)+(.5-u)*c*190*np.exp(-vv*5.); Y=vv*2568*(1-.10*c)+dl*u+dr*(1-u)+c*26*np.sin(u*9+vv*4)*(1-vv)+c*150*(4*u*(1-u))*np.exp(-vv*7.)
    x=M[0,0]*X+M[0,1]*Y+M[0,2]; y=M[1,0]*X+M[1,1]*Y+M[1,2]; sh=1.-.34*c*(.5-.5*np.cos(vv*22+u*3.+.7))*np.exp(-vv*1.6)*np.ones_like(u); S.mesh(A+'fool_back/robe.png',np.stack([x,y],-1),shade=sh,tint=lum)
# ------------------------------------------------------------------ shot G: from behind. The broken edge of the floor crumbles under his foot
STEP,CRACK,TIPS=25.0,25.375,25.75                      # one step back; the edge breaks; he goes over
CHUNK=[(24,24),(40,19),(62,21),(74,30),(66,41),(38,44)]        # the piece of floor that breaks off (stage units about the tower)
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
        w=max(0.,t-CRACK-.125); S.draw2d(lambda c:slab(c,[(a-x0,b-y0) for a,b in CHUNK]),key='slab',x=TX+x0+6*w,y=TY+y0+5+230*w*w,w=80,h=60,res=8,z=ZT,rot=6+70*w,shadow=.4,shadow_off=(2,4),shadow_blur=5)
        for i,(dx_,dy_,r_,vx) in enumerate(((40,34,3.6,12),(56,30,2.6,26),(30,36,2.0,-10),(66,34,1.8,34))): w=max(0.,t-CRACK-.05*i); S.draw2d(lambda c,r_=r_,i=i:stone(c,r_,i),key=f'stone{i}',x=TX+dx_+vx*w,y=TY+dy_+200*w*w+14*w,w=14,h=14,res=8,z=ZT,rot=200*w*(1 if i%2 else -1),shadow=.3,shadow_off=(1,2),shadow_blur=3)
def slab(c,P_):
    poly(c,[(a,b+7) for a,b in P_],(.42,.28,.17,1)); poly(c,P_,(.86,.52,.25,1)); q=skia.Path(); q.addPoly([skia.Point(float(a),float(b)) for a,b in P_],True); c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.22,.11,.05,1),Style=skia.Paint.kStroke_Style,StrokeWidth=.7))
def stance(p):
    leg=dict(legL=-8,shinL=6,legR=9,shinR=-7)
    if p<STEP: return dict(leg,root=(-2,-14,2),torso=-3,head=(27,0,6),armL=14,foreL=8,armR=-20,foreR=-14,h_compass=72,crest=16),'wonder',dict(eyes='up',mouth='o')
    if p<CRACK: return dict(root=(-2,-34,12),torso=-2,head=(25,0,6),armL=20,foreL=12,armR=-24,foreR=-16,h_compass=70,crest=12,legL=-20,shinL=8,legR=18,shinR=-14),'wonder',dict(eyes='up',mouth='o') # one step back, still looking up
    S_=dict(eyes='down',mouth='o')
    if p<CRACK+.25: return dict(root=(-10,-42,28),torso=2,head=(-14,0,8),armL=84,foreL=16,armR=-70,foreR=-30,h_compass=50,crest=-24,legL=-34,shinL=2,legR=14,shinR=-6),'shock',S_                             # the floor is gone under his foot
    if p<TIPS+.125: return dict(root=(-24,-48,30),torso=-6,head=(-8,0,6),armL=126,foreL=12,armR=-104,foreR=-16,h_compass=36,crest=-34,legL=-52,shinL=-8,legR=2,shinR=14),'shock',S_
    return dict(root=(-40,-52,38),torso=-8,head=(-2,0,6),armL=30,foreL=88,armR=-34,foreR=-70,h_compass=60,crest=-40,legL=-62,shinL=-14,legR=-6,shinR=24),'shock',S_                                          # over; he pulls the Compass to him
def draw(S,t):
    p=step(t)
    if t>=I0: # he falls: nothing but the Form and him
        to=t-SHIFT; S.camera(0,0,0,1); form(S,to,t); S.cam=[0.,0.,0.,1.,0.]; fall.draw(S,to); w=smooth(prog(to,24.0,24.4)); S.post.update(bloom=lerp(.4,.45,w),paper=lerp(.5,.42+.08*(25-to),w),vig=lerp(.34,.30,w)); return
    if B0<=t<C0 or D0<=t<E0: closeup(S,t,p)
    elif F0<=t<G0: awe(S,t,p)
    elif t>=G0: edge_shot(S,t,p)
    else: world(S,t,p)
    g=smooth(prog(t,.15,1.3)); S.post.update(bloom=.4*g,paper=.5*g,vig=.34*g,sharpen=.12*g,grain=.022*g) # frame 0 is the finished last frame of s11, so its finish is not laid on twice
