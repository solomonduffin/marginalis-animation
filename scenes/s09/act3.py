"""s09, version 3: the shots after the hole.
  T1 16.625 close()    his face: the gold goes out
  T2 19.125 floor()    he looks at the Compass that did it, lets it fall; something is behind the page: a horned face, a clawed hand; he presses them down with his whole weight; three more run off
  T3 24.75  sky()      the third time: they rise behind the painted sky, all round him; the skin cracks. TB 26.75 it bursts: burst() in scene.py
  T4 27.25  whole()    the whole page: light runs along his gold circle, it breaks, the page gives way, he is thrown across it; dark shapes gather in the light
  T5 29.5   wait()     he on the broken tower, from the side, clinging to the Compass; they wait; 30.5 they come; white"""
import numpy as np, math, skia
from kit import *
from kit.page import *
from kit import tear as TR
import world as Wd, macro, loose, acts, actor as Ac
D1=.5                                                             # the lean on the Compass lasts so much longer than in version 2
T1,T2,T3,TB,T4,T5,DUR=16.625,19.125,24.75,26.75,27.25,29.5,31.5
K=lambda **k:k
SH=('shock',dict(eyes='own',brows='wild',mouth='o')); WO=('worry',dict(eyes='own',brows='sad',mouth='wobble'))          # own: his own eyes, white with a large dark pupil (assets/cut/s09/eyes_own.png)
CAST='assets/cut/cast/'; HORN=CAST+'sitter/head.png'; WING='assets/cut/s13/raw/wing_m.png'; WINGL=CAST+'simurgh/wingL.png'
def setup(S):
    S.fool.parts['eyes']['faces']['own']='../../s09/eyes_own.png'; S.kingP=Puppet(S,Ac.KD); S.gown=S.tex(Ac.KD+'/gown.png'); S.kingP.parts['eyes']['faces']['own']='../eyes_own.png'
    S.foolb=Puppet(S,'assets/cut/s12/fool_back'); S.sitter=Puppet(S,CAST+'sitter'); S.whome=Puppet(S,CAST+'whome'); [S.tex(q) for q in(HORN,WING,WINGL)]; S.floorb=S.tex('assets/cut/s09/floor_big.jpg')
def beat(p,B,mv=3):
    """held poses for the actor: B = [(t, pose, faces right?, face[, poses it takes])]. A small wind-up, arrive, hold. Turning round is a snap in the middle of the move"""
    i=max([k for k,b in enumerate(B) if p>=b[0]-1e-6] or [0]); b=B[i]; a=B[i-1] if i else b; n=b[4] if len(b)>4 else mv; k=round((p-b[0])*8)+1; u=1. if i==0 or k>=n else k/n
    turn=a[2]!=b[2]; e=1. if u>=1 else (max(.45,u*u*(3-2*u)) if turn else -.12 if (k==1 and n>=3) else u*u*(3-2*u)); q=acts.mix({**b[1],**a[1]},{**a[1],**b[1]},e) if e<1 else dict(b[1]); return q,b[2],b[3],(max(0,(k-n)/8.) if u>=1 else 0.)
