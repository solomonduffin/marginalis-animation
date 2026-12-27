"""s09, version 5: the shots after the hole.
  G0 8.125 (scene.py)  greed(): his face while the great circle closes
  T1 15.625 close()    his face: the gold cracks (shards.py) and falls, terror held 2.6 s
  T2 19.0   floor()    he looks at the Compass that did it and lets it fall; something is behind the page: a horned face (relief.py); he presses it down with his whole weight; it splits in two, two small horned heads run off
  T3 22.625 sky()      one huge thing leans against the sky from behind: horned head, two clawed hands; the skin cracks. TB 24.125 it bursts: burst() in scene.py
  T4 25.125 whole()    the whole page: light runs along his gold circle and the page tears behind it; the middle gives way, the tower breaks, he is thrown up
  T5 26.875 wait()     close: he falls across the light on to the broken tower; dark shapes stand in the light; 28.5 they come; white"""
import numpy as np, math, skia
from kit import *
from kit.page import *
from kit import tear as TR
import world as Wd, macro, loose, acts, actor as Ac, relief as Rl, shards as Sh
T1,T2,T3,TB,T4,T5,DUR=15.625,19.,22.625,24.125,25.125,26.875,25.          # version 3 of the film ends at 25.0, on the column of light; T4 and T5 (whole, wait) are not shown here any more, s26 may take them
K=lambda **k:k
SH=('shock',dict(eyes='own',brows='sad',mouth='o')); WO=('worry',dict(eyes='own',brows='sad',mouth='wobble'))          # own: his own eyes, white with a large dark pupil (assets/cut/s09/eyes_own.png)
CAST='assets/cut/cast/'; HORN=CAST+'sitter/head.png'; WING='assets/cut/s13/raw/wing_m.png'; WINGL=CAST+'simurgh/wingL.png'
def setup(S):
    S.fool.parts['eyes']['faces']['own']='../../s09/eyes_own.png'; S.kingP=Puppet(S,Ac.KD); S.gown=S.tex(Ac.KD+'/gown.png'); S.kingP.parts['eyes']['faces']['own']='../eyes_own.png'
    S.foolb=Puppet(S,'assets/cut/s12/fool_back'); S.sitter=Puppet(S,CAST+'sitter'); S.whome=Puppet(S,CAST+'whome'); [S.tex(q) for q in(HORN,WING,WINGL)]; S.floorb=S.tex('assets/cut/s09/floor_big.jpg'); S.engr=Rl.engraved(S,HORN); S.gold9=Sh.make(S,'assets/cut/fool/motley/eyes_goldwide.png')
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
    fc,sw=(('mad',None) if not gone else SH); pose=add(dict(head=5 if not gone else -3,crest=pick(p,[(0,14),(17.125,-34),(17.25,-18),(17.375,-24)]),earL=0,earR=0),dangle(t,.45)); hd=('armL','foreL','handL','tasA'); pose.update(dict(brows=(0,0,-26,1.08,1.75),mouth=(0,0,14,1.40,1.50)) if gone else {}); em=pick(p,[(0,1.0),(16.75,.8),(16.875,.62),(17.0,.45)])
    kw=dict(t=t,pose=pose,flip=True,rot=ro,show=('robe','crown'),seed=5,rim=0.,edge=1.,jitter=.5)
    with S.group(keep=True) as g:
        M=S.fool.draw(X,Y,h,face=fc,swap=sw,hide=hd,tint=(.80,.68,.66),parts_fx=dict(crown=dict(glint=.3)),**kw)
    g['tex'].build_mipmaps(); S.shader(Ac.INK,dict(g=g['tex'],px=(1/S.RW,1/S.RH),Ld=(.15,.98),w=3.2*S.ss,lit=.55*k,sh=.45,hot=(1.0,.55,1.35),cool=(.50,.36,.58),inkc=(.085,.045,.05),mul=(1.,1.,1.)))
    with S.group(mask=g['tex'],blend='add'): S.shader('uniform float k; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.-170.,-p.y*540.-620.); float r=length(q*vec2(1.25,1.)); vec3 c=mix(vec3(.46,.22,1.),vec3(.08,.62,1.),smoothstep(.35,.8,.5+.5*sin(q.x*.006+1.2+.5*sin(T*2.)))); c=mix(c,vec3(1.,.22,.68),smoothstep(.45,1.,.5+.5*sin(q.x*.005-2.2))); float st=.80+.20*sin(atan(q.x,-q.y)*46.+T*2.); return vec4(c*k*exp(-r/430.)*1.05*st,1.); }',dict(k=.80*k))
    # the eyes last: no coloured light lies on them
    only=[n for n in S.fool.parts if n!='eyes']
    if gone:
        S.fool.draw(X,Y,h,swap=dict(eyes='own'),hide=only,tint=(1.06,1.03,1.08),**kw); S.fool.draw(X,Y,h,swap=SH[1],hide=[n for n in S.fool.parts if n not in('brows','mouth')],tint=(.72,.62,.66),**kw)          # both eyebrows and the mouth dark, so that the terror is read at a glance
    if not gone:
        S.fool.draw(X,Y,h,swap=dict(eyes='goldwide'),hide=only,tint=tuple(a*em+b*(1-em) for a,b in zip((1.15,1.,.55),(.70,.54,.30))),parts_fx=dict(eyes=dict(emit=em*.55)),**kw)
        if p>=16.75-1e-6: Sh.cracks(S,M['eyes'],0 if p<16.875-1e-6 else 1 if p<17.-1e-6 else 2)          # 16.0 to 16.375: the gold cracks, line by line, while he still grins
    # the thread of light itself, before his face
    S.shader('uniform float k; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.-470.,-p.y*540.); float w=11.+3.*sin(q.y*.01-T*9.); float a=exp(-pow(abs(q.x)/w,1.5)); vec3 c=mix(vec3(.52,.28,1.),vec3(.12,.9,1.),smoothstep(.3,.9,.5+.5*sin(q.y*.013-T*11.))); float cr=exp(-pow(abs(q.x)/(w*.30),2.)); return vec4((c*a+vec3(.95,.9,1.1)*cr)*k,1.); }',dict(k=.5*k),blend='add')
    if gone: Sh.fall(S,M['eyes'],p-17.125)          # 16.375 the ring eyes stand broken before his own; 16.625 the pieces fall
    # fine leaf falls with them
    if t>17.33:
        g_=np.random.default_rng(12).random((46,6))[:30]; e=[S.fool.point(M,'eyes',*v) for v in((145,175),(459,180))]; b=17.42+.40*g_[:,0]; a=t-b; m=(a>0)&(a<1.3); i=np.arange(30)%2; P=np.array(e)[i]+np.stack([(g_[:,1]-.5)*70+np.where(i==np.argmax(np.array(e)[:,0]),1,-1)*(26+210*np.clip(a,0,2)**.8)+18*np.sin(a*7+g_[:,2]*6)*np.clip(a,0,1),(g_[:,3]-.3)*60+40*a+520*a*a],1); sz=np.stack([11+19*g_[:,4],(8+13*g_[:,5])*(.35+.65*np.abs(np.sin(a*9+g_[:,2]*6)))],1)
        if m.any(): S.points(P[m]+5,sz[m],(.05,.02,.04,.35),rot=(g_[m,2]*360+a[m]*200),img=S.sq); S.points(P[m],sz[m],np.stack([1.15-.4*g_[m,5],.78-.3*g_[m,5],.24*np.ones(m.sum()),np.ones(m.sum())],1),rot=(g_[m,2]*360+a[m]*200),img=S.sq)
    S.post.update(vig=.45,vcol=(.20,.12,.20),bloom=.42,paper=.35)
