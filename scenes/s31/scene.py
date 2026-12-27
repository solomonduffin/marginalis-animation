"""s31 THE PAPER DEVILS. 21.0 s. The comedy of the apprentice: hope, near pride, horror.
  6a 0      black; the hole flickers up small. Alone he presses its two edges together, back against one, a foot against the other; pulls the Compass near with one toe; draws his circle; SHUT at 4.0
  6b 5      near: he believes it. 6.25 the gold line snaps, HIT, the hole is twice as wide
  6c 7      out of the enormous hole comes: one devil, not very big, busy. The Compass opens like shears. SNIP 8.75. Two halves of paper. He is nearly proud
  6d 10.5   the halves twitch, rise, unfold: two (11.375), eight, hand in hand (12.25)
  6e 13     each snip another chain (13.0, 13.625, 14.25); 15 the tower from outside: they wind up round it, STOP with both palms, they lift him (16.75) and wrap him (17.25)
  6f 17.5   THE PICTURE: wrapped, carried, the shears open in his hand; 18.625 back to the whole page, garlands along the frame and the border; 20.875 all stand still in one pose = the first picture of s32
Two sets: the floor of the tower (6a to 14.99, units: he is 650 high) and the whole page (lastpage.py, from 15.0 on)."""
import math
from kit import *
from kit.flow import *
from kit import flow as FL, gags, chaosfool as CF, paperdevil as PD, tear as TR
import numpy as np, skia
import lastpage as LP
DUR=21.
T1,T2,T3,T4,T5,T6=5.,7.,10.5,13.,15.,18.625; SHUT=4.; SNAP=6.25; SNIP=8.75
H=650.; GY=330.; HX,HY,HR=0.,-70.,300.          # he, the ground, the hole
HL3='assets/plates/hell3/'
def setup(S):
    LP.setup(S); S.floorb=S.tex('assets/cut/s09/floor_big.jpg'); A_=LP.WHO+LP.WHO2; S.crew=[cast(S,names=A_[i::4]) for i in range(4)]; S.aud=S.lpS
    for n in('sky.jpg','far.png'): S.tex(HL3+n)
    gags.setup(S,'knitter broom door umbrella cloth goose')
# ------------------------------------------------ the set: the top of the tower
RX,PIT,CZ=1500.,.235,2600.
def onfloor(X,Z): m=1/(1+Z/CZ); return X*m,GY+50-Z*math.sin(PIT)*m
def floor(S,lit,at=(0,0),cold=1.,base=.10):
    """the great wheel under his feet, in perspective. lit: how strongly the hole shines on it, at=(x,z) from where"""
    R_=np.linspace(0,1,22)[:,None]; A=np.linspace(0,2*np.pi,73)[None]; X=RX*R_*np.cos(A); Z=RX*R_*np.sin(A); m=1/(1+Z/CZ); P=np.stack([X*m,GY+50-Z*math.sin(PIT)*m],-1); uv=np.stack([.4955+.463*R_*np.cos(A+.5),.4955-.463*R_*np.sin(A+.5)],-1)
    d=np.hypot(X-at[0],(Z-at[1]))/900.; sh=base+lit*np.exp(-d*d*.9); S.mesh(S.floorb,P,sh,uv=uv,tint=(1.,.86-.06*cold,.80+.16*cold))
    a=np.linspace(0,2*np.pi,73); e=np.stack([RX*np.cos(a)/(1+RX*np.sin(a)/CZ),GY+50-RX*np.sin(a)*math.sin(PIT)/(1+RX*np.sin(a)/CZ)],-1)
def hellback(S,k,t):
    """the land behind: dark, warm; k = how much of it one sees"""
    if k<=0: return
    S.sprite(HL3+'sky.jpg',0,-260,h=1560,z=3000,bright=.95*k,sat=.9); S.sprite(HL3+'far.png',0,-130,h=1330,z=2200,bright=.8*k)
def foot(S,x,y,w=520): S.points([(x,y)],[[w,w*.15]],(0,0,0,.6))
def edges(T,y0,y1):
    q=np.array([T.edge(f) for f in range(0,360,2)]); m=(q[:,1]>y0)&(q[:,1]<y1); l=q[m&(q[:,0]<T.x)][:,0]; r=q[m&(q[:,0]>=T.x)][:,0]; return (float(l.max()) if len(l) else T.x-90),(float(r.min()) if len(r) else T.x+90)