# ------------------------------------------------ close: the gold goes out
def close(S,t):
    p=step(t); S.camera(0,0,0,1); S.sun=(.5,.9); w=12.7*1.; q=(-20.,-60.)
    Wd.sky(S,t,q,dict(stars=9.,hours=-20.,sun=31.,band=-20.,dragon=205.,black=7.,face=0.),k=2.75,dim=.42,dragon=0.)
    S.shader('vec4 image(vec2 p){ float r=length(p*vec2(.75,1.)); return vec4(.030,.012,.050,clamp(.30+.42*smoothstep(.35,1.25,r),0.,.80)); }',{})
    on=smooth(prog(t,16.375,16.6)); k=.85+.08*math.sin(t*9.)+.05*math.sin(t*23.); gone=p>=17.125-1e-6
    h=5300.; s=h/3130.; ro=9.; x,y=-150.,455.; r=math.radians(ro); nx,ny=0.,-(3130-610)*s; X=x-(math.cos(r)*nx-math.sin(r)*ny); Y=y-(math.sin(r)*nx+math.cos(r)*ny)
    fc,sw=(('mad',None) if not gone else SH); pose=add(dict(head=5 if not gone else -3,crest=pick(p,[(0,14),(17.125,-34),(17.25,-18),(17.375,-24)]),earL=0,earR=0),dangle(t,.45)); hd=('armL','foreL','handL','tasA'); em=pick(p,[(0,1.0),(16.875,.5),(17.0,.2),(17.125,.1)])
    kw=dict(t=t,pose=pose,flip=True,rot=ro,show=('robe','crown'),seed=5,rim=0.,edge=1.,jitter=.5)
    with S.group(keep=True) as g:
        M=S.fool.draw(X,Y,h,face=fc,swap=sw,hide=hd,tint=(.80,.68,.66),parts_fx=dict(crown=dict(glint=.3)),**kw)
    g['tex'].build_mipmaps(); S.shader(Ac.INK,dict(g=g['tex'],px=(1/S.RW,1/S.RH),Ld=(.15,.98),w=3.2*S.ss,lit=.55*k,sh=.45,hot=(1.0,.55,1.35),cool=(.50,.36,.58),inkc=(.085,.045,.05),mul=(1.,1.,1.)))
    with S.group(mask=g['tex'],blend='add'): S.shader('uniform float k; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.-170.,-p.y*540.-620.); float r=length(q*vec2(1.25,1.)); vec3 c=mix(vec3(.46,.22,1.),vec3(.08,.62,1.),smoothstep(.35,.8,.5+.5*sin(q.x*.006+1.2+.5*sin(T*2.)))); c=mix(c,vec3(1.,.22,.68),smoothstep(.45,1.,.5+.5*sin(q.x*.005-2.2))); float st=.80+.20*sin(atan(q.x,-q.y)*46.+T*2.); return vec4(c*k*exp(-r/430.)*1.05*st,1.); }',dict(k=.80*k))
    # the eyes last: no coloured light lies on them
    only=[n for n in S.fool.parts if n!='eyes']
    if gone:
        S.fool.draw(X,Y,h,swap=dict(eyes='own'),hide=only,tint=(1.06,1.03,1.08),**kw)
    if p<17.375-1e-6: S.fool.draw(X,Y,h,swap=dict(eyes='goldwide'),hide=only,tint=tuple(a*em+b*(1-em) for a,b in zip((1.15,1.,.55),(.50,.40,.26))),parts_fx=dict(eyes=dict(emit=em*.55) if not gone else dict(dissolve=.35 if p<17.25 else .68,dissolve_col=(1.6,1.0,.3))),**kw)
    # the thread of light itself, before his face
    S.shader('uniform float k; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.-470.,-p.y*540.); float w=11.+3.*sin(q.y*.01-T*9.); float a=exp(-pow(abs(q.x)/w,1.5)); vec3 c=mix(vec3(.52,.28,1.),vec3(.12,.9,1.),smoothstep(.3,.9,.5+.5*sin(q.y*.013-T*11.))); float cr=exp(-pow(abs(q.x)/(w*.30),2.)); return vec4((c*a+vec3(.95,.9,1.1)*cr)*k,1.); }',dict(k=.5*k),blend='add')
    # the gold falls from his eyes like leaf
    if t>17.08:
        g_=np.random.default_rng(12).random((46,6)); e=[S.fool.point(M,'eyes',*v) for v in((145,175),(459,180))]; b=17.1+.35*g_[:,0]; a=t-b; m=(a>0)&(a<1.3); i=np.arange(46)%2; P=np.array(e)[i]+np.stack([(g_[:,1]-.5)*70+np.where(i==np.argmax(np.array(e)[:,0]),1,-1)*(26+210*np.clip(a,0,2)**.8)+18*np.sin(a*7+g_[:,2]*6)*np.clip(a,0,1),(g_[:,3]-.3)*60+40*a+520*a*a],1); sz=np.stack([9+15*g_[:,4],(6+10*g_[:,5])*(.35+.65*np.abs(np.sin(a*9+g_[:,2]*6)))],1)
        if m.any(): S.points(P[m]+5,sz[m],(.05,.02,.04,.35),rot=(g_[m,2]*360+a[m]*200),img=S.sq); S.points(P[m],sz[m],np.stack([1.15-.4*g_[m,5],.78-.3*g_[m,5],.24*np.ones(m.sum()),np.ones(m.sum())],1),rot=(g_[m,2]*360+a[m]*200),img=S.sq)
    S.post.update(vig=.45,vcol=(.20,.12,.20),bloom=.42,paper=.35)
# ------------------------------------------------ floor: he presses them down
FX,FY=470.,80.; CX_,CY_=-470.,100.                               # where the horned face and the clawed hand come up
ZF=.56; FLOOR=macro.SRC.replace('vec2 u=(q+vec2(10.,8.)+1100.)/2200.;','vec2 u=(q+2200.)/4400.;').replace('texture(vel,q/2600.+.5,-.5)','texture(vel,q/6200.+.5,-.5)'); assert FLOOR!=macro.SRC          # the whole wheel of the tower floor, seen from further off
def lump(S,x,y,a,w=190.,h=130.,rot=0.):
    if a>.01: S.draw2d(lambda c:c.drawOval(skia.Rect.MakeXYWH(-95,-65,190,130),skia.Paint(Color4f=skia.Color4f(.7,.7,.7,1),AntiAlias=True,ImageFilter=skia.ImageFilters.Blur(16,16))),key='s09lump',w=300,h=230,x=x,y=y,rot=rot,sx=w/190.,sy=h/130.,opacity=a)