# ------------------------------------------------ greed: he wants all of it
GR=820.; GC=(0.,170.)                                              # the great circle behind him, as large as the frame
def greed(S,u,G):
    """his face while the great circle closes round the page. u: seconds of the shot. The burning point runs over him from the left to the right and its light goes over his face; the grin grows"""
    p=step(u); S.camera(0,0,0,1); S.sun=(.5,.9); q=(-20.,-60.)
    Wd.sky(S,u,q,dict(stars=9.+u*5,hours=-20.-u*9,sun=31.+u*14,band=-20.-u*12,dragon=205.+u*18,black=7.+u*4,face=0.),k=2.75,dim=.50,dragon=0.)
    S.shader('vec4 image(vec2 p){ float r=length(p*vec2(.75,1.)); return vec4(.050,.022,.018,clamp(.22+.42*smoothstep(.35,1.25,r),0.,.80)); }',{})
    run=prog(u,.04,1.42); an=158.+226.*run; A=math.radians(an); P=(GC[0]+GR*math.cos(A),GC[1]+GR*math.sin(A)); C=np.array(GC)
    Wd.ring(S,C,GR,110.,an,11.,1.5,1.); G['glow_at'](S,*P,330,(1.5,.95,.35),.85); G['star'](S,u,P,2.6); G['glow_at'](S,*P,110,(1.6,1.1,.5),.9)
    h=5300.; s=h/3130.; ro=9.; x,y=-150.,455.; r=math.radians(ro); nx,ny=0.,-(3130-610)*s; X=x-(math.cos(r)*nx-math.sin(r)*ny); Y=y-(math.sin(r)*nx+math.cos(r)*ny)
    # the grin: first closed and to one side, then it grows, pose by pose
    small=p<.75-1e-6; g=pick(p,[(0,1.),(.75,.72),(.875,.84),(1.0,.95),(1.125,1.05),(1.25,1.14),(1.375,1.2)]); fc,sw='mad',(dict(mouth='smirk') if small else None)
    pose=add(dict(head=5,crest=pick(p,[(0,14),(.75,2),(.875,20),(1.0,14)]),earL=0,earR=0),dangle(u,.45)); pose.update(mouth=(0,0,0,1.1,1.2) if small else (0,0,-4,g,.35+.65*g)); hd=('armL','foreL','handL','tasA'); kw=dict(t=u,pose=pose,flip=True,rot=ro,show=('robe','crown'),seed=5,rim=0.,edge=1.,jitter=.5)
    with S.group(keep=True) as f: S.fool.draw(X,Y,h,face=fc,swap=sw,hide=hd,tint=(.74,.60,.54),parts_fx=dict(crown=dict(glint=.5)),**kw)
    f['tex'].build_mipmaps(); d=np.array([P[0]-0.,-(P[1]-60.)]); d/=np.hypot(*d)
    S.shader(Ac.INK,dict(g=f['tex'],px=(1/S.RW,1/S.RH),Ld=(float(d[0]),float(d[1])),w=3.2*S.ss,lit=1.0,sh=.40,hot=(1.5,.95,.36),cool=(.50,.36,.44),inkc=(.085,.045,.05),mul=(1.,1.,1.)))
    lx=-640.+860.*smooth(prog(u,.04,1.30))                       # the light on him: it ends on the front of his face
    with S.group(mask=f['tex'],blend='add'): S.shader('uniform float x0; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.-x0,-p.y*540.-40.); float r=length(q*vec2(1.,.42)); float st=.86+.14*sin(q.x*.09+q.y*.012); return vec4(vec3(1.,.60,.20)*.62*exp(-pow(r/250.,2.))*st,1.); }',dict(x0=lx))
    only=[n for n in S.fool.parts if n!='eyes']; e=.42+.40*math.exp(-((lx-60.)/260.)**2)
    S.fool.draw(X,Y,h,swap=dict(eyes='goldwide'),hide=only,tint=(1.15,1.,.55),parts_fx=dict(eyes=dict(emit=e)),**kw)
    S.post.update(vig=.42,vcol=(.26,.16,.14),bloom=.46,paper=.35)
