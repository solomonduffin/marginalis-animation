"""s31 THE PAPER DEVILS. 21.0 s. The comedy of the apprentice: hope, near pride, horror.
  6a 0      the light of the last scene tears open; 0.625 he throws his back against its edge, heels dug in; one toe fetches the Compass, 2.375 it is in his fist; 2.5 to 3.5 the golden circle, 3.5 to 4.125 he squeezes the legs together and the hole with them: SHUT
  6b 4.75   near: he believes it. 6.0 the gold line snaps, HIT
  6c 6.75   out of the enormous hole comes: one devil, not very big, busy. SNIP 8.5. Two halves of paper. 9.5 he is nearly proud
  6d 10.0   the halves twitch, rise, unfold: two (11.5), four, eight, hand in hand (12.5)
  6e 12.75  he does it again: SNIP to the left (13.0), SNIP to the right (14.0); 14.375 STOP; 14.625 the one with the wrong smile, late; 15.0 to 15.17 one pull back turns the floor of the tower into the tower on the page
  6f 15.75  they lift him, run with him, throw him; SNIP in the air 17.5 and 19.5, garlands along frame and border; 20.875 all stand still in one pose = the first picture of s32
Two sets: the floor of the tower (units: he is 650 high) and the whole page (lastpage.py, from 15.0 on)."""
import math
from kit import *
from kit.flow import *
from kit.page import thread
from kit import flow as FL, gags, chaosfool as CF, paperdevil as PD, tear as TR
import numpy as np, skia
import lastpage as LP
DUR=21.
T1,T2,T4,T5=4.75,6.75,12.75,15.; SHUT=4.125; SNAP=6.; SNIP=8.5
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
def foot(S,x,y,w=520,a=.75):
    """a soft shadow on the floor, flat ellipse, w wide"""
    if not hasattr(S,'_shad'):
        q=np.linspace(-1,1,128); r=np.hypot(*np.meshgrid(q,q)); b=np.zeros((128,128,4),np.uint8); b[...,3]=(255*np.clip(1-r,0,1)**.9).astype(np.uint8); S._shad=S.tex(b,key='s31shadow')
    S.sprite(S._shad,x,y,w=w,sy=.17,opacity=a)
def under(S,x,y,q=(-26,20),k=H/372.,a=.85):
    """contact shadows under his two feet, q = where they stand in his own units"""
    foot(S,x+30,y-14,.72*k*372*.9,.5)
    for f in q: foot(S,x+(f-10)*k,y-19,105*k/1.75*1.6,a)
FLAT=dict(tL=20,tR=20)          # soles on the floor
def edges(T,y0,y1):
    q=np.array([T.edge(f) for f in range(0,360,2)]); m=(q[:,1]>y0)&(q[:,1]<y1); l=q[m&(q[:,0]<T.x)][:,0]; r=q[m&(q[:,0]>=T.x)][:,0]; return (float(l.max()) if len(l) else T.x-90),(float(r.min()) if len(r) else T.x+90)
def snippets(S,t,t0,n=120,spread=1300,y0=-700,y1=700,sz=20,x=0.,seed=0):
    """it rains snippets of vellum"""
    p=step(t); i=np.arange(n); r=lambda k:np.array([rnd('sn',seed,k,int(j)) for j in i]); a=t0+r(1)*1.2; u=(p-a)*(.55+.4*r(2)); u=u%1.6; ok=p>a; X=x+(r(3)*2-1)*spread+60*np.sin(p*4+i); Y=y0+(y1-y0)*u/1.2; c=.75+.25*np.abs(np.sin(p*7+i)); s=sz*(.5+r(4)); col=np.stack([.90*c,.82*c,.66*c,np.where(ok&(u<1.2),1.,0.)],1); S.points(np.stack([X,Y],1),np.stack([s,s*(.35+.6*np.abs(np.sin(p*9+i*2)))],1),col,rot=p*200+i*40,img=S._snip)
def snipimg(S):
    if not hasattr(S,'_snip'):
        a=np.zeros((64,64,4),np.uint8); im=skia.Surface(a); c=im.getCanvas(); q=skia.Path(); q.moveTo(6,10); q.lineTo(58,4); q.lineTo(50,40); q.lineTo(24,60); q.close(); c.drawPath(q,skia.Paint(AntiAlias=True,Color=skia.ColorWHITE)); S._snip=S.tex(a,key='s31snip')
# ------------------------------------------------ 6a
def two(S,A,B_,L,side=(1,0)):
    """the Compass with its two points on A and B_: where its hinge is (on the side to which side=(x,y) looks), direction and opening for CF._shears"""
    A,B_=np.array(A,float),np.array(B_,float); m=(A+B_)/2; d=B_-A; q=float(np.hypot(*d)); n=np.array([-d[1],d[0]])/max(q,1e-6) if q>8 else np.array(side,float); n=n if n@np.array(side,float)>=0 else -n
    h=m+n*math.sqrt(max(L*L-q*q/4,1.)); v=(A-h)/max(np.hypot(*(A-h)),1e-6)+(B_-h)/max(np.hypot(*(B_-h)),1e-6); return tuple(h),math.degrees(math.atan2(v[1],v[0]))+90,2*math.degrees(math.asin(min(1,q/2/L)))
VEL=(.80,.62,.48)          # the light on the skin when it is shut
STANDS=dict(lean=6,LH='fist',zL=1.6,hL=(-66,-190),aL=0.,hR=(92,-206),aR=40,tL=20,tR=20)
def grip(S,side='L',dr=-174.,op=14.,H_=H,k=.8,dx=0.): return lambda g:CF._shears(S,(g[side][0]-4+dx,g[side][1]-6),dr,op,215*H_/372.*k)          # the Compass hangs from his fist: its knob is in it
def leg3(S,h_,A,B_,s0=.124):
    """the Compass seen from in front while it turns: it stands off the page towards us, its knob h_ in his fist, one point on A, the other on B_. Each leg is foreshortened by itself"""
    ax=np.array([871.,52.]); m=None; h_=np.array(h_,float); da,db=np.array(A,float)-h_,np.array(B_,float)-h_; side=1. if da[0]*db[1]-da[1]*db[0]<0 else -1.
    for n,pv,tip,d,sg in(('legA',(871.,52.),(16.,2575.),da,side),('legB',(78.,-52.),(933.,2471.),db,side)):
        a0=np.array(tip)-np.array(pv); l0=np.hypot(*a0); u0=a0/l0; n0=np.array([-u0[1],u0[0]]); l=max(np.hypot(*d),1.); u=d/l; n1=np.array([-u[1],u[0]])*sg; M=np.eye(3); M[:2,:2]=np.outer(u,u0)*l/l0+np.outer(n1,n0)*s0; M[:2,2]=h_-M[:2,:2]@np.array(pv); S.sprite_m(f'assets/cut/fool/compass/{n}.png',M,shadow=.4,shadow_off=(4,7),shadow_blur=7,glint=.6,emit=.12,edge=.6)
    S.sprite('assets/cut/fool/compass/joint.png',*h_,scale=s0,anchor=(.51,.47),glint=.6,emit=.12,edge=.6)