def horned(S,x,y,h,rot,a):
    S.sprite(HORN,x,y,h=h,rot=rot,opacity=a,bright=.9)
    def fn(c):
        D=skia.Paint(Color4f=skia.Color4f(0,0,0,1),AntiAlias=True); L=skia.Paint(Color4f=skia.Color4f(1,1,1,1),AntiAlias=True)
        for m in(1,-1):
            c.save(); c.translate(m*62-8,128); c.rotate(m*18); c.drawOval(skia.Rect.MakeXYWH(-42,-27,84,54),D); c.drawCircle(0,2,15,L); c.restore()
        c.drawOval(skia.Rect.MakeXYWH(-46,168,76,42),L); c.drawCircle(-26,196,11,D); c.drawCircle(10,196,11,D)
        q=skia.Path(); q.moveTo(-112,218); q.quadTo(-8,262,96,218); q.quadTo(-8,322,-112,218); q.close(); c.drawPath(q,D)
        for v in(-70,54): q=skia.Path(); q.moveTo(v-13,272); q.lineTo(v+13,272); q.lineTo(v,196); q.close(); c.drawPath(q,L)
    k=h/685.; S.draw2d(fn,key='s09horned',w=520,h=700,x=x,y=y,rot=rot,sx=k,sy=k,opacity=a)
def path(u,P):
    P=np.array(P,float); k=np.linspace(0,1,len(P)); return float(np.interp(u,k,P[:,0])),float(np.interp(u,k,P[:,1]))
def lying(S,tip,lean,sc,open_=4):
    """the Compass lies on the floor, nearly shut"""
    acts.compassM(S,tip,lean,sc,open_=open_)
def thread(S,x,y,k=.30,w=6.):
    """the thread of light that stands in the hole. x,y on the screen"""
    S.shader('uniform vec2 h; uniform float k,w0; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.-h.x,-p.y*540.-h.y); float y=-q.y; float w=w0*(1.+y*.0012); float a=exp(-pow(abs(q.x)/w,1.5))*smoothstep(-6.,26.,y); vec3 c=mix(vec3(.52,.28,1.),vec3(.12,.9,1.),smoothstep(.3,.9,.5+.5*sin(y*.013-T*11.))); float cr=exp(-pow(abs(q.x)/(w*.30),2.))*smoothstep(-6.,26.,y); return vec4((c*a+vec3(.95,.9,1.1)*cr)*k,1.); }',dict(h=(x,y),k=k,w0=w),blend='add')
kneel=K(hx=-6,hy=62,lean=20,head=22,crest=8,fL=(40,2),fR=(-70,4),tL=0,tR=-20,hL=(98,-228),hR=(-34,-128),eL=1.,eR=-1.,sk=-6,fw=.22,ls=.78,c1=-34)
recoil=acts.pose(kneel,lean=-10,head=-6,crest=-26,hL=(108,-262),hR=(-84,-256),eL=1.,eR=-1.,c1=-24)
seeR=acts.pose(kneel,hx=-14,lean=-16,head=2,crest=20,hL=(92,-236),hR=(-60,-226),eL=1.,eR=-1.,c1=-22)
leap=K(hx=6,hy=0,lean=50,head=-6,crest=-30,fL=(-60,-40),fR=(-120,-24),tL=30,tR=40,hL=(150,-196),hR=(110,-180),eL=-1.,eR=-1.,sk=-46,fw=.20,ls=.84,c1=-84)
pressA=K(hx=20,hy=52,lean=66,head=-10,crest=-20,fL=(4,2),fR=(-96,4),tL=0,tR=-24,hL=(142,-104),hR=(100,-98),eL=-1.,eR=-1.,sk=-22,fw=.20,ls=.74,c1=-60)
pressB=acts.pose(pressA,hx=34,hy=76,lean=76,head=2,crest=14,hL=(142,-62),hR=(104,-66),c1=-60)
RX,RY=FX-240.,FY+190.; LX,LY=CX_+240.,CY_+180.                  # where he stands when his hands are on the one, on the other
B1=[(T2,dict(kneel,x=-430.,y=232.),True,SH),
    (T2+.875,dict(recoil,x=-440.,y=232.),True,SH,3),                       # he lets it go
    (T2+2.0,dict(leap,x=RX-60,y=RY-6),True,WO,3),
    (T2+2.375,dict(pressA,x=RX,y=RY),True,WO,1),                            # both hands on it, held
    (T2+2.625,dict(pressB,x=RX,y=RY),True,WO,4),                           # it goes down under his weight
    (T2+3.625,dict(seeR,x=230.,y=232.),False,WO,2),                         # it comes up on the other side
    (T2+4.25,dict(leap,x=LX+60,y=LY-6),False,WO,3),
    (T2+4.625,dict(pressA,x=LX,y=LY),False,WO,1),
    (T2+4.875,dict(pressB,x=LX,y=LY),False,WO,4)]                          # and while he presses three more run off