# ------------------------------------------------ floor: he presses them down
FX,FY=470.,80.; CX_,CY_=-470.,100.                               # where the horned face and the clawed hand come up
LS=.85; ZF=.56; FLOOR=macro.SRC.replace('vec2 u=(q+vec2(10.,8.)+1100.)/2200.;','vec2 u=(q+2200.)/4400.;').replace('texture(vel,q/2600.+.5,-.5)','texture(vel,q/6200.+.5,-.5)'); assert FLOOR!=macro.SRC          # the whole wheel of the tower floor, seen from further off
def lump(S,x,y,a,w=190.,h=130.,rot=0.):
    if a>.01: S.draw2d(lambda c:c.drawOval(skia.Rect.MakeXYWH(-95,-65,190,130),skia.Paint(Color4f=skia.Color4f(.7,.7,.7,1),AntiAlias=True,ImageFilter=skia.ImageFilters.Blur(16,16))),key='s09lump',w=300,h=230,x=x,y=y,rot=rot,sx=w/190.,sy=h/130.,opacity=a)
LIE=(-25.,121.)                                                 # where the Compass lies on the tower
def horned(S,x,y,h,rot,a,ink=False,rough=False):
    if ink: S.sprite(S.engr,x,y,h=h,rot=rot,opacity=a); return
    S.sprite(HORN,x,y,h=h,rot=rot,opacity=a,bright=.9)
    if not rough: return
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
holds=K(hx=-4,hy=30,lean=5,head=16,crest=10,fL=(44,2),fR=(-62,4),tL=0,tR=-14,hL=(106,-216),hR=(-46,-146),eL=1.,eR=-1.,sk=-4,fw=.20,ls=.88,c1=-26)          # the Compass before his face: this has done it
recoil=acts.pose(holds,hx=-6,hy=52,lean=-10,head=-6,crest=-26,hL=(108,-262),hR=(-84,-256),eL=1.,eR=-1.,c1=-24)
seeL=acts.pose(holds,hx=-10,hy=44,lean=-14,head=0,crest=22,fL=(40,2),fR=(-66,4),hL=(100,-222),hR=(-66,-214),eL=1.,eR=-1.,c1=-22)
leap=K(hx=6,hy=0,lean=46,head=-6,crest=-30,fL=(44,-20),fR=(-112,-34),tL=30,tR=40,hL=(150,-196),hR=(110,-180),eL=-1.,eR=-1.,sk=-46,fw=.20,ls=.84,c1=-84)
pressA=K(hx=22,hy=62,lean=64,head=-14,crest=-20,fL=(-4,2),fR=(-104,4),tL=0,tR=-24,hL=(160,-98),hR=(120,-84),eL=-1.,eR=-1.,sk=-26,fw=.20,ls=.72,c1=-60)
pressB=acts.pose(pressA,hx=34,hy=84,lean=76,head=-4,crest=14,hL=(160,-46),hR=(118,-40),c1=-60)
RX,RY=FX-306.,FY+206.                                              # where he stands when his hands are on its brow
B1=[(T2,dict(holds,x=-430.,y=232.),True,SH),
    (T2+.5,dict(recoil,x=-440.,y=232.),True,SH,2),                        # he lets it go
    (T2+1.5,dict(recoil,x=-430.,y=232.,hy=74,lean=6),True,WO,1),             # he crouches
    (T2+1.625,dict(leap,x=-120.,y=RY-14),True,WO,1),                       # in the air, his shadow under him
    (T2+1.75,dict(pressA,x=RX-20,y=RY,hy=40,lean=48),True,WO,1),            # down on both feet, his hands reach it
    (T2+1.875,dict(pressA,x=RX,y=RY),True,WO,1),                            # both hands on its brow, held
    (T2+2.25,dict(pressB,x=RX,y=RY),True,WO,3),                           # it goes down under his weight
    (T2+3.0,dict(seeL,x=RX+60.,y=RY-20.),False,WO,2)]                     # two run off from under his hands: he looks after them