BACKS=dict(pose='LOOK',lean=30,head=-22,hx=34,hy=52,fL=(-92,0),fR=(-44,4),hL=(8,-122),hR=(116,-150),aL=None,aR=None,zL=1.4,zR=1.6,LH='back',RH='back',sk=-20,ls=.86,fw=.14,c1=6,cl=.8,tL=0,tR=0)          # his back against the edge (drawn with flip: he looks to the right), both heels dug in
def alone(S,t):
    """0.125 to 0.5 the hole tears open; 0.625 he throws himself against its edge with his back, heels in the floor, it gives in two jerks; 1.375 with his back still against it one toe reaches for the Compass (1.5), draws it near, 2.0 kicks it up, 2.375 caught; 2.5 to 3.5 the circle, his fist on the knob all the way round; 3.5 to 4.125 he squeezes its legs together and with them the hole"""
    p=step(t); S.camera(keys(t,[(0,0),(1.4,70),(2.4,70),(3.,40),(T1,40)]),keys(t,[(0,-60),(1.2,-40)]),0,keys(t,[(0,1.),(1.,1.02),(T1,1.14)]))
    op=pick(p,[(0,.05),(.125,.09),(.25,.22),(.375,.62),(.5,1.)]); fl=pick(p,[(0,.8),(.25,1.)])
    sh=pick(p,[(0,0.),(.75,.16),(.875,.13),(1.,.38),(1.125,.35),(1.25,.62),(3.5,.62),(3.625,.69),(3.75,.78),(3.875,.87),(4.,.95),(4.125,1.)]); ring=clamp((p-2.5)) if p>=2.5 else 0.; u_=clamp((sh-.62)/.38); lit=op*(1-sh)**.7
    floor(S,.70*lit+(.36 if p>=SHUT else .2*ring),at=(HX,-120),base=.045*clamp(p/.375),cold=1-.9*(p>=SHUT))
    if ring>0: skin(S,p,.30*ring+.70*u_)
    T=TR.tear(S,HX,HY,HR,t,open=max(op,.001),shut=sh,ring=ring,snap=0.,ringhot=.8 if 0<ring<1 else .35 if ring>0 else 0.,ringw=.95,amb=tuple(lerp(a,b,u_) for a,b in zip((.30,.24,.26),VEL)),glow=1.,reach=1.5,spill=fl)
    star(S,t)
    if p<.375: return post(S)
    l,r=edges(T,-60,130); k=H/372.; hold=None; look=None; flip=False; q={}; XB=310.; CX_=XB+206.; i8=lambda t0,L:L[min(max(int((p-t0)*8+.01),0),len(L)-1)]
    if p<.625: pose='LOOK'; x=330; look='left'; under(S,x,GY,(-26,24)); q=dict(lean=16,hL=(-92,-226))
    elif p<1.5: pose=BACKS; flip=True; j=p in(.75,1.,1.25); x=r+(150 if j else 158); q=dict(lean=34 if j else 26,hy=58 if j else 46); under(S,x-70*k*-1,GY,(-20,22))
    elif p<2.:          # with his back still against the hole: one toe on the Compass, he draws it near
        u=i8(1.5,(0.,0.,.45,1.)); pose='TOE'; flip=True; x=r+118; q={**CF.toe_pull(u),'hR':(80,-226),'aR':None,'hL':(30,-150),'aL':None,'head':-14}; under(S,x,GY,(-34,)); look='down'
    elif p<2.5:          # up it goes, and into his fist
        pose='TOE'; flip=True; x=r+118; i=int((p-2.)*8+.01); q=dict(CF.toe_pull(1.),fL=((-84,-34),(-92,-92),(-60,-26),(-40,0))[i],tL=(-30,-10,10,10)[i],lean=(22,24,12,6)[i],hy=(20,16,10,8)[i],hL=((-60,-190),(-86,-262),(-104,-300),(-100,-262))[i],aL=0. if i>1 else None,LH='back' if i<2 else 'fist',zL=1.6,hR=(80,-200),aR=None,head=6); look='down' if i==0 else 'up' if i==1 else None; under(S,x,GY,(-34,))
        if i>=2: hold=lambda f:CF._shears(S,(f['L'][0]+4,f['L'][1]-6),(20,6)[i-2],34.,215*k)
    elif p<3.5:
        a=math.radians(-90+360*ring); A=np.array(T.pt(0,0)); B_=np.array(T.pt(TR.RING*math.cos(a),TR.RING*math.sin(a))); h_=A+.4*(B_-A)+np.array([100,-60]); x=h_[0]+i8(2.5,(150,165,168,165,165,172,186,170)); pose='STAND'; look='left'; d=np.hypot(*((B_-A)/np.array([235,372])))
        q=dict(LH='fist',zL=1.6,hL=((h_[0]-x)/k,(h_[1]-GY)/k),aL=0.,lean=i8(2.5,(2,-2,-8,-16,-20,-18,-12,-4)),hy=i8(2.5,(4,8,16,30,34,24,12,4)),head=6,hR=(84,-176),fL=(-44,1),fR=(38,4),**FLAT); hold=lambda f:leg3(S,h_,A,B_); under(S,x,GY,(-40,34))
    elif p<4.25:          # its legs close, and with them the hole: he squeezes with his whole weight
        h_,dr,o_=two(S,T.pt(-1.12,.45),T.pt(1.12,.45),330.,(0,-1)); x=pick(p,[(3.5,225),(3.625,205),(3.75,190),(3.875,176),(4.,162),(4.125,150)]); pose='STAND'; look='left'
        q=dict(LH='fist',zL=1.6,hL=((h_[0]-x)/k,(h_[1]-GY)/k),aL=0.,lean=i8(3.5,(4,-6,-12,-16,-18,-10)),hy=i8(3.5,(4,10,18,26,30,16)),head=6,hR=(80,-168),fL=(-44,1),fR=(40,4),**FLAT); hold=lambda f:CF._shears(S,h_,dr,max(o_,3.),320.); under(S,x,GY,(-40,34))
    else: x=150; pose='STAND'; q=STANDS; hold=grip(S); under(S,x,GY,(-30,28))
    if p<2.: S.points([(CX_-20,GY+26)],[[420,90]],(.42,.30,.12,.5),blend='add'); CF._shears(S,((x+206+4 if p>=1.625 else CX_) if p<1.75 else x-q['fL'][0]*k+8,GY+(16 if p<1.5 else 10)),98,34.,150*k)          # it lies in a glimmer of its own
    with CF.lit_by(S,T,.9 if p<SHUT else .4,amb=(.95,.86,.90) if p<SHUT else (1.02,.84,.62),dark=.22):
        CF.fool(S,x,GY,H,t,pose,[(0,'shock'),(.625,'concentrate'),(4.25,'worry')],q=q,flip=flip,hold=hold,wind=.3,look=look)
    if 2.<=p<2.25: i=int((p-2.)*8+.01); CF._shears(S,((x+(84+16)*k,GY-70),(x+176*k,GY-430))[i],(70,-60)[i],34.,200*k)
    if 0<ring and p<SHUT: a=math.radians(-90+360*ring); S.points([T.pt(TR.RING*math.cos(a),TR.RING*math.sin(a))],64,(3.,2.2,.8,.9),blend='add')
    post(S)
