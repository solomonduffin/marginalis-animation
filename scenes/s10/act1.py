"""s10, version 2, 0 to 14.25 s: one set (the tower before the tear), one want: to shut it.
0-3 they rush out over him | 3-7.1 he hauls the great flap across the light, a claw takes it from him | 7.1-14.25 the Compass: the circle, one breath of hope, it rips open twice as wide."""
from world import *
from kit import tear as TR
from kit.tear import tear as ktear
from kit.motion import _mix
def mix_(a,b,u): return tuple(v if i<3 else b[i] for i,v in enumerate(_mix(a,b,u))) if isinstance(b,tuple) else _mix(a,b,u)
TC=(40.,-10.); R0=430.; TX,TY=-20.,300.; TW=740; H=560.; FLOOR=TY+20; END=14.875
RUN,LEAP,CATCH,GRIP,SPRING,LAND=3.5,3.875,4.0,6.375,6.875,7.25
PICK,DRAW0,DRAW1,SHUT0,SHUT1,HOPE,SNAP,GASP,WORRY=8.0,8.875,9.75,9.875,10.375,10.75,11.75,12.25,13.375
LINE=11.625          # the gold line breaks; two poses later (SNAP) the page rips
FD='assets/cut/fool/motley/'
SHOW=('robe','crown')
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
# ---------------------------------------------------------------- arms that really reach: two bones, one target
def reach(P,x,y,h,pose,flip,rot,seed,p,side,to,open_=False,bend=1,squash=1.,k=1.):
    """angles for the arm on `side` ('L' or 'R' of the rig) so that the fist (or the open palm) lies on the stage point `to`"""
    a,f=('armL','foreLo' if open_ else 'foreL') if side=='L' else ('armR','foreRo' if open_ else 'foreR'); hp=((215,560) if side=='L' else (205,560)) if open_ else P.parts['handL' if side=='L' else 'handR']['at']
    q={n:v for n,v in pose.items() if n not in(a,f)}; q[a]=(0,0,0,k,k); M=P.solve(x,y,h,q,flip,rot,squash,1.,seed,p); S=np.array(P.point(M,a,*P.parts[a]['pivot'])); E=np.array(P.point(M,f,*P.parts[f]['pivot'])); W=np.array(P.point(M,f,*hp)); T=np.array(to,float)
    L1,L2=np.hypot(*(E-S)),np.hypot(*(W-E)); v=T-S; d=min(max(np.hypot(*v),abs(L1-L2)+1),L1+L2-.5); A=math.acos(max(-1,min(1,(L1*L1+d*d-L2*L2)/(2*L1*d)))); th=math.atan2(v[1],v[0])+bend*A; E2=S+L1*np.array([math.cos(th),math.sin(th)]); T2=S+v/max(np.hypot(*v),1e-6)*d; ph=math.atan2(*(T2-E2)[::-1])
    sg=-1 if flip else 1; w=lambda q:(q+180)%360-180; t1=w(math.degrees(th-math.atan2(*(E-S)[::-1]))*sg); t2=w(math.degrees(ph-math.atan2(*(W-E)[::-1]))*sg-t1); return {a:t1 if k==1 else (t1,0,0,k,k),f:t2}
def onhead(P,x,y,h,pose,flip,rot,seed,p,L=(10,150),R=(980,330),k=1.12):
    """both open hands on his cap"""
    M=P.solve(x,y,h,pose,flip,rot,1.,1.,seed,p); o={}
    for s,q in(('L',L),('R',R)): o.update(reach(P,x,y,h,pose,flip,rot,seed,p,s,P.point(M,'head',*q),True,-1 if (s=='L')!=flip else 1,k=k))
    return o
# ---------------------------------------------------------------- what the page does
def haul(p):
    if p<2.75: return .10+.05*math.sin(p*5)
    if p<CATCH: return pick(p,[(2.75,.30),(2.875,.52),(3.0,.66),(3.125,.70),(3.25,.67),(3.375,.70),(3.5,.68),(3.625,.70),(3.75,.68)])           # the wind lays it over the light: that gives him the idea
    if p<SPRING: return pick(p,[(CATCH,.69),(4.375,.73),(4.5,.77),(4.625,.79),(5.0,.82),(5.125,.86),(5.5,.90),(5.625,.93),(6.0,.97),(6.125,1.0),(6.75,.985)])
    return pick(p,[(SPRING,.72),(7.0,.36),(7.125,.05),(7.25,-.0),(7.375,.12),(7.5,.06),(7.625,.10)])