LETGO=T2+.5; SPL=T2+2.75                                    # SPL: the lump splits in two
def rise(p,a): return 0. if p<a-1e-6 else keys(p,[(a,.35),(a+.125,.62),(a+.25,.85),(a+.375,1.)])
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
    # the Compass: he holds it up before him; it falls over and lies there
    sc=LS*760/372.
    if p>=LETGO: lying(S,*pick(p,[(T2,((-222.,96.),-32.)),(LETGO+.125,((-196.,214.),-52.)),(LETGO+.25,((-160.,340.),-84.)),(LETGO+.375,((-150.,372.),-103.)),(LETGO+.5,((-150.,366.),-98.)),(LETGO+.625,((-150.,372.),-102.))]),sc)
    # what pushes: the horned face; before and after it a lump, always the one inside the other, so that nothing blinks
    tr_=T2+.75; ts=T2+2.25; a1=rise(p,tr_) if p<ts else sink(p,ts)
    u=prog(p,T2+.375,T2+.875)
    small=[]
    if p>=SPL: small=[path(prog(p,SPL,SPL+1.0),P_) for P_ in([(FX-150,FY+180),(250,300),(0,300),(-280,250),(-520,110),(-680,-90)],[(FX+130,FY+20),(FX+230,FY-40),(FX+270,FY-190),(FX+200,FY-350),(FX+60,FY-480),(FX-90,FY-600)])]          # it does not stop: it splits in two, small horned heads that run off, one to the left along the ring, one up at the right
    def things(ink=False):
        if a1>0: horned(S,FX,FY,590*(.92+.08*a1),7+2*math.sin(p*9),a1,ink)
        for n_,(x,y) in enumerate(small): horned(S,x,y,320*(1.08 if p<SPL+.125 else 1.),(-1)**(n_+round(p*8))*9-8,1.,ink)
        if ink: return
        if p>=T2+.375 and p<tr_+.375: x,y=path(smooth(u)*.94+.06,[(tx+20,ty),(230,200),(FX-20,FY+130)]); lump(S,x,y,.9*(1-prog(p,tr_,tr_+.375)),290,195,10)
        if ts+.125<=p<SPL: lump(S,FX-10,FY+130,.9*pick(p,[(0,.6),(ts+.25,.85),(ts+.375,1.)]),pick(p,[(0,330),(ts+.375,390)]),230,0)
    with S.group(keep=True) as g0: things()
    with S.group(keep=True) as g1: things(True)
    Rl.relief(S,g0,g1,1.,height=1.05,pal=(.86,.66,.46),pale=.30,few=2.,wrinkle=.8,detail=1.0,strch=.18)
    thread(S,tx,ty)
    q,fl,(fc,sw),held=beat(p,B1); x,y=q['x'],q['y']; h=760.; k=h/372.; down=q['lean']>56; q=acts.wob(p,q,(.8 if held<.6 else .25) if down else .2); q=mirror(q) if not fl else q
    for f in 'LR': Wd.contact(S,x+q['f'+f][0]*k,y+6,190,52,.62 if q['f'+f][1]>-10 else .40)
    Wd.contact(S,x+q['hx']*k,y+(40 if q['fL'][1]<-10 else -6),400,120,.62 if q['fL'][1]<-10 else .45)
    if q['lean']>60 and p>=T2+1.875: Wd.contact(S,x+(q['hL'][0]+q['hR'][0])/2*k,y+q['hL'][1]*k+26,300,90,.55)          # his hands press
    kw=dict(front='LR')
    if p<LETGO:
        cl_=-27.; A_=Wd.HA+math.radians(cl_); L=math.hypot(855,2523)*Wd.CS*sc; kw=dict(front='L',gripL=True,hold=('front',lambda f: acts.compassM(S,(f['L'][0]+L*.52*math.cos(A_),f['L'][1]-L*.52*math.sin(A_)),cl_,sc,open_=3))); q=dict(q,gL=8.)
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
def sky_cam(T): return 0.,keys(T,[(T3,-88.),(TB,-88.),(TB+.875,-94.)]),keys(T,[(T3,1.18),(TB,1.18),(TB+.12,1.215,ease_out),(TB+.875,1.285,ease_in)])
stand=K(x=-96,hx=0,hy=10,lean=-6,head=-26,crest=-14,fL=(27,1),fR=(-19,4),tL=0,tR=0,hL=(74,-196),hR=(-62,-186),eL=1.,eR=-1.,sk=2,fw=.06,ls=.96,c1=-14,c2=-22)
cower=K(x=-100,hx=-6,hy=92,lean=16,head=18,crest=-34,fL=(50,2),fR=(-58,5),tL=0,tR=-10,hL=(48,-268),hR=(-22,-276),eL=1.,eR=-1.,sk=-4,fw=.26,ls=.68,c1=-30,c2=-36)          # he ducks, both arms over his head
B2=[(T3,stand,True,SH),(T3+.625,cower,True,SH,3)]
def pushers(S,p,ink=False,grow=0.):
    """the three that ran off climb the sky and swell, together, into ONE huge thing that leans against it from behind: a horned head, two clawed hands. ink: their drawing. grow 0..1: it comes nearer (the held breath)"""
    w=2*math.sin(p*7); u=.35+.65*clamp((p-T3)/.375); t0=T3+.25; k=rise(p,t0); s_=(.9+.1*k)*(1+.13*grow)
    if k<.8 and not ink:
        for P_ in([(300,60),(300,-60),(HD[0],HD[1]+90)],[(-300,170),(-470,60),(HA_[0],HA_[1])],[(420,190),(600,80),(HB_[0],HB_[1])]): x,y=path(u,P_); lump(S,x,y,.9*(1-k),210,150,0)
    if k>0:
        f=(lambda *a,contrast=0,opacity=1.,**kw:Rl.hand_ink(S,*a,opacity=min(1.,opacity*1.1),**kw)) if ink else (lambda *a,**kw:TR.hand(S,*a,**kw)); g_=grow
        f(HA_[0]+12*g_,HA_[1]-10*g_,560*s_,n=5,spread=1.1,claw=1.,rot=-6-w+7*g_,wrist=2.2,flip=True,opacity=.92*k,contrast=.7); f(HB_[0]-52*g_,HB_[1]+2*g_,470*s_,n=5,spread=1.1,claw=1.,rot=8+w-8*g_,wrist=2.2,opacity=.85*k,contrast=.7); horned(S,HD[0]+34*g_,HD[1]-26*g_,585*s_,5+w,k,ink)