def rise(p,a): return keys(p,[(a,0),(a+.125,.40),(a+.25,.75),(a+.375,1.)])
def sink(p,a): return keys(p,[(a,1.),(a+.125,.72),(a+.25,.44),(a+.375,.18),(a+.5,0.)])
def floor(S,t):
    p=step(t); u_=t-T2; q_=p-T2; li=.42+.10*math.sin(t*13)*math.sin(t*5); S.camera(0,0,0,1); zm=ZF; pan=(0.,-52.); press=.27; a=(150*press*.6-pan[1])*zm; ty=a/(1+.2*a/540); tx=0.
    S.shader(FLOOR,dict(hub=S.floorb,vel=S.vel,drawn=S.vel,press=press,hr=26.,hair=1.,rip=0.,rw=0.,li=li,zm=zm,pan=pan,dk=.20))
    # his first gold circle is still on the floor
    n=np.linspace(0,2*math.pi,161); sy=(731*np.sin(n)*.8-pan[1])*zm; k_=1/(1-.2*sy/540.); C=np.stack([731*np.cos(n)*zm*k_,sy*k_],1)
    def ringd(c):
        q=skia.Path(); q.moveTo(*map(float,C[0])); [q.lineTo(*map(float,v)) for v in C[1:]]
        for w,col in((10.,(.28,.12,.03,.55)),(5.,(1.,.76,.30,1.))): c.drawPath(q,skia.Paint(Color4f=skia.Color4f(*col),Style=skia.Paint.kStroke_Style,StrokeWidth=w,AntiAlias=True))
    S.draw2d(ringd,key='s09floorring',emit=.25)
    # the Compass: held with its point in the hole; it falls over and lies there
    sc=.72*760/372.
    if q_>=.875: lying(S,*pick(p,[(T2,((-20.,130.),-24.)),(T2+1.0,((-90.,260.),-62.)),(T2+1.125,((-150.,372.),-101.)),(T2+1.25,((-150.,366.),-97.)),(T2+1.375,((-150.,372.),-102.))]),sc)
    # what pushes: 1 = the horned face on the right, 2 = the clawed hand on the left, and the lump that runs from one to the other
    a1=rise(p,T2+1.25) if q_<2.2 else sink(p,T2+2.625); a2=rise(p,T2+3.625) if q_<4.5 else sink(p,T2+4.875)
    u=prog(p,T2+.5,T2+1.25); v=prog(p,T2+3.,T2+3.625); w3=prog(p,T2+4.875,T2+5.75)
    def things():
        if a1>0: horned(S,FX,FY,590*(.92+.08*a1),7+2*math.sin(p*9),a1)
        if a2>0: TR.hand(S,CX_+10,CY_+20,580*(.92+.08*a2),n=5,spread=1.05,claw=1.,rot=-10+2*math.sin(p*8),wrist=1.4,opacity=a2,contrast=.7)
        if 0<u<1: x,y=path(smooth(u)*.96+.04,[(tx+20,ty),(230,190),(FX,FY+40)]); lump(S,x,y,.9,270,175,14)
        if 0<v<1: x,y=path(smooth(v),[(FX,FY+40),(350,330),(60,390),(-230,350),(CX_,CY_+40)]); lump(S,x,y,.9,270,175,0)
        if w3>0:                                                           # they do not stop: three at once, up and away
            for P_ in([(tx,ty),(90,-190),(60,-620)],[(tx+30,ty+10),(330,-60),(560,-250),(700,-640)],[(CX_,CY_),(-600,-80),(-700,-300),(-640,-640)]): x,y=path(w3,P_); lump(S,x,y,.9,230,170,0)
    ck=.6*smooth(prog(t,T2+4.6,T2+5.))
    TR.bulge(S,things,1.,height=1.05,crack=ck,wrinkle=.8,hatch=.55,thin=0.,detail=1.5)
    thread(S,tx,ty)
    q,fl,(fc,sw),held=beat(p,B1); x,y=q['x'],q['y']; h=760.; k=h/372.; down=q['lean']>60; q=acts.wob(p,q,(.8 if held<.6 else .25) if down else .2); q=mirror(q) if not fl else q
    for f in 'LR': Wd.contact(S,x+q['f'+f][0]*k,y+6,190,52,.62 if q['f'+f][1]>-10 else .22)
    Wd.contact(S,x+q['hx']*k,y-6,400,120,.45)
    if down: Wd.contact(S,x+(q['hL'][0]+q['hR'][0])/2*k,y+q['hL'][1]*k+26,300,90,.55)          # his hands press
    kw=dict(front='LR')
    if q_<.875:
        tip=(tx-4,ty+8); A_=Wd.HA+math.radians(21); L=math.hypot(855,2523)*Wd.CS*sc; g=(tip[0]-L*.78*math.cos(A_),tip[1]+L*.78*math.sin(A_)); q=dict(q,hL=((g[0]-x)/k,(g[1]-y)/k),gL=16.); kw=dict(front='L',gripL=True,hold=('front',lambda f: acts.compassM(S,tip,21.,sc,open_=4)))
    Ac.actor(S,t,x,y,q,h=h,face=fc,swap=sw,flip=fl,capes=((q['c1'],1.,.78),),wind=.35,wave=.35,dim=(.96,.88,.86),light=(-.6,-.8),lit=.22,shade=.45,hot=(1.0,.80,.55),cool=(.46,.34,.56),seed=2,**kw)
    S.post.update(vig=.46,vcol=(.24,.15,.16),bloom=.40,paper=.35)
def mirror(q):
    """a pose written for facing right, turned to the left"""
    r=dict(q); m=lambda v:(-v[0],v[1])
    for a in('fL','fR','hL','hR'): r[a]=m(q[a])
    for a in('hx','lean','sk','c1','c2'):
        if a in q: r[a]=-q[a]
    for a in('head','crest'): r[a]=q[a]
    r['eL'],r['eR']=-q['eL'],-q['eR']
    if 'gL' in q: r['gL']=-q['gL']
    return r