def snippets(S,t,t0,n=120,spread=1300,y0=-700,y1=700,sz=20,x=0.,seed=0):
    """it rains snippets of vellum"""
    p=step(t); i=np.arange(n); r=lambda k:np.array([rnd('sn',seed,k,int(j)) for j in i]); a=t0+r(1)*1.2; u=(p-a)*(.55+.4*r(2)); u=u%1.6; ok=p>a; X=x+(r(3)*2-1)*spread+60*np.sin(p*4+i); Y=y0+(y1-y0)*u/1.2; c=.75+.25*np.abs(np.sin(p*7+i)); s=sz*(.5+r(4)); col=np.stack([.90*c,.82*c,.66*c,np.where(ok&(u<1.2),1.,0.)],1); S.points(np.stack([X,Y],1),np.stack([s,s*(.35+.6*np.abs(np.sin(p*9+i*2)))],1),col,rot=p*200+i*40,img=S._snip)
def snipimg(S):
    if not hasattr(S,'_snip'):
        a=np.zeros((64,64,4),np.uint8); im=skia.Surface(a); c=im.getCanvas(); q=skia.Path(); q.moveTo(6,10); q.lineTo(58,4); q.lineTo(50,40); q.lineTo(24,60); q.close(); c.drawPath(q,skia.Paint(AntiAlias=True,Color=skia.ColorWHITE)); S._snip=S.tex(a,key='s31snip')
# ------------------------------------------------ 6a
def alone(S,t):
    p=step(t); S.camera(keys(t,[(0,0),(3.,20),(T1,40)]),keys(t,[(0,-60),(1.2,-40)]),0,keys(t,[(0,1.),(1.,1.),(T1,1.12)]))
    op=pick(p,[(0,0.),(.125,.06),(.25,.02),(.375,.12),(.5,.09),(.625,.22),(.75,.5),(.875,.85),(1.,1.)]) ; fl=pick(p,[(0,0.),(.125,.7),(.25,.2),(.375,.9),(.5,.4),(.625,1.),(1.,1.)])
    sh=keys(p,[(0,0.),(.875,.12),(1.,.32),(1.25,.30),(1.375,.46,ease_out),(1.75,.43),(1.875,.57,ease_out),(2.25,.55),(2.375,.64,ease_out),(3.,.61),(3.625,.62),(3.75,.72),(3.875,.86),(4.,1.)]); ring=clamp((p-3.)/.625) if p>=3. else 0.; lit=op*(1-sh)**.7
    floor(S,.70*lit+(.36 if p>=SHUT else .2*ring),at=(HX,-120),base=.035,cold=1-.9*(p>=SHUT))
    if p>=3.875: skin(S,p,.6 if p<SHUT else 1.)
    T=TR.tear(S,HX,HY,HR,t,open=max(op,.001),shut=sh,ring=ring,snap=0.,ringhot=1. if ring>0 else 0.,ringw=1.5,amb=(.30,.24,.26),glow=1.,reach=1.5,spill=fl)
    star(S,t)
    if p<.75: return post(S)
    l,r=edges(T,-60,130); k=H/372.; up=p>=3.
    foot(S,HX+90,GY+6,440)
    x=r-.20*H if p<3. else keys(p,[(3.,r-.20*H),(3.25,150),(9,150)]); q={}
    if p<.875: x=165.
    if p<2.5: pose=[(0,'LOOK'),(.875,'PUSH',3)]; jerk=.0 if (p*8)%4<2 else 4.; q=dict(fL=((l-x)/k+6,-62),hL=((l-x)/k+16,-214+jerk),hR=((l-x)/k+26,-170-jerk),lean=26+jerk)
    elif p<3.: pose='TOE'; u=pick(p,[(2.5,0.),(2.625,.25),(2.75,.6),(2.875,1.)]); q=CF.toe_pull(u)
    elif p<SHUT:       # the arm goes round with the golden line
        a=math.radians(-90+360*ring); pose='STOPUP'; q=dict(LH='fist',zL=1.5,aL=None,hL=(-60+64*math.cos(a),-262+100*math.sin(a)),lean=4+5*math.cos(a),hR=(74,-168))
    else: pose=[(0,'LOOK'),(4.25,'STAND',3)]; q=dict(lean=8,hL=(-52,-150)) if p>=4.25 else {}
    if p<1.: q={}
    if p<2.5: CF._shears(S,(r-.20*H-120*k,GY+8*k),-98,30.,120*k)
    with CF.lit_by(S,T,.9 if p<SHUT else .4,amb=(.95,.86,.90) if p<SHUT else (1.02,.84,.62)):
        CF.fool(S,x,GY,H,t,pose,[(0,'worry'),(3.75,'concentrate'),(4.25,'worry')],q=q,comp='toe' if 2.5<=p<3. else 'L' if 3.<=p else None,wind=.3,look='left' if p<3. else None)
    if p>=3. and p<SHUT: a=math.radians(-90+360*ring); S.points([T.pt(TR.RING*math.cos(a),TR.RING*math.sin(a))],60,(3.,2.2,.8,.9),blend='add')
    post(S)