def post(S,**k): S.post.update(**{**dict(vig=.45,vcol=(.05,.02,.05),bloom=.5,paper=.32,contrast=1.06,sat=1.06),**k})
# ------------------------------------------------ 6b
PALMS=((-58,-250,122,-14,5.),(50,-190,112,10,5.125),(-62,-90,116,-22,5.25),(4,-330,100,4,5.25),(62,-40,120,16,5.375),(-56,50,118,-10,5.5),(14,60,104,6,5.5),(58,140,112,18,5.625),(-46,190,108,-12,5.625))
def skin(S,p,k=1.):
    """the hole is a hole in a PAGE: its painted wall stands behind him in a pool of his own light, k = how much of it one sees. It is painted before the tear, and the tear pulls it together: a mended page with a seam. From 5.25 light comes through"""
    g=clamp((p-4.875)/.9)*k*(p<SNAP); c=S.project(HX,HY,0); z=S.cam[3]; w=300/370.*3300
    with S.group(keep=True) as G_: S.sprite('assets/plates/s26/page.jpg',HX,HY-80*300/370.,w=w,sat=.85)
    S.shader("""uniform sampler2D g; uniform vec2 c; uniform vec4 q; vec4 image(vec2 p){ vec2 u=vec2(p.x*540.-c.x,-p.y*540.-c.y)/q.x; vec3 k=texture(g,vec2(p.x*R.y/R.x,p.y)*.5+.5).rgb; float d=length(u*vec2(.92,1.)); float s=length(u)-372.;
      float n=fbm(u*.012); vec3 vel=vec3(.80,.62,.44)*(.72+.5*n); float ins=smoothstep(4.,-4.,s)*(1.-q.w); k=mix(k,vel,.62*ins); k*=vec3(1.02,.80,.58);
      float wall=(1.-smoothstep(330.,840.,d))*(1.-smoothstep(275.,345.,u.y)); float a=max(ins,wall); k*=mix(.75,1.,ins)*(.5+.5*smoothstep(840.,250.,d));
      float l=q.y*smoothstep(1.,.1,length(u)/372.)*(.45+.9*n); vec3 v=mix(vec3(.55,.20,1.1),vec3(1.1,.34,1.05),smoothstep(-250.,250.,u.y)); k=k*(1.+.5*l)+v*l*.8; a*=q.z; return vec4(k*a,a); }""",dict(g=G_['tex'],c=(float(c[0]),float(c[1])),q=(z,g,k,float(p>=SNAP))))
def behindskin(S,p):
    """after the tear: flat hands, very many, quite still, pressed against the thin skin from behind"""
    if p<5.: return
    def f(o):
        for i,(hx,hy,hh,hr,ta) in enumerate(PALMS):
            if p>=ta: S.sprite('assets/cut/chaosfool/palm.png',HX+hx,HY+hy+30,h=hh,rot=hr,flip=i%2==1,opacity=o*(.55 if p<ta+.125 else 1.),flat=1.,flatcol=(.10,.03,.16),shadow=0)
    TR.bulge(S,lambda:f(1.),amount=.62,height=.55,thin=.9,hatch=.4,wrinkle=.5); f(.34)
def star(S,t):
    """far in the black one on a ladder hangs a single star back up, and moves it by a thumb's width (it falls in s32)"""
    p=step(t)
    if p<1.: return
    x,y=790.,-250.; o=.5*clamp((p-1)*2)
    def lad(c):
        P=lambda w,a:skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.52*a,.36*a,.24*a,1),StrokeWidth=w,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap)
        for i in range(12):
            y0=-190+i*32; a=max(0.,1-i/11.5); [c.drawLine(sx*(16+i*.9),y0,sx*(16.9+i*.9),y0+32,P(6,a)) for sx in(-1,1)]; c.drawLine(-16-i*.9,y0+14,16+i*.9,y0+14,P(5,a*1.1))
    S.draw2d(lad,key='s31ladder',w=80,h=420,x=x+16,y=y+20,rot=7,opacity=o); one(S,t,'fish_ladder',x,y,150,face=1,gait='still',light=night(key=(.7,.6,.45)),opacity=o); dx=pick(p,[(0,0),(3.75,10)]); L=52
    def fn(c):
        q=skia.Path()
        for i in range(12): r=26 if i%2==0 else 10; a=math.radians(30*i-90); (q.moveTo if i==0 else q.lineTo)(r*math.cos(a),r*math.sin(a))
        q.close(); c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.98,.86,.52,1))); c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.25,.12,.05,1),Style=skia.Paint.kStroke_Style,StrokeWidth=2))
    S.draw2d(fn,key='s31star',w=64,h=64,x=x+46+dx,y=y-176,rot=6*math.sin(p*5)*(p<1.6),opacity=min(1,o*1.5))
def sparks(S,T,p):
    """the golden line gives way beside his ear, before anything else: sparks fly where it breaks"""
    if p<SNAP-.25: return
    i=np.arange(26); a=np.array([rnd('sp',0,int(j)) for j in i])*2*np.pi; v=70+230*np.array([rnd('sp',1,int(j)) for j in i]); u=p-SNAP+.31
    for f in(-58,-128): x,y=T.pt(TR.RING*math.cos(math.radians(f)),TR.RING*math.sin(math.radians(f))); S.points(np.stack([x+np.cos(a)*v*u,y+np.sin(a)*v*u+260*u*u],1),np.full(len(i),7.),(3.,2.1,.7,1.),blend='add')
def believes(S,t):
    p=step(t); u=p-SNAP; J=SNAP+.375; z=keys(t,[(T1,1.80),(SNAP,1.88),(J,1.80),(J+.2,1.12,ease_out),(T2,1.05)]); S.camera(keys(t,[(T1,60),(J,60),(J+.2,90,ease_out)]),keys(t,[(T1,-178),(J,-186),(J+.2,-60,ease_out)]),0,z,keys(t,[(T1,0),(SNAP,0),(SNAP+.15,-3),(T2,1.5)])); shake(S,t,[(SNAP,1.)],trem=6 if u>=0 else 0)
    if u>=0: hellback(S,.6*clamp(u*2),t)
    lit=clamp(u*4) if u>=0 else 0.; floor(S,.36+.6*lit,at=(HX,-120),base=.035,cold=lit)
    skin(S,p,pick(u,[(-9,1.),(.25,.9),(.375,.7),(.5,.45),(.625,.2)]))          # the painted wall stays while it bursts and only then sinks into the dark
    if u<0: T=TR.tear(S,HX,HY,HR,t,shut=1.,ring=1.,snap=0. if u<-.25 else .5 if u<-.125 else .9,ringhot=.35 if u<-.25 else 1.,ringw=.62 if u<-.25 else .9,amb=VEL); behindskin(S,p); S.shader('uniform float k; vec4 image(vec2 p){ float x=p.x*540.+960.; return vec4(vec3(smoothstep(300.,620.,x)*(1.-smoothstep(1420.,1840.,x))),1.); }',dict(k=1.),blend='mul'); sparks(S,T,p)
    else: T=TR.tear(S,HX,HY,HR,t,shut=pick(u,[(0,.62),(.125,.22),(.25,0.)]),grow=pick(u,[(0,0.),(.25,.25),(.375,.62),(.5,.95),(.625,1.12),(.75,1.)]),ring=0.,amb=(.7,.56,.52),white=.05)
    if 0<=u<.5: S.shader('uniform float k; vec4 image(vec2 p){ float x=p.x*540.+960.; return vec4(vec3(mix(1.,smoothstep(20.,260.,x)*(1.-smoothstep(1700.,1900.,x)),k)),1.); }',dict(k=float(clamp(2-4*u))),blend='mul')          # the streaks at the rim of the pulled page stay in the dark
    st=dict(STANDS,pose='STAND'); up={**CF.P['STOP2'],**FLAT,'hL':(-96,-292),'hR':(92,-300)}
    under(S,150,GY)
    with CF.lit_by(S,T,.4 if u<0 else 1.,amb=(1.06,.90,.70) if u<0 else (1.08,1.04,1.05),dark=.22):
        CF.fool(S,150,GY,H,t,[(0,st),(SNAP,up,2),(J,dict(pose='HEAD',**FLAT),2)] if u>=0 else st,'shock' if u>=0 else 'happy',hold=grip(S) if u<0 else None,wind=.2 if u<0 else 1.)
    if u>=0: i=min(int(u*8+.01),5); CF._shears(S,((40,-60),(-10,60),(60,230),(250,GY-30),(330,GY+30),(330,GY+16))[i],(-120,-40,40,-60,-104,-98)[i],30.,215)          # it flies out of his hand and falls
    k=H/372.; cuff=(150+92*k,GY-206*k)
    if u<0:
        S.sprite('assets/cut/s10/tower_back.png',440,16,w=300,crop=(0,.02,.20,.26),anchor=(.5,.0),bright=.55,tint=(1.1,.9,.7)); jerk=(p*2)%1<.25; gags.knitter(S,446,26,205,t,'pull',rows=5+int((p-T1)*12),to=cuff,flip=True,bright=1.12,tint=(1.1,.94,.80))
        n_=(446-60,26-118); thread(S,[(cuff[0]-26,cuff[1]+(-4 if jerk else 6)),(cuff[0]+34,cuff[1]+(4 if jerk else 34)),((cuff[0]+n_[0])/2+14,cuff[1]+(-6 if jerk else 46)),n_],width=9,shadow=.4,fray=False,tint=(1.25,1.1,1.1))          # out of his sleeve and into the knitting: thick enough to be seen
    elif u<.75: gags.knitter(S,470+950*u,-40-560*u+900*u*u,205,t,'fly',rows=17,flip=True,rot=int(u*8)*38,bright=1.15,tint=(1.1,.94,.86))          # the blast takes him along, knitting
    if u>=0:
        for i in range(46):
            a=.30+rnd('sh',i)*4.6; v=700+3000*rnd('v',i); j=int(rnd('k',i)*38); w_=.06+u; rr=90+v*w_; sz_=(34+150*rnd('z',i)**2.2)*(1+1.6*u); S.sprite(f'assets/cut/s26/s{"hb"[i%2]}_{j:02d}.png',HX+rr*math.cos(a),HY+rr*math.sin(a)*.8+420*w_*w_,h=sz_,sy=.25+.75*abs(math.sin(p*13+i*2.1)),rot=360*(rnd('q',i)+w_*(rnd('r',i)-.5)*7),shadow=.5,tint=(.85,.72,.68))
    post(S)          # no pulse of light here: together with the jerk of the camera it made four light-dark changes in a second (limit 2)