# ------------------------------------------------ sky: all of them at once
def sky_cam(T): return 0.,keys(T,[(T3,-88.),(TB,-88.),(TB+.6,-80.)]),keys(T,[(T3,1.18),(TB,1.18),(TB+.12,1.27,ease_out),(T4,1.22)])
stand=K(x=-96,hx=0,hy=10,lean=-6,head=-26,crest=-14,fL=(27,1),fR=(-19,4),tL=0,tR=0,hL=(74,-196),hR=(-62,-186),eL=1.,eR=-1.,sk=2,fw=.06,ls=.96,c1=-14,c2=-22)
cower=K(x=-92,hx=-10,hy=58,lean=-4,head=-22,crest=-34,fL=(44,2),fR=(-50,5),tL=0,tR=0,hL=(62,-312),hR=(-46,-306),eL=1.,eR=1.,sk=-4,fw=.18,ls=.82,c1=-22,c2=-36)
B2=[(T3,stand,True,SH),(T3+.875,cower,True,SH,3)]
def pushers(S,p):
    """the three that ran off climb the sky and swell, together"""
    w=2*math.sin(p*7); u=.45+.55*clamp((p-T3)/.25)
    for t0,P_,fn in((T3+.25,[(330,150),(500,40),(520,-130)],lambda k:horned(S,520,-140,470*(.9+.1*k),7+w,k)),
                    (T3+.25,[(-300,150),(-500,30),(-500,-150)],lambda k:S.sprite(WINGL,-510,-170,h=430*(.9+.1*k),rot=-8-w,opacity=k)),
                    (T3+.375,[(60,-40),(40,-200),(10,-400)],lambda k:TR.hand(S,-10,-430,760*(.9+.1*k),n=7,spread=1.25,claw=.5,rot=180+w*.6,wrist=1.,opacity=k,contrast=.45))):
        k=rise(p,t0)
        if k>0: fn(k)
        else: x,y=path(u,P_); lump(S,x,y,.85,190,135,0)
def sky(S,t,G):
    p=step(t); cx,cy,z=sky_cam(t); S.camera(cx,cy,0,z); S.sun=(.5,.5); q0,dy=G['world_pic'](S,12.7,1.); G['night'](S,12.7,q0,.35)
    ck=smooth(prog(t,T3+1.05,T3+1.7)); tr=ck*(1.5+1.5*prog(t,T3+1.4,TB)); S.shake=(tr*math.sin(t*67),tr*math.cos(t*59)); S.camera(cx,cy,0,z)
    # where the skin is stretched the painting pales to bare vellum: the shapes stand clear of the wheels
    with S.group(keep=True) as g: pushers(S,p)
    g['tex'].build_mipmaps(); S.layer_sprite(g,0,0,w=1920,screen=True,flat=1.,flatcol=(.62,.44,.29),opacity=.62,sharp=4.6); S.layer_sprite(g,0,0,w=1920,screen=True,flat=1.,flatcol=(.66,.48,.32),opacity=.62,sharp=1.5)
    TR.bulge(S,g,1.,height=1.25,crack=ck,wrinkle=.8,hatch=.55,thin=0.,detail=1.4)
    Wd.tower(S,12.7,0,1.,'back',shaft=False); hole(S,G,t)
    q,fl,(fc,sw),held=beat(p,B2); q=acts.wob(p,q,.4 if p>=T3+.875 else .12); x=q['x']; Wd.contact(S,x-4,113,200,30,.55)
    for d in 'LR': Wd.contact(S,x+q['f'+d][0],115+q['f'+d][1],46,11,.6)
    Ac.actor(S,t,x,114.,q,face=fc,swap=sw,flip=fl,front='L',capes=((q['c1'],1.,.84),),wind=.4,wave=.4,dim=(1.,.95,.90),light=(.1,-.99),lit=.35,shade=.35,hot=(1.0,.70,.9),cool=(.46,.34,.56))
    Wd.tower(S,12.7,0,1.,'front'); S.post.update(vig=.42,vcol=(.30,.20,.24),bloom=.40)
def hole(S,G,t):
    """the tower floor as he left it: the gold circle, the hole in the sun, the thread of light, the Compass"""
    G['small_ring'](S,12.7); C=Wd.CP
    def fn(c):
        for r,col in((1.,(.93,.86,.70,1)),(.80,(.10,.04,.05,1)),(.55,(.55,.36,1.,1))): c.drawOval(skia.Rect.MakeXYWH(-13*r,-5.5*r,26*r,11*r),skia.Paint(Color4f=skia.Color4f(*col),AntiAlias=True))
    S.draw2d(fn,key='s09hole',w=40,h=20,res=4,x=C[0],y=C[1],emit=.3); lying(S,(10.,111.),-104.,.72); thread(S,*S.project(*C),k=.34,w=5.)