def post(S,**k): S.post.update(**{**dict(vig=.45,vcol=(.05,.02,.05),bloom=.5,paper=.32,contrast=1.06,sat=1.06),**k})
# ------------------------------------------------ 6b
PALMS=((-58,-250,122,-14,5.25),(50,-190,112,10,5.375),(-62,-90,116,-22,5.5),(4,-330,100,4,5.5),(62,-40,120,16,5.625),(-56,50,118,-10,5.75),(14,60,104,6,5.75),(58,140,112,18,5.875),(-46,190,108,-12,5.875))
def skin(S,p,k=1.):
    """what has closed: the thin skin inside his golden line. It is painted before the tear, as a full round, and the tear pulls it together with the page. From 5.25 light comes through"""
    g=clamp((p-5.125)/.9)*k; c=S.project(HX,HY,0); z=S.cam[3]
    S.shader("""uniform vec2 c; uniform vec4 q; vec4 image(vec2 p){ vec2 u=vec2(p.x*540.-c.x,-p.y*540.-c.y)/q.x; float s=length(u)-372.; float n=fbm(u*.012),m=fbm(u*vec2(.05,.012)+9.); vec3 k=vec3(.62,.40,.27)*(.60+.65*n)*(.8+.4*m); float l=q.y*smoothstep(1.,.1,length(u)/372.)*(.45+.9*n); vec3 v=mix(vec3(.55,.20,1.1),vec3(1.1,.34,1.05),smoothstep(-250.,250.,u.y)); k=k*(1.+l)+v*l*.9; return vec4(k,q.z*smoothstep(3.,-3.,s)); }""",dict(c=(float(c[0]),float(c[1])),q=(z,g,k,0.)))
def behindskin(S,p):
    """after the tear: flat hands, very many, quite still, pressed against the thin skin from behind"""
    if p<5.25: return
    def f(o):
        for i,(hx,hy,hh,hr,ta) in enumerate(PALMS):
            if p>=ta: S.sprite('assets/cut/chaosfool/palm.png',HX+hx,HY+hy+30,h=hh,rot=hr,flip=i%2==1,opacity=o*(.55 if p<ta+.125 else 1.),flat=1.,flatcol=(.10,.03,.16),shadow=0)
    TR.bulge(S,lambda:f(1.),amount=.62,height=.55,thin=.9,hatch=.4,wrinkle=.5); f(.34)
def star(S,t):
    """far in the black one on a ladder hangs a single star back up, and moves it by a thumb's width (it falls in s32)"""
    p=step(t)
    if p<1.: return
    x,y=720.,-150.; o=clamp((p-1)*2)
    def lad(c):
        P=lambda w,a:skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.52*a,.36*a,.24*a,1),StrokeWidth=w,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap)
        for i in range(12):
            y0=-190+i*32; a=max(0.,1-i/11.5); [c.drawLine(sx*(16+i*.9),y0,sx*(16.9+i*.9),y0+32,P(6,a)) for sx in(-1,1)]; c.drawLine(-16-i*.9,y0+14,16+i*.9,y0+14,P(5,a*1.1))
    S.draw2d(lad,key='s31ladder',w=80,h=420,x=x+16,y=y+20,rot=7,opacity=o); one(S,t,'fish_ladder',x,y,150,face=1,gait='still',light=night(key=(.7,.6,.45)),opacity=o); dx=pick(p,[(0,0),(3.75,10)]); L=52
    def fn(c):
        q=skia.Path()
        for i in range(12): r=26 if i%2==0 else 10; a=math.radians(30*i-90); (q.moveTo if i==0 else q.lineTo)(r*math.cos(a),r*math.sin(a))
        q.close(); c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.98,.86,.52,1))); c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.25,.12,.05,1),Style=skia.Paint.kStroke_Style,StrokeWidth=2))
    S.draw2d(fn,key='s31star',w=64,h=64,x=x+46+dx,y=y-176,rot=6*math.sin(p*5)*(p<1.6),opacity=o,emit=.5)