# ------------------------------------------------ 6c, 6d
X0=640.; FX=X0+.31*H; HD=370.; FY0=GY-4
SOL=dict(tint=LP.GREEN,bright=1.0,shadow=.7,shadow_off=(8,11)); BARE=dict(tint=(1.10,1.04,.90),shadow=.7,shadow_off=(6,9))
STOOP=dict(pose='SNIPDOWN',lean=-46,hy=62,hx=-34,head=18,ls=.80,fL=(-62,0),fR=(40,4),aL=None,aR=None,eL=-1.,eR=-1.,tL=20,tR=20); STOOP.pop('hinge',None)
def halves(S,u):
    """the two halves from the cut to the moment they stand up again (u = seconds since the snip, up to 2.625). They stand apart, green, each with half a grin, for half a second; then each topples to its own side like a felled tree, turns over once in the air (bare paper) and lies there with its face up. 10.25 the left one kicks, then the right one, then both, and up they come"""
    V_=PD._load(S); h=HD; s=h/V_.H; w=PD.halfwidth(h); up=V_.foot*s; dn=(V_.h-V_.foot)*s; Z=[]; i=min(int(u*8+.01),20); c=lambda *v:v[i]
    # pose:   0   1   2   3   4   5 | 6   7   8   9  10  11 |12  13  14  15 |16  17  18  19  20
    gap =c( 0, 18, 44, 58, 58, 58, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 60, 66, 76, 84, 87)
    rl  =c( 0,  4,  9, 12,  8, 11, 34, 72, 84, 78, 82, 82, 82, 82, 82, 82, 76, 52, 22,  6,  0)
    turn=c( 0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0)
    flat=c( 1,  1,  1,  1,  1,  1, .95,.9,.98,.92,.98,.98,.98,.98,.98,.98,.98, .98, 1,  1,  1)
    dy  =c( 0,  0,  0,  0,  0,  0, 14, 50, 88, 82, 88, 88, 88, 88, 88, 88, 74, 40, 16,  0,  0)
    FA=PD._face('busy' if u<1.5 else 'glee',0,None)
    for sd in(-1,1):
        late=1 if sd>0 and 6<=i<=8 else 0; kick=(i==12 or i==14) if sd<0 else (i==13 or i==14); hop=-26 if kick else 0; r_=(rl-(14 if kick else 0))*sd; be=-(46 if kick else 0)
        P=np.array([[[-w if sd<0 else 0,-up,0],[0 if sd<0 else w,-up,0]],[[-w if sd<0 else 0,dn,0],[0 if sd<0 else w,dn,0]]],float); P=PD._curl(P,be,9); uv=(.5-V_.half,.5) if sd<0 else (.5,.5+V_.half)
        P=(P-np.array([sd*w/2,0,0]))@PD._rot(0,turn,0).T+np.array([sd*w/2,0,0]); P=P@PD._rot(0,0,r_).T*np.array([1,flat,1]); x=X0+sd*gap; foot(S,x+sd*(190*min(1,rl/90)),GY+4+dy*1.35,(190 if rl<30 else 470),.8)
        Z.append((PD._proj(P,(x,GY+dy+hop),0.),*uv,PD.POSES.index('still' if i<17 else 'stand'),FA))
    LP.solid(S,lambda **l:PD._draw(S,Z,**{**SOL,**l}),3.)
def opens(S,sd,c,x,**l):
    """one half gets its other half back: it was folded behind and swings out, painted side to us. c 0..1 how far; x = its crease"""
    V_=PD._load(S); w=PD.halfwidth(HD); cs=math.cos(math.radians(13)); a,b=(cs,c*cs) if sd<0 else (c*cs,cs); z=w*math.sqrt(max(0.,1-c*c))*.8; K=np.array([[-w*a,0,w*.11 if sd<0 else z],[0,0,-w*.11],[w*b,0,z if sd<0 else w*.11]])
    Q=PD._strip(K,np.repeat(np.array([[0,-1.,0]]),3,0),V_,HD,1,['stand'],[PD._face('glee',0,None)]); PD._draw(S,[(PD._proj(P,(x,GY),0.),*q) for P,*q in Q],**l)