HD,HA_,HB_=(212.,-274.),(-470.,-130.),(640.,-40.)
def sky(S,t,G):
    p=step(t); cx,cy,z=sky_cam(t); S.camera(cx,cy,0,z); S.sun=(.5,.5); q0,dy=G['world_pic'](S,12.7,1.); G['night'](S,12.7,q0,.35)
    ck=smooth(prog(t,T3+.80,T3+1.4)); tr=ck*(1.2+1.3*prog(t,T3+1.,TB)); S.shake=(tr*math.sin(t*67),tr*math.cos(t*59)); S.camera(cx,cy,0,z)
    # the thing stands pale and drawn in line before a sky that gets quieter and darker
    with S.group(keep=True) as g: pushers(S,p)
    with S.group(keep=True) as g1: pushers(S,p,True)
    dk=smooth(prog(t,T3+.1,T3+.8)); Rl.relief(S,g,g1,1.,height=1.25,crack=ck*.8,pal=(.82,.64,.45),pale=.42*dk+.2,wrinkle=1.5,detail=.8,strch=.16,bg=tuple(1-dk*v for v in(.42,.46,.44)),few=.66,ctr=1-.75*dk)
    Wd.tower(S,12.7,0,1.,'back',shaft=False); hole(S,G,t)
    q,fl,(fc,sw),held=beat(p,B2); q=acts.wob(p,q,.4 if p>=T3+.625 else .12); x=q['x']; Wd.contact(S,x-4,113,200,30,.55)
    for d in 'LR': Wd.contact(S,x+q['f'+d][0],115+q['f'+d][1],46,11,.6)
    Ac.actor(S,t,x,114.,q,face=fc,swap=sw,flip=fl,front='L',capes=((q['c1'],1.,.84),),wind=.4,wave=.4,dim=(1.,.95,.90),light=(.1,-.99),lit=.35,shade=.35,hot=(1.0,.70,.9),cool=(.46,.34,.56))
    Wd.tower(S,12.7,0,1.,'front'); S.post.update(vig=.42,vcol=(.30,.20,.24),bloom=.40)