def believes(S,t):
    p=step(t); u=p-SNAP; z=keys(t,[(T1,1.80),(SNAP,1.88),(6.45,1.22,ease_out),(T2,1.05)]); S.camera(keys(t,[(T1,40),(SNAP,40),(6.45,90,ease_out)]),keys(t,[(T1,-190),(SNAP,-196),(6.45,-90,ease_out)]),0,z,keys(t,[(T1,0),(SNAP,0),(6.4,-3),(T2,1.5)])); shake(S,t,[(SNAP,1.)],trem=6 if u>=0 else 0)
    if u>=0: hellback(S,.5*clamp(u*2),t)
    lit=clamp(u*4) if u>=0 else 0.; floor(S,.36+.6*lit,at=(HX,-120),base=.035,cold=lit)
    if u<0: skin(S,p)
    if u<0: T=TR.tear(S,HX,HY,HR,t,shut=1.,ring=1.,snap=0. if p<6.125 else .35,ringhot=1.,ringw=1.5,amb=(.42,.30,.24)); behindskin(S,p)
    else: T=TR.tear(S,HX,HY,HR,t,shut=pick(u,[(0,.80),(.125,.30),(.25,0.)]),grow=pick(u,[(0,0.),(.125,.25),(.25,.8),(.375,1.1),(.5,1.)]),ring=0.,amb=(.7,.56,.52),white=.05)
    with CF.lit_by(S,T,.4 if u<0 else 1.,amb=(1.06,.90,.70) if u<0 else (1.08,1.04,1.05)):
        CF.fool(S,150,GY,H,t,[(0,dict(pose='STAND',lean=8,hL=(-52,-150))),(SNAP,'STOP2'),(6.375,'HEAD',2)] if u>=0 else dict(pose='STAND',lean=8,hL=(-52,-150)),'happy' if p<6.125 else 'shock' if u>=0 else 'happy',comp='L' if u<0 else None,wind=.2 if u<0 else 1.)
    if u>=.125: CF._shears(S,(330,GY+16),-98,30.,215)
    k=H/372.; cuff=(150+50*k,GY-196*k)
    if u<0: S.sprite('assets/cut/s10/tower_back.png',400,52,w=330,crop=(0,.02,.20,.26),anchor=(.5,.0),bright=.55,tint=(1.1,.9,.7)); gags.knitter(S,392,56,150,t,'pull',rows=4+int((p-T1)*9),to=cuff,flip=True,bright=1.0,tint=(1.1,.92,.76))
    if u>=0:
        for i in range(22):
            a=.30+rnd('sh',i)*4.1; v=900+1500*rnd('v',i); j=int(rnd('k',i)*38); rr=120+v*u; S.sprite(f'assets/cut/s26/s{"hb"[i%2]}_{j:02d}.png',HX+rr*math.cos(a),HY+rr*math.sin(a)*.8,h=60+420*u*rnd('z',i)*1.4,rot=360*(rnd('q',i)+u*(rnd('r',i)-.5)*3),shadow=.5,tint=(.75,.62,.60))
    post(S)          # no pulse of light here: together with the jerk of the camera it made four light-dark changes in a second (limit 2)