def snip_(S,t):
    p=step(t); u=p-SNIP
    S.camera(keys(t,[(T2,700),(8.75,700),(9.5,800,smooth),(10.2,800),(10.75,740,smooth),(11.5,740),(12.1,560,smooth)]),keys(t,[(T2,-40),(8.75,-40),(9.5,58,smooth),(10.2,58),(10.75,40,smooth),(11.5,40),(12.1,-10,smooth)]),0,keys(t,[(T2,1.),(8.75,1.),(9.5,1.17,smooth),(10.2,1.17),(10.75,1.10,smooth),(11.5,1.12),(12.1,.88,smooth)]),0); shake(S,t,trem=2 if t<SNIP-.5 else 0)
    hellback(S,.55,t); LA=night(key=(.80,.58,.46),amb=(.30,.25,.33),torch=.5,unify=.12); f=-1 if p<SNIP+.125 else 1 if p<SNIP+.75 else -1
    far(S,(t if p<7.25 else 7.25+.2*(min(t,9.4)-7.25)+.3*max(0.,t-10.12)),S.aud,[(-1700,-30),(-600,-70),(600,-60),(1500,-90),(2600,-30)],n=150,h=(80,112),rows=2,depth=74,z=1300,light=LA,face=f,torches=.02,lances=.10)
    floor(S,.85,at=(150,-150),base=.16,cold=.8)
    def climbs():          # still behind the torn lip: he comes up out of the light, his feet hidden by it
        if p<7.125: i=int((p-T2)*8+.01); LP.solid(S,lambda **l:PD.devil(S,(335,395,447)[i],(425,390,364)[i],(230,285,325)[i],t,act='walk',face='busy',rate=1.6,**{**SOL,**l}),2.4)
    T=TR.tear(S,HX,HY,HR,t,grow=1.,ring=0.,amb=(.62,.50,.48),between=climbs)
    bk=pick(p,[(0,0),(10.125,0),(10.875,45),(11.,105),(11.125,150),(11.75,200),(12.125,260),(12.25,300)]); fy=FY0+pick(p,[(0,0),(10.875,20),(11.,48),(11.125,60)]); fx=FX+bk
    def him():
        prd=9.5<=p<10.125
        under(S,fx,fy,(-26,24) if p<7. or p>=10.125 else (-40,40) if prd else (-58,50))
        SD=dict(pose='SNIPDOWN',fL=(-60,0),fR=(52,2),tL=20,tR=20); DOWN=dict(pose='LOOK',LH='palm',zL=2.4,hL=(-108,-216),aL=-18,eL=1.,RH='fist',zR=1.6,hR=(70,-176),aR=0.,fL=(-34,1),fR=(34,4),**FLAT); one_=dict(pose='HEAD',hL=(-66,-176),LH='fist',zL=1.6,eL=None or -1.,aL=None,**FLAT)          # one hand to his head, the Compass stays in the other
        PROUD=dict(pose='STAND',lean=13,head=9,hy=4,hx=6,LH='fist',zL=1.6,hL=(-86,-196),aL=0.,RH='fist',zR=1.7,hR=(47,-168),aR=None,fL=(-40,7),fR=(38,10),sk=6,fw=.12,crest=14,**FLAT)          # nearly proud: he straightens up, chest out, the Compass planted like a staff, a fist on his hip
        cl=grip(S,'L',-180.,18.) if prd else None if p<10.125 else grip(S,'R',-184.) if p<12.25 else grip(S,'L',-172.,16.)
        with CF.lit_by(S,T,.9,amb=(1.16,1.10,1.10) if prd else (1.10,1.07,1.08),dark=.22):
            CF.fool(S,fx,fy,H,t,[(0,dict(pose='HEAD',**FLAT)),(7.,dict(STOOP,hinge=(-118,-100),dir=-104.),1),(7.375,SD,3),(9.5,PROUD,1),(10.125,DOWN,1),(12.25,one_,2)],[(0,'shock'),(7.,'concentrate'),(SNIP+.625,'happy'),(10.125,'worry'),(11.25,'shock')],shears=(CF.cut(t-SNIP) if p>=7.375 else .12) if 7.<=p<9.5 else None,look='down' if 9.<p<9.5 or 10.125<=p<11.25 else None,hold=cl,wind=0. if prd else .35,shake=.15 if prd else 1.)
    if p<7.: CF._shears(S,(FX-215,GY+4),-98,30.,215)
    if p<10.875: him()
    # the one with the broom: he sweeps towards a snippet, it creeps away from under his broom, he looks at the broom
    bx=1330-50*(p-6.75) if p<SNIP else 1243 if p<10.125 else max(1175,1243-110*(p-10.125)) if p<10.75 else min(1660,1175+520*(p-10.75))
    foot(S,bx,GY+46,150); gags.broom(S,bx,GY+44,175,t,'sweep' if p<SNIP or p>=10.75 else 'look' if p>=10.125 else 'wait',flip=p<10.75,bright=.82)
    if p<7.125: pass
    elif p<SNIP:          # over the torn lip, one hop down onto the floor, and on to work
        i=int((p-7.)*8+.01); x,y,h=((0,0,HD),(512,GY-46,345),(565,GY+4,HD),(565,GY+4,HD),(584,GY+3,HD),(604,GY+2,HD),(624,GY,HD),(X0,GY,HD))[min(i,7)]; air=i==1
        foot(S,x+(6 if not air else 40),GY+4,210 if not air else 150,.85 if not air else .5); LP.solid(S,lambda **l:PD.devil(S,x,y,h,t,act='still' if i>=7 or i==2 else 'stand' if air else 'walk',face='busy',rate=1.6,rot=-8 if air else 5 if i==2 else 0,**{**SOL,**l}),3.)
    elif u<2.625: halves(S,u)
    elif p<11.625:          # each gets its other half back: it swings out like a page
        c=(.28,.62,.90,1.)[min(int((u-2.625)*8+.01),3)]; w=PD.halfwidth(HD)
        for sd in(-1,1): x=X0+sd*(w*.5+w*.487*c); foot(S,x,GY+4,190,.8); LP.solid(S,lambda **l:opens(S,sd,c,x,**{**SOL,**l}),3.)
    else:          # two, four, eight: every new one unfolds before our eyes; the last at the right keeps his place, so the row grows away from him
        o=pick(p,[(11.625,2.5),(11.75,3.2),(11.875,4.),(12.,4.),(12.125,5.),(12.25,6.2),(12.375,7.2),(12.5,8.)]); hw=PD.halfwidth(HD)*.974; xm=X0+hw*2-o*hw; pt=[(x,GY-46*((x-250)/800)**2) for x in np.linspace(-1100,1100,45)]
        n=int(o); [foot(S,xm+(i-(n-1)/2)*2*hw,GY+4-46*((xm+(i-(n-1)/2)*2*hw-250)/800)**2,190,.8) for i in range(n)]
        LP.solid(S,lambda **l:PD.chain(S,pt,8,HD,t,open=o,side='both',anchor=(xm+1100)/2200.,act='stand' if p<12.5 else 'march',face='glee',pad=0,**{**SOL,**l}),3.)
    if p>=10.875: him()          # he steps back, but he stands in front of them
    # snippets fall from the shears and lie still; when the halves twitch, each creeps back to the half it came from
    if 0<=u and p<11.:
        snipimg(S)
        for i in range(12):
            sd=-1 if i%2 else 1; r=lambda k:rnd('cr',i,k); v=clamp(u/.5); lx=X0+sd*(70+(330 if sd>0 else 210)*r(1)); ly=GY+104+60*r(2)
            if i==0: lx,ly=1128.,GY+48
            bk_=clamp((p-10.-.25*r(3))/.7); x=lerp(X0,lx,v); y=lerp(GY-HD*.5,ly,v*v)-120*math.sin(math.pi*v)*r(4); x,y=lerp(x,X0+sd*60,bk_),lerp(y,GY+60,bk_)
            S.sprite(S._snip,x,y,h=20+16*r(5),rot=360*r(6)+(p*500*(v<1))+(25*math.sin(p*25) if 0<bk_<1 else 0),sy=.6,tint=(.86,.80,.62),shadow=.6,shadow_off=(2,4),shadow_blur=4)
    if 0<=u<.25: S.points([(X0,GY-HD*.52)],[[30 if u<.125 else 18,HD*1.35]],(3.4,3.0,1.8,1.))
    post(S)