def hole(S,G,t):
    """the tower floor as he left it: the gold circle, the hole in the sun, the thread of light, the Compass"""
    G['small_ring'](S,12.7); C=Wd.CP
    def fn(c):
        for r,col in((1.,(.93,.86,.70,1)),(.80,(.10,.04,.05,1)),(.55,(.55,.36,1.,1))): c.drawOval(skia.Rect.MakeXYWH(-13*r,-5.5*r,26*r,11*r),skia.Paint(Color4f=skia.Color4f(*col),AntiAlias=True))
    S.draw2d(fn,key='s09hole',w=40,h=20,res=4,x=C[0],y=C[1],emit=.3); lying(S,LIE,-104.,LS); thread(S,*S.project(*C),k=.34,w=5.)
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
RUN0,RUN1=T4+.04,T4+.80                                        # the light runs along his gold circle, from the top, clockwise, and the page tears behind it
def his_circle(S,t):
    u=ease_io(prog(t,RUN0,RUN1),1.15); C=np.array(Wd.CP); hd=-90+360*u
    if u<1: Wd.ring(S,C,1000.,hd,270.,6.2,1.7,1.,col=(1.35,.95,.40))
    for i in range(6):                                             # the page itself gives way along the line, as far as the light has come
        a=np.radians(np.linspace(-90+60*i-3,-90+60*(i+1)+3,20)); TR.crack(S,C+1000*np.stack([np.cos(a),np.sin(a)],1),t,open=1.,run=clamp(u*6-i) if u<1 else 1.,width=17.,seed=11+i,jag=.6,center=tuple(C),r=2500.,white=.32,lip=1.5)
    f=1-smooth(prog(t,RUN1,RUN1+.3))
    if 0<u and f>0:
        for i in range(26):                                        # what still glows behind the head: it cools without steps
            v=i/26.; a1=hd-95*v; a0=max(-90.,hd-95*(v+1/26.)-.4)
            if a1<=-90: break
            c=np.array([1.35,1.20,1.6])*(1-v)+np.array([.55,.25,1.3])*v; Wd.ring(S,C,1000.,a0,a1,5+15*(1-v),1.4*(1-v),f*(1-v)**1.4,col=tuple(c))
        if u<1:
            r=math.radians(hd); P=C+1000*np.array([math.cos(r),math.sin(r)]); S.points([P],[[260.,260.]],(.75,.6,1.3,1.),blend='add'); g_=np.random.default_rng(int(t*24)).random((26,4)); S.points(P+(g_[:,:2]-.5)*np.array([150,150]),8+16*g_[:,2],(1.5,1.05,.45,1.),rot=g_[:,3]*360,img=S.sq)
def TL(t): return max(0.,(t-T4-1.15)*.85)                          # the clock of the leaves
OPEN0=T4+.70
def opening(t): return keys(t,[(T4,.13),(OPEN0,.17),(OPEN0+.75,1.,ease_io)])
TR_VK=.4655; FLY=424.; SX,HEX=-205.,-250.                         # the framing of film 2:28; the floor of the broken tower on the page; the broken tower; he on it
THROW=OPEN0+.25
def tilted(S,x,y,rot,cx,cy,sh):
    """camera of the whole page, but what stands at (cx,cy) is carried to (x,y) and turned"""
    S.camera(cx,cy,0,TR_VK,rot); S.shake=(x*TR_VK+sh[0],(y-80)*TR_VK+sh[1])
def grip(S,q,lean,sc,f=.5,open_=2):
    """he holds the shut Compass in his left hand while he flies"""
    a=Wd.HA+math.radians(lean); L=math.hypot(855,2523)*Wd.CS*sc; return dict(gripL=True,hold=('front',lambda h: acts.compassM(S,(h['L'][0]+L*f*math.cos(a),h['L'][1]-L*f*math.sin(a)),lean,sc,open_=open_)))
def whole(S,t,G):
    p=step(t); u=t-T4; s_=9*math.exp(-u*3.2)+10*math.exp(-abs(t-OPEN0-.2)*4.)*(t>OPEN0); sh=(s_*math.sin(t*67),s_*math.cos(t*59)); S.shake=sh; S.camera(0,80,0,TR_VK); S.sun=(.5,.46)
    tl=TL(t); fl,fu=sheet(S,t,G,tl,keys(t,[(T4,.96),(T4+.5,.88),(OPEN0+.8,.80)])); his_circle(S,t); o=opening(t)
    TR.tear(S,TX,TY,TRR,t,open=o,reach=2.7,arc=0.,ring=0.,amb=(.86,.80,.78),spill=1.1); at=dict(dim=(.92,.82,.88),lit=.9,shade=.45,hot=(1.35,.72,1.30))
    if o>.24:                                                      # the top of the tower, as it was, breaks off and sinks to the lower left
        v=prog(p,OPEN0+.375,OPEN0+.95)**1.5
        with S.group(keep=True) as m: S.sprite(S.sq,0,0,sx=1920/8,sy=1080/8)
        with S.group(mask=m['tex']):
            tilted(S,SX*v,80+340*v,-13*math.sin(math.pi*min(1.,v*.9)),0,80,sh); d=.88
            Wd.tower(S,12.7,0,d,'back',shaft=False); G['small_ring'](S,12.7); Wd.tower(S,12.7,0,d,'front')
        S.camera(0,80,0,TR_VK); S.shake=sh
    S.leaf.fly(S,tl,fl,fu,dark=.25,rib=.42,clear=(0.,80.,430.,430.)); S.camera(0,80,0,TR_VK); S.shake=sh
    # he stands before the light; when the page gives way he is thrown up with it, the Compass in his hand
    k=(p-THROW)/(T5-THROW)
    if p<THROW-1e-6:
        lying(S,LIE,-104.,LS); q=acts.wob(p,acts.shield,1.); Ac.actor(S,t,-140.,114.,q,h=372.,face=SH[0],swap=SH[1],flip=True,front='L',capes=((q['c1'],1.,.90),),wind=1.,wave=1.,light=(1.,0.),**at)
    else:
        x=-140+330*k; y=114-640*(1-(1-k)**2); tilted(S,x,y-190,-28-34*k,x,y-190,sh); q=acts.pose(acts.blown,x=x,c1=-70+20*math.sin(p*9))
        Ac.actor(S,t,x,y,q,h=440.,face=SH[0],swap=SH[1],flip=True,front='L',capes=((q['c1'],1.,.90),),wind=1.,wave=1.,light=(0.,1.),**grip(S,q,-40,.9),**at); S.camera(0,80,0,TR_VK); S.shake=sh
    S.post.update(vig=.40,vcol=(.22,.14,.24),bloom=.30,paper=.30,expo=1+.8*math.exp(-u*9))