# ------------------------------------------------ the whole page
TX,TY,TRR=TR.PAGE_XY[0],TR.PAGE_XY[1],TR.PAGE_R
def sheet(S,t,G,tl,dim=1.,fly=True,lit=1.):
    """the table, the page with what is left of its border, the painted picture with the tower, the frame, his great circle"""
    S.sprite(S.table,0,80,w=5200,bright=.26,tint=(.9,.85,1.))
    if not hasattr(S,'leaf'):
        with S.group(): V=page(S,'ivy',0,0,1.,paper=None)
        S.leaf=loose.Loose(V,Wd.CP,1000.,0.)
    page(S,'bare',0,0,1.,paper=None,shadow=.75,tint=(.95*dim,.875*dim,.80*dim)); still,fl,u=S.leaf.split(tl); still.S=S; still.draw(1.,0,0,1.)
    with S.group(keep=True) as m: S.sprite(S.sq,0,0,sx=1920/8,sy=1080/8)
    with S.group(keep=True) as g: q,dy=G['world_pic'](S,12.7,1.); G['night'](S,12.7,q,.9); Wd.tower(S,12.7,0,1.,'front')
    S.layer(g,mask=m['tex']); frame(S,0,0,1.,0,1.,.5)
    return fl,u
RUN0,RUN1=T4+.10,T4+.85                                        # the light runs along his gold circle, from the top, clockwise, and it breaks behind it
def his_circle(S,t,hot=1.):
    u=ease_io(prog(t,RUN0,RUN1),1.25); R=np.random.default_rng(3).random((14,3)); C=np.array(Wd.CP); hd=-90+360*u
    for i in range(14):
        b=smooth(clamp((u*14-i-.6)/1.3)); a0=-90+i*360/14.; gap=b*(.3+4.*R[i,0]**2); o=b*(R[i,1]-.5)*12
        Wd.ring(S,C+np.array([math.cos(math.radians(a0+13)),math.sin(math.radians(a0+13))])*o,1000.,a0+gap,a0+360/14.-gap*.6+(.3 if b<=0 else 0),6.2*(1+.5*(1-b)),1.7*hot*(1-b)+.62*b,1.,col=(1.35-.35*b,.95-.31*b,.40-.18*b))
    if 0<u and t<RUN1+.45:
        f=1-smooth(prog(t,RUN1,RUN1+.45))
        for a,w,g,c in((150,30.,.55,(.62,.30,1.35)),(110,20.,.9,(.40,.75,1.5)),(70,12.,1.5,(1.2,1.05,1.5))): Wd.ring(S,C,1000.,max(-90.,hd-a),hd,w,g,f,col=c)
        if u<1:
            r=math.radians(hd); P=C+1000*np.array([math.cos(r),math.sin(r)]); S.points([P],[[260.,260.]],(.75,.6,1.3,1.),blend='add'); g_=np.random.default_rng(int(t*24)).random((26,4)); S.points(P+(g_[:,:2]-.5)*np.array([150,150]),8+16*g_[:,2],(1.5,1.05,.45,1.),rot=g_[:,3]*360,img=S.sq)
def TL(t): return max(0.,(t-T4-.6)*.85)                          # the clock of the leaves
OPEN0=T4+.75
def opening(t): return keys(t,[(T4,.13),(OPEN0,.17),(OPEN0+.6,1.,ease_io)])
def whole(S,t,G):
    p=step(t); u=t-T4; sh=9*math.exp(-u*3.2)+10*math.exp(-abs(t-OPEN0-.2)*4.)*(t>OPEN0); S.shake=(sh*math.sin(t*67),sh*math.cos(t*59)); S.camera(0,80,0,TR_VK); S.sun=(.5,.46)
    tl=TL(t); fl,fu=sheet(S,t,G,tl,keys(t,[(T4,.96),(T4+.5,.88),(OPEN0+.8,.80)])); his_circle(S,t); o=opening(t); gather=prog(p,T4+1.375,T4+2.0); F=None
    if gather>0:                                                   # dark shapes come up out of the heart of the light
        with S.group(keep=True) as F: TR.flames(S,TX,TY,TRR,t,1.); waiting(S,p,-.72*(1-gather)-.02,pale=.75*(1-gather))
    T=TR.tear(S,TX,TY,TRR,t,behind=F,open=o,reach=2.7,arc=smooth(prog(t,RUN0+.1,RUN1+.1)),ring=0.,amb=(.86,.80,.78),spill=1.1)
    k=prog(p,THROW,LAND)
    if o>.45:                                                      # the top of the tower breaks off and sinks with him
        v=smooth(prog(p,OPEN0+.25,LAND-.125)); stump(S,t,.80,lerp(0,SX,v),lerp(150,FLY,v),rot=-9*math.sin(math.pi*v))
    S.leaf.fly(S,tl,fl,fu,dark=.25,rib=.42,clear=(0.,80.,430.,430.))
    # he: stands before the beam, is thrown up and across the light, tipped backwards, down on what is left of the tower
    S.camera(0,80,0,TR_VK); at=dict(dim=(.92,.82,.88),lit=.9,shade=.45,hot=(1.35,.72,1.30))
    if k<=0: q=acts.wob(p,acts.shield,1.); Ac.actor(S,t,-140.,114.,q,h=372.,face=SH[0],swap=SH[1],flip=True,front='L',capes=((q['c1'],1.,.90),),wind=1.,wave=1.,light=(1.,0.),**at)
    elif k<1:
        x=lerp(-140,HEX,k)+520*k*(1-k); y=lerp(114,FLY,k)-1250*k*(1-k); rot=-75*math.sin(math.pi*k); S.camera(x,y-190,0,TR_VK,rot); S.shake=(x*TR_VK+S.shake[0],(y-190-80)*TR_VK+S.shake[1]); q=acts.pose(acts.blown,x=x,c1=-70+20*math.sin(p*9))
        Ac.actor(S,t,x,y,q,h=400.,face=SH[0],swap=SH[1],flip=True,front='L',capes=((q['c1'],1.,.90),),wind=1.,wave=1.,light=(0.,1.),**at)
        S.camera(0,80,0,TR_VK); S.shake=(sh*math.sin(t*67),sh*math.cos(t*59))
    else: fallen(S,t,HEX,FLY)
    S.post.update(vig=.40,vcol=(.22,.14,.24),bloom=.30,paper=.30,expo=1+.8*math.exp(-u*9))