# ------------------------------------------------ 6e, first half: the same snip twice more, and out of each cut devil runs a chain
SN=(13.,14.); MX,MY,MH=0.,600.,640.; CX=.31*MH; DH=372.
def GP(*q):          # points as seen on the stage + depth -> path of PD.chain (z<0: nearer and larger, factor 1/(1+z/2600))
    return [(x*(1+z/2600.),y*(1+z/2600.),z) for x,y,z in q]
LEFT=GP((-1900,1230,-1150),(-1150,930,-900),(-640,720,-450),(-CX+82,MY+6,0)); RIGHT=GP((CX-82,MY+6,0),(640,720,-450),(1150,930,-900),(1900,1230,-1150))
def camC(t):
    """from 14.25 on one long pull back, through the change to the page: at 15.5 we see where he stands"""
    return keys(t,[(T4,-110),(13.4,-125),(13.85,30,smooth),(14.4,40,smooth),(15.,0,smooth)]),keys(t,[(T4,262),(13.4,268),(13.85,290,smooth),(14.25,300),(15.,430,smooth),(15.5,420,smooth)]),0,keys(t,[(T4,1.14),(13.4,1.17),(13.85,1.02,smooth),(14.25,1.0),(15.5,.72,smooth)]),keys(t,[(T4,-2),(13.6,-2),(14.2,2,smooth),(T5,5,smooth)])