heap=K(hx=-10,hy=88,lean=44,head=-16,crest=26,fL=(30,2),fR=(-78,4),tL=0,tR=-30,hL=(104,-18),hR=(70,-8),eL=1.,eR=1.,sk=-10,fw=.28,ls=.70,c1=-40,c2=-58)
def stump(S,t,d=.80,x=None,y=None,rot=0.):
    """the broken tower of scene 10, before the lower left of the tear, as there"""
    x=SX if x is None else x; y=FLY-4 if y is None else y; s=600./1584.
    with S.group(keep=True) as m: S.sprite(S.sq,0,-1,sx=1912/8,sy=1076/8)
    with S.group(mask=m['tex']):
        for n in('back','front'): S.sprite(f'assets/cut/s10/tower_{n}.png',x,y,scale=s,rot=rot,anchor=(.5,.245),tint=(d*1.05,d*.90,d*1.04),contrast=1.05,sat=.9,shadow=.5,shadow_off=(8,10),shadow_blur=16)
# ------------------------------------------------ they wait
def waiting(S,p,near,pale=0.,over=False):
    """six dark shapes, each clear of the next: everything that is to come. near 0..: they come; pale: lost in the light. over: only what already leans out over the torn edge"""
    z=1+near*(.55 if not over else .55); zn=1+near*1.25; pn=1+near*.30; X=lambda x:TX+x*z; Y=lambda y:TY+(y-100)*z+100; XN=lambda x:TX+x*pn; L_=np.array([.95,.88,1.02]); far,mid,close_=(tuple(np.array(c)*(1-pale)+L_*pale) for c in((.40,.24,.66),(.22,.09,.44),(.085,.025,.19))); f=lambda c:dict(flat=1.,flatcol=c,edge=0.,rim=0.,shadow=0.); w=lambda s:1.4*math.sin(p*1.7+s); W=skia.Paint(Color4f=skia.Color4f(1,1,1,1),AntiAlias=True)
    if not over: behind_(S,p,z,X,Y,far,mid,f,w,W)
    # the fan of arms
    fx,fy=72,258; FXN,FYN=TX+fx-26*min(near,1.),TY+fy; zh,zn=zn,1+.62*near
    for i in range(7): a=math.radians(-78+i*26+w(i)); r=112.; TR.hand(S,FXN+r*zn*math.sin(a),FYN-r*zn*math.cos(a),104*zn,n=5,spread=.45,rot=math.degrees(a),wrist=.9,**f(close_))
    def disc(c): c.drawCircle(0,0,50,W); q=skia.Path(); q.moveTo(-44,20); q.lineTo(44,20); q.lineTo(90,890); q.lineTo(-90,890); q.close(); c.drawPath(q,W)
    if not over: S.draw2d(disc,key='s09disc3',w=200,h=1800,x=FXN,y=FYN,sx=zn,sy=zn,**f(close_))
    # horns
    if not over: S.sitter.draw(TX+252-18*min(near,1.),TY+462,390*(1+.50*near),t=p,pose=dict(head=w(1)*2,armR=-30),face='waiting',seed=11,**f(close_))
    # the giant hand, over him
    zn=zh; hx,hy=-236,-100; r=33+w(2)*1.5-26*min(near,1.); HXN,HYN=XN(hx),TY+hy+40*near
    if not over: S.draw2d(lambda c:c.drawRect(skia.Rect.MakeLTRB(-50,0,50,900),W),key='s09arm',w=120,h=1900,x=HXN-math.sin(math.radians(r))*180*zn,y=HYN+math.cos(math.radians(r))*180*zn,rot=r,sx=zn,sy=zn,**f(close_))
    TR.hand(S,HXN,HYN,360*zn,n=5,spread=.95,rot=r,wrist=1.1 if not over else .1,**f(close_))