THROW,LAND=T4+.875,T4+1.75; SX,HEX=-205.,-250.                       # when he flies; the broken tower; he on it
TR_VK=.4655; FLY=424.                                             # the framing of film 2:28; the floor of the broken tower on the page
heap=K(hx=-10,hy=88,lean=44,head=-16,crest=26,fL=(30,2),fR=(-78,4),tL=0,tR=-30,hL=(104,-18),hR=(70,-8),eL=1.,eR=1.,sk=-10,fw=.28,ls=.70,c1=-40,c2=-58)
def fallen(S,t,x,y): Wd.contact(S,x,y+4,250,36,.6); Ac.actor(S,t,x,y,heap,h=372.,face=SH[0],swap=SH[1],flip=True,front='LR',capes=((-40,1.,.80),),wind=.3,wave=.3,dim=(.92,.82,.88),light=(.7,-.7),lit=1.0,shade=.5,hot=(1.35,.72,1.30))
def stump(S,t,d=.80,x=None,y=None,rot=0.):
    """the broken tower of scene 10, before the lower left of the tear, as there"""
    x=SX if x is None else x; y=FLY-4 if y is None else y; s=600./1584.
    with S.group(keep=True) as m: S.sprite(S.sq,0,-1,sx=1912/8,sy=1076/8)
    with S.group(mask=m['tex']):
        for n in('back','front'): S.sprite(f'assets/cut/s10/tower_{n}.png',x,y,scale=s,rot=rot,anchor=(.5,.245),tint=(d*1.05,d*.90,d*1.04),contrast=1.05,sat=.9,shadow=.5,shadow_off=(8,10),shadow_blur=16)
# ------------------------------------------------ they wait
def waiting(S,p,near,pale=0.):
    """six dark shapes, each clear of the next: everything that is to come. near 0..: they come; below 0: still far away; pale: lost in the light"""
    z=1+near*1.2; X=lambda x:TX+x*z; Y=lambda y:TY+(y-100)*z+100; L_=np.array([.95,.88,1.02]); far,mid,close_=(tuple(np.array(c)*(1-pale)+L_*pale) for c in((.40,.24,.66),(.22,.09,.44),(.085,.025,.19))); f=lambda c:dict(flat=1.,flatcol=c,edge=0.,rim=0.,shadow=0.); w=lambda s:1.4*math.sin(p*1.7+s); W=skia.Paint(Color4f=skia.Color4f(1,1,1,1),AntiAlias=True)
    # the tall one with many wings
    x,y=X(34),Y(-96)
    for r,h,dy in((66,235,8),(112,215,46),(14,250,-8)):
        for m in(1,-1): S.sprite(WING,x+m*10*z,y+dy*z,h=h*z,rot=m*(r+w(r)),flip=m>0,anchor=(.96,.985),**f(mid))
    def body(c): c.drawCircle(0,-62,25,W); q=skia.Path(); q.moveTo(-15,-42); q.cubicTo(-34,-20,-22,40,-44,420); q.lineTo(-90,890); q.lineTo(90,890); q.lineTo(44,420); q.cubicTo(22,40,34,-20,15,-42); q.close(); c.drawPath(q,W); c.drawCircle(0,-66,40,skia.Paint(Color4f=skia.Color4f(1,1,1,1),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=6))
    S.draw2d(body,key='s09tall3',w=220,h=1800,x=x,y=y,sx=z,sy=z,**f(mid))
    # the pyramid: steps all the way down
    def pyr(c):
        for i in range(20): c.drawRect(skia.Rect.MakeLTRB(-50-i*30,-90+i*42,50+i*30,-90+i*42+44),W)
        c.drawRect(skia.Rect.MakeLTRB(-30,-150,30,-88),W); c.drawRect(skia.Rect.MakeLTRB(-44,-166,44,-148),W)
    S.draw2d(pyr,key='s09pyr3',w=1300,h=1600,res=1,x=X(262),y=Y(44),sx=z*.74,sy=z*.74,**f(far))
    # the fan of arms
    fx,fy=72,258
    for i in range(7): a=math.radians(-78+i*26+w(i)); r=112.; TR.hand(S,X(fx)+r*z*math.sin(a),Y(fy)-r*z*math.cos(a),104*z,n=5,spread=.45,rot=math.degrees(a),wrist=.9,**f(close_))
    def disc(c): c.drawCircle(0,0,50,W); q=skia.Path(); q.moveTo(-44,20); q.lineTo(44,20); q.lineTo(90,890); q.lineTo(-90,890); q.close(); c.drawPath(q,W)
    S.draw2d(disc,key='s09disc3',w=200,h=1800,x=X(fx),y=Y(fy),sx=z,sy=z,**f(close_))
    # horns
    S.sitter.draw(X(252),Y(462),390*z,t=p,pose=dict(head=w(1)*2,armR=-30),face='waiting',seed=11,**f(close_))
    # the giant hand, over him
    hx,hy=-236,-100; r=33+w(2)*1.5; S.draw2d(lambda c:c.drawRect(skia.Rect.MakeLTRB(-50,0,50,900),W),key='s09arm',w=120,h=1900,x=X(hx)-math.sin(math.radians(r))*180*z,y=Y(hy)+math.cos(math.radians(r))*180*z,rot=r,sx=z,sy=z,**f(close_))
    TR.hand(S,X(hx),Y(hy),360*z,n=5,spread=.95,rot=r,wrist=1.1,**f(close_))