def chains(S,t):
    p=step(t); S.camera(*camC(t)); shake(S,t,[(s,.4) for s in SN],trem=4)
    hellback(S,.6,t); L=LP.hell(at=(HX,HY),nr=(420,1100,.45)); floor(S,.95,at=(0,-150),base=.34,cold=.8)
    T=TR.tear(S,HX,HY,HR,t,grow=1.,ring=0.,amb=(.66,.54,.52))
    for j,(c,pts) in enumerate(((S.crew[0],((0,-60,50,30),(-430,-300,150,170),(-1300,-330,340,480))),(S.crew[1],((0,-60,50,30),(440,-300,150,170),(1300,-340,340,480))),(S.crew[2],((0,-60,50,30),(-560,60,120,150),(-1450,150,240,340))),(S.crew[3],((0,-60,50,30),(560,60,120,150),(1450,140,240,340))))): stream(S,t,c,pts,rate=(10,10,0.01,.01)[j],speed=3.2,air=True,light=L,seed=j+4,part=[(0,20,300)],shadow=.5)
    # the rows behind him: the eight of before; from 14.5 rank behind rank, unfolding from the middle to both sides
    w=lambda h:2*PD.halfwidth(h)*.974; kw=dict(face='glee',side='both',anchor=.5,pad=0)
    def lit_(k,amb,rim=4.,dark=.3): return CF.lit_by(S,T,k,amb=amb,rim=rim,dark=dark)          # the rows get their light from the hole behind them: edges bright, bodies in shadow, cool and dark at the back
    for y,h,n,t0,br,am,wd in((452,262,18,14.375,.9,(.50,.60,1.0),1.6),(552,322,8,0.,.95,(.80,.90,1.04),2.4)):
        if p<t0: continue
        m=n if t0==0 else min(n,pick(p-t0,[(0,n//2-(n//2)%2),(.125,n-2),(.25,n)])); [foot(S,(a-(m-1)/2)*w(h),y+2,h*.5,.7) for a in range(m) if t0==0]
        with lit_(.9,am,4.,.30): LP.solid(S,lambda **l:PD.chain(S,[(x,y-40*(x/1000)**2) for x in np.linspace(-1500,1500,41)],n,h,t,open=m,act='march',**{**SOL,'bright':br,**l},**kw),wd)
    def run(sd,s0,wrong=None):
        """from the cut on: two, three, four ... they push each other out of the cut towards us, he keeps the last one between his shears"""
        P=LEFT if sd<0 else RIGHT; x=sd*CX
        if p<s0+.125:
            if p<s0-.5: return
            a=clamp((p-s0+.5)/.25); q=x+sd*260*(1-a); foot(S,q,MY+8,200,.8); LP.solid(S,lambda **l:PD.devil(S,q,MY+4,DH,t,act='walk' if a<1 else 'still',face='busy' if a<1 else 'glee',flip=sd>0,**{**SOL,'bright':1.08,**l}),4.)
            if p>=s0: S.points([(x,MY-DH*.5)],[[36,DH*1.5]],(3.6,3.1,1.8,1.))
            return
        if p<s0+.25:          # the two of them, a gap of light between
            for e in(-1,1): foot(S,x+e*92,MY+8,190,.8); LP.solid(S,lambda **l:PD.devil(S,x+e*92,MY+4,DH,t,act='stand',face='glee',turn=e*34,rot=e*7,**{**SOL,'bright':1.1,**l}),4.)
            S.points([(x,MY-DH*.5)],[[20,DH*1.3]],(2.4,2.0,1.2,.8)); return
        o=pick(p-s0,[(.25,3),(.375,4),(.5,5),(.625,7),(.75,8),(.875,9)]); W=o*w(DH); g=PD._Path(P)
        for a in range(o): c=(g.L-W+(a+.5)*w(DH)) if sd<0 else (a+.5)*w(DH); q=g.at(np.array([c]))[0]; m=1/(1+q[2]/2600.); foot(S,q[0]*m,q[1]*m+6,200*m,.75)
        new=clamp(1-(p-s0-.25)/.625)          # fresh from the cut they shine; then the shadow takes them
        with lit_(.9,tuple(lerp(a,b,new) for a,b in zip((1.18,1.18,1.04),(1.34,1.30,1.12))),4.,.12): LP.solid(S,lambda **l:PD.chain(S,g,o,DH,t,act='march',face='glee',anchor=0.,shift=g.L-W if sd<0 else 0.,pad=0,**{**SOL,'bright':1.26,**l}),4.)
    late=p>=14.375          # now they stand behind him, nobody in front of his gown
    if late: run(-1,SN[0]); run(1,SN[1])
    fl=13.5<=p<14.375; sh=pick(p,[(0,1.),(12.875,1.08),(13.,0.),(13.5,.5),(13.625,.9),(13.75,1.),(13.875,1.08),(14.,0.)]); SD=dict(pose='SNIPDOWN',fR=(52,2),tL=20,tR=20)
    under(S,MX,MY,(-58,50),MH/372.)
    with CF.lit_by(S,T,.9,dark=.25):
        if p<14.375: CF.fool(S,MX,MY,MH,t,SD,'shock',flip=fl,shears=sh,wind=.6)
        else: CF.fool(S,MX,MY,MH,t,STOPS,'shock',wind=.8,hold=LP.shears_in(S,46.,-30.,H_=MH))
    if not late: run(-1,SN[0]); run(1,SN[1])
    if p>=14.375:          # heads along the lower edge, well below his feet. One place stays empty: half a second later its owner comes up, alone and the largest of them all, and his smile hangs down
        v=pick(p-14.375,[(0,.35),(.125,.80),(.25,1.08),(.375,1.)]); hh=640; w_=w(hh)
        with lit_(1.4,(.66,.72,.80),8.,.25): LP.solid(S,lambda **l:PD.row(S,0,lerp(1700,1330,v),hh,9,t,open=9,face='glee',act='march',pad=0,hidden=(2,),**{**SOL,'shadow_off':(14,20),**l}),7.)
        if p>=14.625:
            v2=pick(p-14.625,[(0,.55),(.125,1.10),(.25,1.)])
            with lit_(1.0,(1.30,1.26,1.12),8.,.05): LP.solid(S,lambda **l:PD.devil(S,-2*w_,lerp(1700,1390,v2),hh*1.25,t,act='stop',face='wrong',rot=-5,**{**SOL,'bright':1.12,'shadow_off':(14,20),**l}),8.)
    snipimg(S); snippets(S,t,13.,n=90,sz=26); post(S)
STOPS={**CF.P['STOP2'],**FLAT,'lean':10,'LH':'fist','zL':1.7,'aL':-10,'hL':(-112,-282),'hR':(112,-262),'zR':4.2,'aR':10}          # STOP, and the open Compass still in the other fist
# ------------------------------------------------ 6e second half and 6f: the whole page
"""14.875 to 15.125 the floor of the tower turns into the tower on the page while the camera goes on pulling back from him. 15.25 five climb up behind him, 15.75 on their knees under his feet, 16.0 heave him up, 16.375 run with him to the left, to the right.
17.125 thrown: one of them jumps up between the open blades over his head. 17.5 SNIP: two, they leap apart onto the frame, and from there the garland runs round it. 17.75 he falls, 18.0 on his back in their hands, 18.25 thrown on: once head over heels, 18.75 on his feet.
19.0 thrown twice as high, again one between the blades, 19.5 SNIP: two leap onto the border, the garland runs round the page. 20.125 caught, and they run with him once more, he snips at the air. 20.875 all still."""
LYDY=0.; CUTF,CUTB=17.5,19.5; KF=LP.FH/372.; HB_=.45*LP.FH
SQ=((0,1.),(15.75,.46),(15.875,.42),(16.,.62),(16.125,.88),(16.25,1.10),(16.375,1.),(16.875,.80),(17.,.55),(17.125,1.16),(17.25,1.10),(17.375,1.),(17.875,.9),(18.,.60),(18.125,.50),(18.25,1.14),(18.375,1.08),(18.5,1.),(18.75,.72),(18.875,.50),(19.,1.16),(19.125,1.12),(19.25,1.),(20.,.9),(20.125,.60),(20.25,.72),(20.375,1.06),(20.5,1.))
TOSS=((0,0),(17.125,34),(17.25,66),(17.375,84),(17.5,92),(17.625,92),(19.,30),(19.125,110),(19.25,175),(19.375,215),(19.5,232),(19.625,232),(19.75,205),(19.875,140),(20.,55),(20.125,0))
SWAY=((0,0),(16.375,-60),(16.5,-130),(16.625,-170),(16.75,-60),(16.875,60),(17.,60),(17.125,30),(17.25,0),(18.,30),(18.125,-30),(18.25,-10),(18.375,30),(18.5,50),(18.625,40),(18.75,10),(18.875,0),(20.25,-70),(20.375,-150),(20.5,-90),(20.625,80),(20.75,90),(20.875,0))
TUMBLE=((17.75,24,-52),(17.875,62,60),(18.,96,350),(18.125,101,372),(18.25,128,170),(18.375,186,-10),(18.5,248,-40),(18.625,312,40),(18.75,352,None),(18.875,360,None))          # time, degrees, height of the middle of his body (None: he stands): once head over heels
GROWF=((0,0),(17.75,3),(17.875,6),(18.,10),(18.125,15),(18.25,21),(18.375,28),(18.5,36),(18.625,44),(18.75,52),(18.875,60),(19.,67),(19.125,LP.NF)); GROWB=((0,0),(19.75,3),(19.875,10),(20.,24),(20.125,40),(20.25,56),(20.375,72),(20.5,84),(20.625,LP.NB))
AIR=dict(fL=(-88,-34),fR=(84,-22),ls=.9,fw=.36,head=-2,crest=34)
MF,MB=LP.nearest('frame',-165,-592,CUTF),LP.nearest('border',-165,-1040,CUTB)
def leaper(S,p,tc,w_,M,fist,h):
    """the one who jumps up between his open blades, is cut in two, and the two who leap apart onto the line where the garland begins"""
    i=round((p-tc)*8)
    if not -3<=i<=1: return
    g=lambda x,y,hh,rot,act,face:LP.solid(S,lambda **l:PD.devil(S,x,y,hh,p,act=act,face=face,rot=rot,**{**dict(tint=LP.GREEN,bright=1.16,shadow=.7,shadow_off=(12,16)),**l}),6.)
    X,Y=fist[0]+4,fist[1]-62
    if i<0: dx,dy,ro=((-250,250,-24),(-30,14,-8),(0,0,0))[i+3]; g(X+dx,Y+dy,h,ro,'stand','busy' if i==-3 else 'glee')
    elif i==0:
        for e in(-1,1): g(X+e*h*.27,Y-12,h,e*10,'stand','glee')
    else:
        x,y=LP.crease(w_,M,p); up=w_=='border'
        for e in(-1,1): g(x+e*h*.42,lerp(Y,y,.72)-(0 if not up else h*.3),h*.82,e*(28 if not up else 100),'stop','glee')
def ranks(S,p):
    """the rows that stood behind him run off to the left and to the right over the page, hand in hand"""
    if p>=16.5: return
    d=pick(p,[(0,0.),(15.125,20),(15.25,70),(15.375,150)]) if p<15.5 else 150+(p-15.375)*1150
    for y,h,n,br in((560,330,7,.80),):
        w=2*PD.halfwidth(h)*.974
        for sd in(-1,1): LP.solid(S,lambda **l:PD.chain(S,[(LP.TX_+sd*(250+d+i*220),y+.035*(d+i*220)) for i in range(16)][::sd],n,h,p,open=n,anchor=0. if sd>0 else 1.,shift=0. if sd>0 else -n*w,act='march',face='glee',rate=1.5,**{**SOL,'bright':br,'tint':(.62,.80,.92),'shadow':.7,**l}),3.5)
def camP(t):
    if t<15.5: x,y,_,z,r=camC(t); return (LP.TX_+x*LP.FH/MH,LP.FY-(MY-y)*LP.FH/MH,z*MH/LP.FH,r)          # his feet and his size as on the floor of the tower
    y0=LP.FY-(MY-420)*LP.FH/MH
    return (keys(t,[(15.5,30),(20.2,30),(20.75,0,smooth)]),keys(t,[(15.5,y0),(16.3,80,smooth),(17.05,-130,smooth),(17.7,-140,smooth),(18.1,40,smooth),(18.8,30,smooth),(19.4,-60,smooth),(19.7,-60),(20.2,60,smooth),(20.75,80,smooth)]),keys(t,[(15.5,.606),(16.3,.74,smooth),(17.05,.70,smooth),(17.7,.71),(18.1,.72,smooth),(18.8,.69,smooth),(19.4,.52,smooth),(19.7,.51),(20.75,.4655,smooth)]),keys(t,[(15.5,5),(16.6,-4,smooth),(17.4,2,smooth),(18.3,-4,smooth),(19.4,3,smooth),(20.2,-2,smooth),(20.75,0,smooth)]))
def page(S,t):
    p=step(t); snipimg(S)
    if p>=LP.END: LP.last(S,t); return
    sq=pick(p,SQ); ts=pick(p,TOSS); sw=pick(p,SWAY); i8=lambda t0,L:L[min(max(int((p-t0)*8+.01),0),len(L)-1)]; fdx=0.; base=LP.FY-LP.LH*sq*.865
    H_=LP.HELD
    if p<15.5: f=dict(pose=STOPS,face='shock',hold=LP.shears_in(S,46.,-30.))
    elif p<16.: f=dict(pose=dict(pose='HEAD',hL=(-96,-238),LH='fist',zL=1.7,eL=1.,aL=-10,head=12,**FLAT),face='worry',look='down',hold=LP.shears_in(S,40.,-46.),wind=.5)          # what is that at his feet? one hand to his head
    elif p<17.125: f=dict(pose='WRAPPED',face='shock',q=dict(lean=i8(16.,(16,10,-6,16,20,14,-8,-14,2)),head=i8(16.,(14,10,2,2,-2,2,14,16,6)),hL=i8(16.,((-120,-300),(-122,-290),(-112,-330),(-122,-250),(-126,-230),(-120,-270),(-100,-338),(-96,-340),(-104,-320))),hR=i8(16.,((118,-250),(122,-240),(110,-300),(92,-350),(84,-352),(98,-340),(124,-250),(126,-236),(112,-300))),fL=i8(16.,((-70,-14),)*3+((-60,-10),(-78,-46),(-60,-10),(-66,-4),(-66,-4),(-60,-4))),fR=i8(16.,((62,-2),)*3+((56,0),(56,0),(56,0),(88,-50),(60,-6),(56,0)))),rot=i8(16.,(8,4,-6,9,13,6,-9,-12,-2)),hold=LP.shears_in(S,i8(16.,(44,44,44,60,20,60,20,60,50)),-40.))          # they run with him to the left, to the right; he fights for his balance
    elif p<17.75 or 19.<=p<20.125:          # in the air, both arms up, his face free: the old picture, and one of them between the blades
        t0,tc=(17.125,CUTF) if p<18.5 else (19.,CUTB); i=round((p-tc)*8)
        f=dict(pose='WRAPPED',face='shock',q={**H_,**AIR,'lean':6,'hL':(-104,-318),'hR':(100,-346),'zR':3.0,**(dict(fL=(-60,-52),fR=(98,-46)) if i in(-2,2,4) else {})},rot=pick(i,[(-9,0),(2,-7),(3,-15),(4,-6)]),hold=LP.shears_in(S,pick(i,[(-9,50),(-2,64),(0,4),(1,26),(2,44)]),pick(i,[(-9,-16),(-2,0),(2,-20)]),k=240.))
    elif p<19.:          # caught on his back, thrown on, once head over heels, on his feet
        ro,cy=[(a,c) for tt,a,c in TUMBLE if p>=tt][-1]; a=math.radians(ro); lie=18.<=p<18.25
        f=dict(pose='WRAPPED',face='cry' if p<18.75 else 'shock',q={**H_,**AIR,'lean':4,'hL':i8(17.75,((-112,-300),(-116,-280),(-104,-316),(-112,-290),(-120,-250),(-116,-270),(-104,-310),(-116,-280),(-110,-300),(-104,-320))),'hR':i8(17.75,((112,-300),(118,-270),(98,-330),(110,-300),(120,-240),(118,-260),(104,-320),(118,-270),(112,-290),(100,-340))),'zR':2.7,'fL':i8(17.75,((-88,-40),(-92,-60),(-70,-86),(-60,-60),(-84,-96),(-74,-110),(-88,-80),(-92,-40),(-66,0),(-66,0))),'fR':i8(17.75,((90,-30),(96,-40),(40,-30),(70,-64),(66,-90),(92,-60),(66,-100),(90,-40),(58,0),(58,0))),**(dict(hy=44,ls=.82) if p>=18.75 else {})},rot=ro,hold=LP.shears_in(S,i8(17.75,(40,56,30,60,24,60,24,60,40,50)),-14.),wind=.9)
        if cy is not None: fdx=-math.sin(a)*HB_; ts=base-(cy+math.cos(a)*HB_)
        else: ts=.01
    else: f=dict(pose='WRAPPED',face='shock',q=dict(lean=9-sw*.14,head=7+sw*.10,fL=(-62,-8) if sw>=0 else (-80,-46),fR=(52,0) if sw<=0 else (84,-46),hy=4+(26 if p<20.25 else 0)),rot=-sw*.09,hold=LP.shears_in(S,i8(20.125,(48,62,8,62,8,56)),-30.))          # caught; they run with him once more, he snips at the air
    F_=(LP.TX_+sw+fdx,base-max(ts,0.)); fist=(F_[0]+(-104-1.)*KF,F_[1]-318*KF)
    calm=keys(t,[(14.9,.35),(15.6,.75,smooth),(16.4,.82,smooth),(19.6,.82),(20.7,0.,smooth)]); run_=16.375<=p<20.75
    def ex(L): snippets(S,t,15.,n=160,spread=1700,y0=-1250,y1=1350,sz=34,seed=3); ranks(S,p); [leaper(S,p,tc,w_,M,fist,h_) for tc,w_,M,h_ in((CUTF,'frame',MF,300.),(CUTB,'border',MB,390.))]
    env=smooth(prog(t,16.,16.6))*(1-smooth(prog(t,20.,20.75)))
    LP.scene(S,t,t,cam=camP(t),tower_=LP.NT,frame=pick(p,GROWF),border=pick(p,GROWB),near=1.,frame_mid=MF,border_mid=MB,hits=((16.25,.3),(CUTF,.5),(18.25,.3),(CUTB,1.)),nr=lerp(.18,.72,smooth(prog(t,19.7,20.75))),lift=float(p>=15.75),come=clamp((p-15.125)/.5) if 15.25<=p<15.75 else None,sq=sq,fool=f,toss=ts,sway=sw,trem=6,lens=0.,arms_stop=16.9,dim=keys(t,[(T5-.2,.55),(T5+.7,1.,smooth)]),frame_k=1-smooth(prog(t,19.7,20.75)),extra=ex,fool_dx=fdx,run=p>=17.125,calm=calm,keep_r=lerp(520,330,smooth(prog(t,19.7,20.75))),big=300,garland=dict(shift=26*math.sin(step(t)*2.4)*(1-env)+env*170*math.sin((step(t)-16.)*3.1),bounce=1+2.2*env))
    for tc,h_ in((CUTF,300.),(CUTB,390.)):          # the light along the cut, and what flies out of it
        if tc<=p<tc+.25:
            x,y=fist[0]+4,fist[1]-62-h_*.5; n_=np.arange(34); a_=np.array([rnd('fl',tc,int(j)) for j in n_])*2*np.pi; v_=(.35+np.array([rnd('fv',tc,int(j)) for j in n_]))*(190 if p<tc+.125 else 420); S.points([(x,y)],[[46 if p<tc+.125 else 26,h_*1.7]],(3.6,3.1,1.8,1.)); S.points(np.stack([x+np.cos(a_)*v_,y+np.sin(a_)*v_],1),np.full(34,16.),(3.,2.3,.9,1.),blend='add')
J0,J1=T5,T5+4/24
def draw(S,t):
    if J0<=t<J1:          # one pull back: the floor of the tower becomes the tower on the page, he stays where he is and as large as he is
        q=dict(S.post)
        with S.group(keep=True) as a: chains(S,t)
        S.post.clear(); S.post.update(q); S.shake=(0.,0.)
        with S.group(keep=True) as b: page(S,t)
        S.layer(a); S.layer(b,opacity=smooth(prog(t,J0-.04,J1))); return
    (alone if t<T1 else believes if t<T2 else snip_ if t<T4 else chains if t<T5 else page)(S,t)