def shut(p):
    if p<SPRING: return .30*prog(haul(p),.79,1.) if p>=CATCH else 0.
    if p<SHUT0: return pick(p,[(SPRING,.16),(7.0,0.)])
    if p<SNAP+.125: return pick(p,[(SHUT0,.22),(10.0,.50),(10.125,.76),(10.25,.93),(SHUT1,1.)])
    return pick(p,[(0,.55),(SNAP+.25,.12),(SNAP+.375,0.)])
def grow(p): return pick(p,[(0,0.),(SNAP+.125,.18),(SNAP+.25,.62),(SNAP+.375,1.08),(SNAP+.5,1.0)])
def flaptip(S,T,h,row=-4,col=7): P=TR._flap(S,T,0,T.t,1.,h)[0][row,col]; return float(P[0]*T.r+T.x),float(P[1]*T.r+T.y)
# ---------------------------------------------------------------- the dark shapes that rush out over us
def dark(S,name,x,y,s,rot,flip=False,**k): S.sprite(name,x,y,scale=s,rot=rot,flip=flip,anchor=(.5,.5),tint=(.20,.13,.30),contrast=1.1,edge=0,**k)
def shape(S,k,x,y,s,ro):
    CA='assets/cut/cast/'
    if k=='claw':
        k_=s*1.35; r=math.radians(ro); T_=np.array([math.cos(r),math.sin(r)]); e=np.array([x+(236*T_[0]-78*T_[1])*k_,y+(236*T_[1]+78*T_[0])*k_]); c=np.array([TC[0]+30,TC[1]+10.]); D=np.hypot(*(c-e))
        if D>110:       # the forearm goes on, thinner and thinner, back into the light
            U=np.linspace(0,1,20)[:,None]; q=e*(1-U)**2+2*U*(1-U)*(e+T_*D*.5)+c*U*U; d=np.gradient(q,axis=0); d/=np.maximum(np.hypot(*d.T),1e-6)[:,None]; N=np.stack([-d[:,1],d[:,0]],1); w=lerp(30*k_,4.,1-(1-U)**1.5)*(1+.08*np.sin(U*40)); S.mesh('assets/cut/page/vellum.png',np.stack([q+N*w,q,q-N*w],1),shade=np.full((20,3),1.)*(.8+.2*np.sin(U*44)),tint=(.085,.058,.125))
        dark(S,CA+'sitter/foreR.png',x,y,k_,ro)
    elif k=='wing': dark(S,CA+'simurgh/wingR.png',x,y,s*1.5,ro)
    elif k=='wings': S.eth.draw(x,y+260*s,520*s,t=S.T,rot=ro,tint=(.17,.11,.26),edge=0,seed=61)
    elif k=='horned': dark(S,'assets/cut/s10/sil_horned.png',x,y+45*s,s,ro)
    elif k=='giant': S.giant.draw(x,y+340*s,760*s,t=S.T,rot=ro,tint=(.17,.11,.26),edge=0,seed=62,pose=dict(armL=20,armR=-20))
    elif k=='bird': S.simurgh.draw(x,y+200*s,430*s,t=S.T,rot=ro,tint=(.18,.12,.28),edge=0,seed=63)
    elif k=='arms':
        for i in range(9): a=-104+26*i+ro; r=math.radians(a); S.sprite(FD+'foreL_open.png',x+math.sin(r)*60*s,y-math.cos(r)*60*s,scale=s*.62,rot=a+180,anchor=(.48,.08),tint=(.20,.13,.30),edge=0)
        S.points([(x,y)],[150*s],(.075,.05,.11,1.))
    elif k in('pyramid','sting'): dark(S,C+f'sil_{k}.png',x,y,s*.86,ro)