# ------------------------------------------------ 6c, 6d
X0=640.; FX=X0+.31*H; HD=370.
def snip_(S,t):
    p=step(t); u=p-SNIP; am=smooth(prog(t,SNIP+.1,SNIP+.7)); dn=smooth(prog(t,T3-.15,T3+.5))-smooth(prog(t,11.95,12.4)); wd=smooth(prog(t,11.95,12.4))
    S.camera(700+30*dn-70*wd,-40+75*am*(1-dn)*(1-wd)+104*dn+90*wd,0,1.-.10*am*(1-dn)+.08*dn+.06*wd,0); shake(S,t,trem=2 if t<SNIP else 0)
    hellback(S,.62,t); LA=night(key=(1.0,.76,.58),amb=(.40,.33,.40),torch=.5,unify=.05); f=-1 if p<SNIP+.125 else 1 if p<SNIP+.75 else -1
    far(S,(t if p<7.5 else 7.5+.2*(t-7.5)),S.aud,[(-1700,-30),(-600,-70),(600,-60),(1500,-90),(2600,-30)],n=420,h=(56,89),rows=5,depth=130,z=1300,light=LA,face=f,torches=.02,lances=.12)
    floor(S,.85,at=(150,-150),base=.16,cold=.8)
    T=TR.tear(S,HX,HY,HR,t,grow=1.,ring=0.,amb=(.62,.50,.48))
    bk=pick(p,[(0,0),(11.125,30),(11.25,90),(11.375,140),(12.25,190),(12.375,230)])
    foot(S,FX+bk+20,GY-54,600)
    if p<7.625: CF._shears(S,(FX-150,GY-20),-98,30.,215)
    with CF.lit_by(S,T,.9):
        CF.fool(S,FX+bk,GY-60,H,t,[(0,'HEAD'),(7.625,'SNIPDOWN',4),(10.375,'LOOK',1),(12.375,'HEAD')],[(0,'shock'),(7.625,'concentrate'),(SNIP+.625,'happy'),(10.375,'worry'),(11.5,'shock')],shears=CF.cut(t-SNIP) if 7.625<=p<10.375 else None,look='down' if 9.25<p<10.375 else None,comp='R' if p>=10.375 else None,wind=.35)
    # the one with the broom: he sweeps up to the half that lies in his way, waits until it lifts its foot (it does, at 11.25), sweeps that place too and goes on his way
    bx=pick(p,[(0,1240)]) if p<7 else 1240-60*(p-7) if p<SNIP else 1135 if p<9.375 else max(905,1135-260*(p-9.375)) if p<11.5 else min(1420,905+330*(p-11.5)); by=lerp(GY-10,GY+70,clamp((p-9.375)/.8))
    gags.broom(S,bx,by,lerp(170,185,clamp((p-9.375)/.8)),t,'sweep' if p<SNIP or 9.375<=p<10.25 or p>=11.375 else 'wait',flip=p<11.5,bright=.82)
    # he comes out of the light, small, on his way to work
    if p<SNIP:
        v=clamp((p-T2)/1.125); x=lerp(60,X0,v); h=lerp(120,HD,v**.8); y=lerp(GY-150,GY,v**.8)
        foot(S,x,y+2,h*1.3); PD.devil(S,x,y,h,t,act='walk' if v<1 else 'still',face='busy',rate=1.6)
    else:
        if u<.25: foot(S,X0,GY+2,480)
        PD.snip(S,X0,GY,HD,t-SNIP)
    # snippets fall from the shears and lie still; when the halves twitch, each creeps back to the half it came from
    if 0<=u and p<11.25:
        snipimg(S)
        for i in range(12):
            sd=-1 if i%2 else 1; r=lambda k:rnd('cr',i,k); v=clamp(u/.5); lx=X0+sd*(70+330*r(1)); ly=GY+20+95*r(2); bk_=clamp((p-10.25-.25*r(3))/.7); x=lerp(X0,lx,v); y=lerp(GY-HD*.5,ly,v*v)-120*math.sin(math.pi*v)*r(4); x,y=lerp(x,X0+sd*60,bk_),lerp(y,GY+60,bk_)
            S.sprite(S._snip,x,y,h=20+16*r(5),rot=360*r(6)+(p*500*(v<1))+(25*math.sin(p*25) if 0<bk_<1 else 0),sy=.6,tint=(.86,.80,.62),shadow=.6,shadow_off=(2,4),shadow_blur=4)
    if 0<=u<.125: S.points([(X0,GY-HD*.55)],[[22,HD*1.3]],(3.,2.6,1.5,.9))
    post(S)