cling=K(hx=-8,hy=40,lean=-6,head=-16,crest=-22,fL=(30,2),fR=(-46,5),tL=0,tR=0,eL=1.,eR=-1.,sk=-4,fw=.16,ls=.88,c1=-20)
shrink=acts.pose(cling,hx=-16,hy=84,lean=20,head=16,crest=20,fL=(26,2),fR=(-66,5),fw=.26,ls=.70,c1=-30)
def wait(S,t,G):
    p=step(t); u=t-T5; tc=T5+1.0; near=pick(p,[(0,0.)]+[(tc+i/8,v) for i,v in enumerate((.05,.12,.21,.32,.46,.65,.92,1.3,1.9,2.8,4.))]); wh=smooth(prog(t,tc+.5,tc+.86)); z=1.17; cy=104.; S.camera(0,cy,0,z); S.sun=(.5,.5); fl,fu=sheet(S,t,G,TL(t),.72); his_circle(S,t)
    with S.group(keep=True) as F: TR.flames(S,TX,TY-30,TRR*2.15,t,1.,min(1.,wh)); waiting(S,p,near)
    T=TR.tear(S,TX,TY,TRR,t,behind=F,reach=2.7,arc=1.,ring=0.,amb=(.74,.66,.70),spill=1.2)
    if near>.04:                                                # they swell out over the torn edge, a little more with every pose
        k=1+1.6*near+1.2*near*near; c=S.project(TX,TY)
        with S.group(keep=True) as E: S.draw2d(lambda c_:c_.drawCircle(0,0,430,skia.Paint(Color4f=skia.Color4f(1,1,1,1),AntiAlias=True)),key='s09round',w=880,h=880,x=TX,y=TY,sx=k,sy=k)          # the opening alone, without its cracks
        with S.group(keep=True) as M:
            with S.group(mask=E['tex']): S.layer_sprite(dict(tex=T.mask),c[0]*(1-k),c[1]*(1-k),w=1920*k,screen=True)
        with S.group(mask=M['tex']): waiting(S,p,near)
    stump(S,t,.80)
    # he, small, from the side: he clings to the Compass and stares; when they come he shrinks behind it
    q,_,(fc,sw),held=beat(p,[(T5,dict(cling,x=HEX,y=FLY),True,SH),(tc,dict(shrink,x=HEX,y=FLY),True,SH,3)]); q=acts.wob(p,q,.35); x,y=q['x'],q['y']; pt=(x+66,y+4); tl_=-14.; a=Wd.HA+math.radians(tl_); L=math.hypot(855,2523)*Wd.CS*.80; on=lambda k:(pt[0]-L*k*math.cos(a)-x,pt[1]+L*k*math.sin(a)-y); dn=.0 if p<tc else .22*min(1.,(p-tc)*4)
    Wd.contact(S,x,y,190,30,.6); Wd.contact(S,pt[0],pt[1],50,12,.6)
    Ac.actor(S,t,x,y,dict(q,hL=on(.84-dn),hR=on(.62-dn),gL=10.,gR=10.),h=372.,face=fc,swap=sw,flip=True,front='L',gripL=True,gripR=True,hold=('front',lambda f: acts.compassM(S,pt,tl_,.80,open_=2)),capes=((q['c1'],1.,.80),),wind=.5,wave=.5,dim=(.96,.86,.92),light=(.8,-.55),lit=1.0,shade=.5,hot=(1.35,.80,1.35),cool=(.40,.28,.55))
    S.post.update(vig=.38*(1-wh),vcol=(.22,.14,.24),bloom=.24+.3*wh,paper=.28*(1-wh),grain=.022*(1-prog(t,tc+.6,tc+.8)),fade=smooth(prog(t,tc+.5,tc+.86)),fcol=(0xED/255,0xE3/255,1.),sharpen=.12)
def draw(S,t,G):
    if t<T2: close(S,t-T1+16.375)
    elif t<T3: floor(S,t)
    elif t<TB: sky(S,t,G)
    elif t<T5: whole(S,t,G)
    else: wait(S,t,G)