def behind_(S,p,z,X,Y,far,mid,f,w,W):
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
cling=K(hx=-8,hy=40,lean=-6,head=-16,crest=-22,fL=(30,2),fR=(-46,5),tL=0,tR=0,eL=1.,eR=-1.,sk=-4,fw=.16,ls=.88,c1=-20)
heap=K(hx=-10,hy=88,lean=44,head=-16,crest=26,fL=(30,2),fR=(-78,4),tL=0,tR=-30,hL=(104,-24),hR=(66,-10),eL=1.,eR=1.,sk=-10,fw=.28,ls=.70,c1=-40,c2=-58)
shrink=acts.pose(cling,hx=-16,hy=84,lean=20,head=16,crest=20,fL=(26,2),fR=(-66,5),fw=.26,ls=.70,c1=-30)
DOWN,UP,COME=T5+.375,T5+.75,T5+1.625                           # he is down; he has pulled himself up on the Compass; they come
def wait(S,t,G):
    p=step(t); u=t-T5; near=pick(p,[(0,0.)]+[(COME+i/8,v) for i,v in enumerate((.06,.11,.13,.30,.55,.9,1.3,1.8))]); pale=pick(p,[(0,1.),(T5+.375,.86),(T5+.5,.6),(T5+.625,.3),(T5+.75,0.)]); wh=smooth(prog(t,DUR-.46,DUR-.12)); z=1.17; cy=104.; hit=9*math.exp(-(t-DOWN)*8)*(t>=DOWN); sh=(hit*math.sin(t*67),hit*math.cos(t*59)); S.shake=sh; S.camera(0,cy,0,z); S.sun=(.5,.5); fl,fu=sheet(S,t,G,TL(t),.72)
    with S.group(keep=True) as F:
        TR.flames(S,TX,TY-30,TRR*2.15,t,1.,min(1.,wh))
        if pale<1: waiting(S,p,near,pale)
    TR.tear(S,TX,TY,TRR,t,behind=F,reach=2.7,arc=0.,ring=0.,amb=(.74,.66,.70),spill=1.2)
    if near>.2: waiting(S,p,near,over=True)                     # hands come over the torn edge, larger with every pose
    stump(S,t,.80); at=dict(dim=(.96,.86,.92),light=(.8,-.55),lit=1.0,shade=.5,hot=(1.35,.80,1.35),cool=(.40,.28,.55))
    if p<DOWN-1e-6:                                             # he falls across the light, from the upper right
        x,y,ro=pick(p,[(0,(300.,-70.,-64.)),(T5+.125,(110.,120.,-44.)),(T5+.25,(-90.,310.,-22.))]); S.camera(x,y-190,0,z,ro); S.shake=(x*z,(y-190-cy)*z); q=acts.pose(acts.blown,x=x,c1=-70+20*math.sin(p*9))
        Ac.actor(S,t,x,y,q,h=372.,face=SH[0],swap=SH[1],flip=True,front='L',capes=((q['c1'],1.,.90),),wind=1.,wave=1.,**grip(S,q,-40,.80),**at); S.camera(0,cy,0,z); S.shake=sh
    else:
        # he, small, from the side: he pulls himself up on the Compass, clings to it and stares; when they come he shrinks behind it
        q,_,(fc,sw),held=beat(p,[(T5,dict(heap,x=HEX,y=FLY),True,SH),(UP,dict(cling,x=HEX,y=FLY),True,SH,2),(COME+.125,dict(shrink,x=HEX,y=FLY),True,SH,2)]); q=acts.wob(p,q,.35); x,y=q['x'],q['y']; dn=.0 if p<COME else .22*min(1.,(p-COME)*4)
        if p<UP-1e-6: pt=(x+18,y+6); tl_=-100.; q=dict(q,gL=80.); kw=dict(gripL=False,gripR=False,hold=None); lying(S,pt,tl_,.80)
        else:
            tl_=-46. if p<UP+.12 else -14.; pt=(x+44,y+4); a=Wd.HA+math.radians(tl_); L=math.hypot(855,2523)*Wd.CS*.80; on=lambda k:(pt[0]-L*k*math.cos(a)-x,pt[1]+L*k*math.sin(a)-y); q=dict(q,hL=on(.84-dn),hR=on(.64-dn),gL=10.,gR=10.); kw=dict(gripL=True,gripR=True,hold=('front',lambda f: acts.compassM(S,pt,tl_,.80,open_=2)))
        Wd.contact(S,x,y,190 if p>=UP else 260,30,.6); Wd.contact(S,pt[0],pt[1],50,12,.6)
        Ac.actor(S,t,x,y,q,h=372.,face=fc,swap=sw,flip=True,front='L' if p>=UP else 'LR',capes=((q['c1'],1.,.80),),wind=.5,wave=.5,**kw,**at)
    S.post.update(vig=.38*(1-wh),vcol=(.22,.14,.24),bloom=.24+.3*wh,paper=.28*(1-wh),grain=.022*(1-prog(t,DUR-.3,DUR-.14)),fade=wh,fcol=(0xED/255,0xE3/255,1.),sharpen=.12)
def draw(S,t,G):
    if t<T2: close(S,t-T1+16.375)
    elif t<T3: floor(S,t)
    elif t<TB: sky(S,t,G)
    elif t<T5: whole(S,t,G)
    else: wait(S,t,G)