#      start  what      flies to (degrees, 0 right, 90 down)   size  rot0  spin
RUSH=[(.75,'horned',-128,.85,-8,-14),(1.0,'wing',-28,1.0,8,20),(1.25,'claw',172,1.1,6,8),(1.5,'giant',-84,.95,-6,10),(1.75,'pyramid',38,.95,0,16),(2.0,'arms',-150,.90,0,-26),(2.25,'sting',-40,.95,-20,40)]
def rush(S,p,off=(0,0),grow_=1.):
    for t0,k,a,sz,r0,sp in RUSH:
        u=(p-t0)/.75
        if not 0<=u<=1.01: continue
        s=.10*math.exp(3.35*u)*sz; d=900*(math.exp(2.4*u)-1)/(math.e**2.4-1)*1.15; r=math.radians(a); shape(S,k,TC[0]+math.cos(r)*d+off[0]*s,TC[1]-10+math.sin(r)*d*.72+off[1]*s,s*grow_,r0+sp*u)
# ---------------------------------------------------------------- him
def fool(S,p,T):
    """(x, y, height, kwargs), and which hand holds the Compass"""
    P=S.fool2 if (1.125<=p<3.125 or CATCH<=p<SPRING or 8.5<=p<HOPE or p>=WORRY) else S.fool; h=H; seed=2; q=lambda **k:k; dg=lambda a:dangle(p,a,1.5 if a>.8 else .7)
    fc,sw=pick(p,[(0,('shock',{'eyes':'wide'})),(3.125,('effort','')),(SPRING,('shock',{'eyes':'wide'})),(PICK,('conc','')),(HOPE,('happy','')),(GASP,('shock',{'eyes':'wide'})),(WORRY,('worry',''))]); 
    look=lambda e:{'eyes':e}
    if fc=='effort': fc,sw='concentrate',{'eyes':'left' if p<4.4 else 'tight' if p>=4.875 else 'left','mouth':'flat' if p<CATCH else 'mad'}
    elif fc=='conc': fc,sw='concentrate',{'eyes':'left'}
    elif fc=='happy': sw={'eyes':'left'}
    elif fc=='worry': sw={'eyes':'left'}
    out=lambda x,y,fl,ro,ps,show,**k:(P,x,y,h,dict(pose=add(dg(k.pop('sw',.5)),ps),face=fc,swap=sw,flip=fl,rot=ro,show=SHOW+show,seed=seed,parts_fx=dict(robe=dict(wave=(k.pop('blow',10),760,-p*9,1),wave_pin='top'),crown=dict(glint=.5)),**k))
    if p<1.125:         # thrown back, an open hand against the light
        A=q(root=(9,0,0),torso=7,head=9,armL=84,foreLo=42,armR=-68,foreR=-40,h_compass=76,crest=16,earL=14,earR=-16); return out(-150,FLOOR,True,0,A,('compass','openL'),blow=22,sw=1.4)
    if p<3.125:         # he throws himself down, both hands over his head
        i=min(3,int((p-1.125)*8+.01)); ro=(-22,-52,-80,-78)[i]; x=(-60,60,190,190)[i]; y=FLOOR+(-14,10,0,0)[i]; base=q(torso=(4,8,8,8)[i],head=(6,10,12,12)[i],crest=10)
        if p>=2.875: ro,x,y=((-56,150,FLOOR),(-34,110,FLOOR))[int((p-2.875)*8+.01)]; base['head']=0
        return out(x,y,True,ro,{**base,**onhead(P,x,y,h,base,True,ro,seed,p)},('openL','openR'),blow=16,sw=.9,sleeves='front')
    if p<RUN: b=q(torso=-3,head=8,armL=46,foreLo=52,armR=-30,foreRo=-20,crest=6); return out(70,FLOOR,False,0,b,('openL','openR'))          # he has seen the flap: that is how to shut it
    if p<LEAP:          # three running steps to the edge
        i=int((p-RUN)*8+.01); x=(0,-90,-165)[i]; b=q(root=(-8+3*i,0,(-14,0,-14)[i]),torso=-8,head=6,armL=(70,30,80)[i],foreLo=(30,20,20)[i],armR=(20,-40,24)[i],foreRo=-10); return out(x,FLOOR,False,(-3,3,-3)[i],b,('openL','openR'),sw=1.4,blow=18)
    if p<SPRING:        # both fists on the flap
        hl=haul(p); tx,ty=flaptip(S,T,hl); tip2=flaptip(S,T,hl,-4,9); 
        if p<4.625: i=int((p-LEAP)*8+.01); ro=(4,10,-6,4,8,12)[min(i,5)] if i>=0 else 0; x=tx+38; y=min(FLOOR,ty+470) if p>=CATCH else FLOOR-70; b=q(root=(0,0,0),torso=-2,head=-10,crest=14)
        else:
            k=pick(p,[(4.625,0),(4.75,1),(5.125,0),(5.25,1),(5.625,0),(5.75,1),(6.125,1)]); mv=any(abs(p-v)<.01 for v in(4.875,5.0,5.375,5.5,5.875,6.0)); ro=(12 if not k else 21)+(6 if p>=6.0 else 0); x=tx+(16 if not k else -14); y=FLOOR+4; b=q(torso=5,head=-14,crest=-12); x+=2*math.sin(p*50)*k
        if p<CATCH: tx,ty=-205,-235; tip2=(tx+16,ty+10)
        o=dict(b)
        o.update(reach(P,x,y,h,b,False,ro,seed,p,'L',(tx-8,ty-12),False,-1,k=1.15)); o.update(reach(P,x,y,h,b,False,ro,seed,p,'R',(tx+10,ty+22),False,1,k=1.4)); return out(x,y,False,ro,o,(),sleeves='front',sw=.8 if p<4.6 else .4,blow=12)
    if p<PICK:          # flung back, on his back at the other side
        i=min(3,int((p-SPRING)*8+.01)); x=(90,-10,-110,-100)[i]; ro=(40,62,84,78)[i]; y=FLOOR-(60,90,4,0)[i]; b=q(torso=(6,4,-6,-6)[i],head=(-14,-10,-18,-16)[i],armL=(80,110,60,40)[i],foreLo=(20,10,30,30)[i],armR=(-60,-90,-40,-30)[i],foreRo=(-20,-10,-20,-20)[i],crest=(-20,-20,16,4)[i])
        if p>=7.75: b.update(reach(P,x,y,h,b,False,ro,seed,p,'L',CPOS,True,1))                                         # his hand falls on it: the Compass!
        return out(x,y,False,ro,b,('openL','openR'),blow=14)
    CX=160
    if p<8.5: i=int((p-PICK)*8+.01); ro=(62,34,14,4)[i]; x=(-40,50,150,CX)[i]; b=q(torso=(-4,0,2,0)[i],head=(-14,-8,0,4)[i],armL=40,foreLo=40,armR=(-20,-60,-110,-128)[i],foreR=(-30,-30,-30,-20)[i],h_compass=(40,60,80,90)[i]); return out(x,FLOOR,False,ro,b,('compass','openL'))
    if p<HOPE:
        base=q(torso=-5,head=6,crest=8); a=360*prog(p,DRAW0,DRAW1); r=math.radians(a); rad=0 if p<DRAW0 or p>=DRAW1 else 46; c0=(CX-150,FLOOR-H*.70); to=(c0[0]+math.sin(r)*rad,c0[1]-math.cos(r)*rad); L_=reach(P,CX,FLOOR,h,base,False,-4,seed,p,'L',(to[0]+4,to[1]+16),False,-1,k=1.2); R_=reach(P,CX,FLOOR,h,base,False,-4,seed,p,'R',to,False,1,k=1.62); base.update(L_); base.update(R_); base['h_compass']=(18+14*math.sin(r)-R_['armR'][0]-R_['foreR']+4+180)%360-180; return out(CX,FLOOR,False,-4,base,('compass',),sw=.35,sleeves='front')
    if p<GASP:     # it holds. one breath
        b=q(torso=3,head=3,armL=18,foreLo=10,armR=-22,foreR=-36,h_compass=34,crest=0); return out(CX,FLOOR,False,0,b,('compass','openL'),sw=.0,blow=0)
    if p<WORRY:
        i=min(2,int((p-GASP)*8+.01)); b=q(root=((8,14,11)[i],0,0),torso=6,head=-12,armL=(60,86,78)[i],foreLo=(40,50,46)[i],armR=(-50,-78,-70)[i],foreR=(-30,-30,-26)[i],h_compass=50,crest=18); return out(CX+(6,20,16)[i],FLOOR,False,0,b,('compass','openL'),sw=1.2,blow=22)
    i=min(3,int((p-WORRY)*8+.01)); b=q(root=(2,0,(0,6,14,12)[i]),torso=(3,-2,-4,-4)[i],head=(-6,2,7,6)[i],crest=(10,0,-14,-12)[i],earL=-8,earR=10); hd=onhead(P,CX+10,FLOOR,h,b,False,0,seed,p); lo=q(armL=50,foreLo=60,armR=-50,foreRo=-60); k=(.35,.8,1,1)[i]; b.update({n:mix_(lo[n],v,k) for n,v in hd.items()}); return out(CX+10,FLOOR,False,0,b,('openL','openR'),sleeves='front',sw=.5,blow=16)