# ------------------------------------------------ 6e, first half: three snips, three chains
SN=(13.,13.625,14.25)
def chains(S,t):
    p=step(t); S.camera(keys(t,[(T4,0),(T5,30)]),keys(t,[(T4,10),(T5,-50)]),0,keys(t,[(T4,1.10),(13.5,.96,ease_out),(T5,.84)]),keys(t,[(T4,-3),(T5,3)])); shake(S,t,[(s,.42) for s in SN],trem=5)
    hellback(S,.75,t); L=LP.hell(at=(HX,HY)); floor(S,.95,at=(0,-150),base=.2,cold=.8)
    T=TR.tear(S,HX,HY,HR,t,grow=1.,ring=0.,amb=(.66,.54,.52))
    for i,(c,pts) in enumerate(((S.crew[0],((0,-60,50,30),(-420,-260,160,150),(-1300,-420,380,360))),(S.crew[1],((0,-60,50,30),(430,-260,160,150),(1300,-430,380,360))),(S.crew[2],((0,-60,50,30),(-520,60,140,150),(-1350,160,300,330))),(S.crew[3],((0,-60,50,30),(520,60,140,150),(1350,150,300,330))))): stream(S,t,c,pts,rate=14,speed=3.2,air=True,light=L,seed=i+4,part=[(0,-140,190)],shadow=.5)
    g=lambda i,n:0. if p<SN[i] else n*pick(p-SN[i],[(0,.18),(.125,.45),(.25,.8),(.375,1.)]); kw=dict(t=t,act='march',face='glee')
    def side(s,x,y,x1,y1,h,n,o,**k):          # out of his shears to one side; all show their faces, so the left one is pushed out from him
        if o<1: return
        W=o*2*PD.halfwidth(h)*.974; q=[(x,y),(x+(x1-x)*.5,(y+y1)/2),(x1,y1)] if s>0 else [(x-W,y+(y1-y)*W/x1),(x,y)]; LP.solid(S,lambda **l:PD.chain(S,q,n,h,open=o,side='end',shift=(0 if s<0 else 60*(p-T4)),**{**kw,**dict(tint=LP.GREEN,shadow=.7,shadow_off=(10,14)),**k,**l}),.014*h)
    side(-1,-60,GY-80,1500,GY-40,250,16,g(0,16),bright=.9); side(1,60,GY-80,1500,GY-40,250,16,g(1,16),bright=.9)
    i=sum(p>=s for s in SN)-1; s0=SN[i]; fl=i==1
    with CF.lit_by(S,T,.9): CF.fool(S,(60,-60,40)[i],GY-20,560,t,'SHEARS',[(0,'shock')],flip=fl,shears=pick(p-s0,[(0,0.),(.25,.5),(.375,1.)]),wind=.8)
    side(-1,-120,GY+70,1500,GY+150,330,13,g(1,13)); side(1,120,GY+70,1500,GY+150,330,13,g(2,13))
    if p>=SN[2]: v=pick(p-SN[2],[(0,.0),(.125,.3),(.25,.6),(.375,.85),(.5,1.)]); LP.solid(S,lambda **l:PD.row(S,0,GY+620-260*v,620,9,t,open=9*max(v,.12),face='glee',act='march',wrong=5,**{**dict(bright=.92,shadow=.8,shadow_off=(14,20),tint=LP.GREEN),**l}),8.)
    snipimg(S); snippets(S,t,13.,n=110,sz=26); post(S)
# ------------------------------------------------ 6e second half and 6f: the whole page
def page(S,t):
    p=step(t); st=lambda a,b,n=1.:n*clamp((p-a)/(b-a)); snipimg(S)
    cam=(TX(t),keys(t,[(T5,470),(16.4,360,smooth),(17.25,70,ease_out),(T6,40),(19.6,80,smooth)]),keys(t,[(T5,.70),(16.4,.76,smooth),(17.25,.68,ease_out),(T6,.74),(19.6,.4655,smooth)]),keys(t,[(T5,5),(17.25,-3),(T6,2.5),(19.6,0,smooth)]))
    lift=pick(p,[(0,0.),(16.75,.3),(16.875,.7),(17.,1.)]); wr=p>=17.; f=dict(pose='WRAPPED',face='shock') if wr else dict(pose='STOP2',face='shock',flip=15.875<=p<16.5)
    if p>=LP.END: LP.last(S,t); return
    LP.scene(S,t,t,cam=cam,tower_=st(T5-.5,16.9,LP.NT),frame=st(17.4,19.3,LP.NF),border=st(18.6,20.1,LP.NB),near=st(19.2,20.3),hits=((16.75,.5),),lift=lift,fool=f,trem=6,lens=16.7,extra=lambda L:snippets(S,t,15.,n=160,spread=1700,y0=-1250,y1=1350,sz=34,seed=3))
def TX(t): return keys(t,[(T5,30),(T6,30),(19.6,0,smooth)])
def draw(S,t): (alone if t<T1 else believes if t<T2 else snip_ if t<T4 else chains if t<T5 else page)(S,t)