CPOS=(150.,FLOOR+34.)
def compass_down(p): return (1.125<=p<PICK) or p>=WORRY
def compass(S,p):
    x,y,ro=pick(p,[(0,(-250,120,30)),(1.25,(-60,250,120)),(1.375,(60,FLOOR+10,200)),(1.5,(130,FLOOR+22,250)),(1.625,(150,FLOOR+30,262)),(WORRY,(150,240,150)),(WORRY+.125,(120,FLOOR+20,230)),(WORRY+.25,(110,FLOOR+34,258))]); sc=.86*H/3130
    foot_shadow(S,x,y+12,150); S.sprite(FD+'h_compass.png',x,y,scale=sc,rot=ro,anchor=(.5,.5),shadow=.4,edge=.85,glint=.4)
def foot_shadow(S,x,y,w): S.points([(x,y)],[(w*2.2,w*.44)],(.04,.02,.07,.55))
# ---------------------------------------------------------------- the claw that comes round the edge
def claw(S,p,T,front=False):
    """the arm lies behind the torn edge, the fingers over the flap"""
    if not 6.0<=p<7.25: return
    x,y=flaptip(S,T,haul(min(p,6.875)),-9,1); k=pick(p,[(6.0,.60),(6.125,.25),(6.25,.06),(GRIP,0.),(SPRING,-.04),(7.0,.35),(7.125,.8)]); x+=92-430*k; y+=-34+30*k
    if front and p>=7.0: return
    S.sprite('assets/cut/cast/sitter/foreR.png',x+56,y,w=600,rot=pick(p,[(0,-6),(GRIP,3),(6.75,-7),(SPRING,-16)]),flip=True,anchor=(0.,.22),edge=.85,tint=(1,1,1) if front else (.80,.78,.86),**(dict(crop=(0,0,.44,1)) if front else {}))
# ---------------------------------------------------------------- the shot
def cam(S,t):
    z=keys(t,[(0,1.22),(.9,1.22),(2.6,.98),(3.4,.98),(4.5,1.02),(6.2,1.06),(6.9,1.06),(7.7,.96),(10.375,.96),(10.72,2.25),(SNAP+.04,2.25),(SNAP+.42,.84),(12.98,.84),(13.35,2.2),(END,2.3)])
    x=keys(t,[(0,-40),(.9,-40),(2.6,10),(10.375,30),(10.72,120),(SNAP+.04,120),(SNAP+.42,40),(12.98,40),(13.35,196),(END,204)]); y=keys(t,[(0,40),(.9,40),(2.6,0),(10.375,-14),(10.72,-96),(SNAP+.04,-96),(SNAP+.42,0),(12.98,0),(13.35,-112),(END,-122)]); S.camera(x,y,0,z)
def shake(S,t,t0,a,dur=.5):
    if t0<=t<t0+dur: u=(t-t0)/dur; e=a*(1-u)**2; S.shake=(S.shake[0]+e*math.sin(t*61),S.shake[1]+e*math.cos(t*73))
def act1(S,t):
    p=step(t); S.hm=None; cam(S,t); [shake(S,t,a,b) for a,b in((1.375,6),(5.0,3),(5.5,3),(6.0,3),(LAND,9),(SNAP,6),(SNAP+.25,16))]
    L=S.project(*TC); c0=S.cam[:]; far=SHUT0<=p<SNAP+.375 and not getattr(S,'cpu',0)
    hl,sh,gr=haul(p),shut(p),grow(p); dr=DRAW0<=p<LINE; ring=prog(p,DRAW0-.125,DRAW1-.125) if dr else 1.; hot=(1. if p<SHUT1 else .45) if dr else 0.
    if PICK<=p<DRAW0: ring=1.
    fx=dict(between=(lambda:claw(S,p,S.TT)) if 6.<=p<7.25 else None,haul=max(0.,hl),shut=sh,grow=gr,ring=ring,snap=0. if dr else 1.,ringhot=hot,ringw=1.25 if dr else 1.,white=1-smooth(prog(t,.04,.5)))
    if p>=SNAP: fx['snap']=1.
    S.TT=TT=TR.Tear(); TT.x,TT.y,TT.r,TT.shut,TT.zp,TT.op,TT.t=TC[0],TC[1],R0,sh,0.,1.,t; TT.G=1+gr*(TR.GROW-1); TT.Gw=TT.G**.55
    def page(): S.sprite(S.sky3,40,10,w=2560 if not far else 2900,bright=.86,glint=.55); return ktear(S,TC[0],TC[1],R0,t,**fx)
    if far:
        zb=min(max(c0[3]*.55,.78),1.3); S.camera(c0[0],c0[1],0,zb)
        with S.group(keep=True) as gp: T=page()
        S.camera(*c0[:4]); gp['tex'].build_mipmaps(); S.layer_sprite(gp,w=1920*c0[3]/zb,screen=True)
        with S.group(keep=True) as gm: S.layer_sprite(T.group,w=1920*c0[3]/zb,screen=True)
        T.group=gm; T.mask=gm['tex']; S.hm=gm
    else: T=page()
    T.t=t
    if dr and p<DRAW1: a=2*math.pi*ring; q=T.pt(TR.RING*math.sin(a),-TR.RING*math.cos(a)); S.points([q,q],[[150,150],[46,46]],[(1.6,.9,.25,.55),(2.4,1.9,1.1,.95)],blend='add')
    with S.group(keep=True) as G:
        tw=lambda im:S.sprite(im,TX,TY-150*TW/660,w=TW,anchor=(.5,0))
        with S.group(keep=True) as gb: tw(S.twb)
        gb['tex'].build_mipmaps(); lit(S,gb,L,rw=5,rim=.7,dark=.12,amb=(.96,.90,.90))
        it=fool(S,p,T); lying=(1.375<=p<3.) or (7.1<=p<8.1)
        if p<LEAP or p>=4.5: foot_shadow(S,it[1]+(0 if not lying else (-200 if p<4 else 200)),FLOOR+8,130 if not lying else 230)
        if compass_down(p): compass(S,p)
        wave(S,p,[it],L,None,0,hm=T.group,rw=5,rim=.9 if sh<.9 else .3,dark=.10,off=(9,14),drop=.34,amb=(1.05,1.02,1.0))
        with S.group(keep=True) as gf: tw(S.twf)
        gf['tex'].build_mipmaps(); lit(S,gf,L,rw=6,rim=.75,dark=.22,amb=(.96,.89,.88))
    G['tex'].build_mipmaps(); dropsh(S,G,(18,30),.42,T.group,3.2); S.layer(G)
    if 6.25<=p<7.125:
        with S.group(keep=True) as gc: claw(S,p,T,True)
        gc['tex'].build_mipmaps(); dropsh(S,gc,(8,14),.4,None,2.); lit(S,gc,L,rw=5,rim=.8,dark=.15,amb=(.80,.78,.86))
    if .7<p<3.4:
        with S.group(keep=True) as gs: rush(S,p,off=(-50,150),grow_=1.05)
        gs['tex'].build_mipmaps(); S.layer_sprite(gs,opacity=.55,flat=1.,flatcol=(.03,.015,.07),sharp=4.,screen=True,mask=G['tex'])
        with S.group(mask=T.mask,invert=True): dropsh(S,gs,(-40,60),.45,None,4.6)
        with S.group(keep=True) as gr_: rush(S,p)
        lit(S,gr_,L,rw=7,rim=.8,dark=.0,hem=0,inhole=True,amb=(1,1,1),rr=3.)
    S.post.update(fade=1-smooth(prog(t,0.,.34)),fcol=VIO,vig=.26,vcol=(.30,.22,.36),bloom=.34,paper=.26,sat=1.06)
