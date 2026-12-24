"""s09, version 2: the new shots after the hole.
  T1 16.375 close()    his face: the gold goes out
  T2 19.0   floor()    something is behind the page: a horned face, a clawed hand; he presses them down
  T3 23.5   sky()      they push up behind the painted sky, all at once; the skin cracks. TB 25.375 it bursts: burst() in scene.py
  T4 26.125 whole()    the whole page, the tear (kit/tear.py), he is thrown across it
  T5 28.75  wait()     he on the broken tower, seen from behind; they stand in the light and wait; 30.5 they come; white"""
import numpy as np, math, skia
from kit import *
from kit.page import *
from kit import tear as TR
import world as Wd, macro, loose, acts, actor as Ac
T1,T2,T3,TB,T4,T5,DUR=16.375,19.0,23.5,25.375,26.125,28.75,31.5
K=lambda **k:k
SH=('shock',dict(eyes='own',brows='wild',mouth='o')); WO=('worry',dict(eyes='own',brows='sad',mouth='wobble'))          # own: his own eyes, white with a large dark pupil (assets/cut/s09/eyes_own.png)
CAST='assets/cut/cast/'; HORN=CAST+'sitter/head.png'; WING='assets/cut/s13/raw/wing_m.png'
def setup(S):
    S.fool.parts['eyes']['faces']['own']='../../s09/eyes_own.png'; S.kingP=Puppet(S,Ac.KD); S.gown=S.tex(Ac.KD+'/gown.png'); S.kingP.parts['eyes']['faces']['own']='../eyes_own.png'
    S.foolb=Puppet(S,'assets/cut/s12/fool_back'); S.sitter=Puppet(S,CAST+'sitter'); S.whome=Puppet(S,CAST+'whome'); [S.tex(q) for q in(HORN,WING,CAST+'worrier/wingL.png')]
def beat(p,B,mv=3):
    """held poses for the actor: B = [(t, pose, faces right?, face[, poses it takes])]. A small wind-up, arrive, hold. Turning round is a snap in the middle of the move"""
    i=max([k for k,b in enumerate(B) if p>=b[0]-1e-6] or [0]); b=B[i]; a=B[i-1] if i else b; n=b[4] if len(b)>4 else mv; k=round((p-b[0])*8)+1; u=1. if i==0 or k>=n else k/n
    turn=a[2]!=b[2]; e=1. if u>=1 else (max(.45,u*u*(3-2*u)) if turn else -.12 if (k==1 and n>=3) else u*u*(3-2*u)); q=acts.mix({**b[1],**a[1]},{**a[1],**b[1]},e) if e<1 else dict(b[1]); return q,b[2],b[3],(max(0,(k-n)/8.) if u>=1 else 0.)
# ------------------------------------------------ close: the gold goes out
def close(S,t):
    p=step(t); S.camera(0,0,0,1); S.sun=(.5,.9); w=12.7*1.; q=(-20.,-60.)
    Wd.sky(S,t,q,dict(stars=9.,hours=-20.,sun=31.,band=-20.,dragon=205.,black=7.,face=0.),k=2.75,dim=.42,dragon=0.)
    S.shader('vec4 image(vec2 p){ float r=length(p*vec2(.75,1.)); return vec4(.030,.012,.050,clamp(.30+.42*smoothstep(.35,1.25,r),0.,.80)); }',{})
    on=smooth(prog(t,16.375,16.6)); k=.85+.08*math.sin(t*9.)+.05*math.sin(t*23.); gone=p>=17.25-1e-6
    h=5300.; s=h/3130.; ro=9.; x,y=-150.,455.; r=math.radians(ro); nx,ny=0.,-(3130-610)*s; X=x-(math.cos(r)*nx-math.sin(r)*ny); Y=y-(math.sin(r)*nx+math.cos(r)*ny)
    fc,sw=(('mad',None) if not gone else SH); pose=add(dict(head=5 if not gone else -3,crest=pick(p,[(0,14),(17.25,-34),(17.375,-18),(17.5,-24)]),earL=0,earR=0),dangle(t,.45)); hd=('armL','foreL','handL','tasA'); em=pick(p,[(0,1.0),(17.0,.10),(17.125,.9),(17.25,.1)])
    kw=dict(t=t,pose=pose,flip=True,rot=ro,show=('robe','crown'),seed=5,rim=0.,edge=1.,jitter=.5)
    with S.group(keep=True) as g:
        M=S.fool.draw(X,Y,h,face=fc,swap=sw,hide=hd,tint=(.80,.68,.66),parts_fx=dict(crown=dict(glint=.3)),**kw)
    g['tex'].build_mipmaps(); S.shader(Ac.INK,dict(g=g['tex'],px=(1/S.RW,1/S.RH),Ld=(.15,.98),w=3.2*S.ss,lit=.55*k,sh=.45,hot=(1.0,.55,1.35),cool=(.50,.36,.58),inkc=(.085,.045,.05),mul=(1.,1.,1.)))
    with S.group(mask=g['tex'],blend='add'): S.shader('uniform float k; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.-170.,-p.y*540.-620.); float r=length(q*vec2(1.25,1.)); vec3 c=mix(vec3(.46,.22,1.),vec3(.08,.62,1.),smoothstep(.35,.8,.5+.5*sin(q.x*.006+1.2+.5*sin(T*2.)))); c=mix(c,vec3(1.,.22,.68),smoothstep(.45,1.,.5+.5*sin(q.x*.005-2.2))); float st=.80+.20*sin(atan(q.x,-q.y)*46.+T*2.); return vec4(c*k*exp(-r/430.)*1.05*st,1.); }',dict(k=.80*k))
    # the eyes last: no coloured light lies on them
    only=[n for n in S.fool.parts if n!='eyes']
    if gone:
        S.fool.draw(X,Y,h,swap=dict(eyes='own'),hide=only,tint=(1.06,1.03,1.08),**kw)
    if p<17.5-1e-6: S.fool.draw(X,Y,h,swap=dict(eyes='goldwide'),hide=only,tint=(1.15,1.,.55) if em>.5 else (.50,.40,.26),parts_fx=dict(eyes=dict(emit=em*.55) if not gone else dict(dissolve=.35 if p<17.375 else .68,dissolve_col=(1.6,1.0,.3))),**kw)
    # the thread of light itself, before his face
    S.shader('uniform float k; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.-470.,-p.y*540.); float w=11.+3.*sin(q.y*.01-T*9.); float a=exp(-pow(abs(q.x)/w,1.5)); vec3 c=mix(vec3(.52,.28,1.),vec3(.12,.9,1.),smoothstep(.3,.9,.5+.5*sin(q.y*.013-T*11.))); float cr=exp(-pow(abs(q.x)/(w*.30),2.)); return vec4((c*a+vec3(.95,.9,1.1)*cr)*k,1.); }',dict(k=.5*k),blend='add')
    # the gold falls from his eyes like leaf
    if t>17.0:
        g_=np.random.default_rng(12).random((46,6)); e=[S.fool.point(M,'eyes',*v) for v in((145,175),(459,180))]; b=17.02+.5*g_[:,0]; a=t-b; m=(a>0)&(a<1.3); i=np.arange(46)%2; P=np.array(e)[i]+np.stack([(g_[:,1]-.5)*110+30*np.sin(a*7+g_[:,2]*6)*np.clip(a,0,1),(g_[:,3]-.3)*60+40*a+520*a*a],1); sz=np.stack([9+15*g_[:,4],(6+10*g_[:,5])*(.35+.65*np.abs(np.sin(a*9+g_[:,2]*6)))],1)
        if m.any(): S.points(P[m]+5,sz[m],(.05,.02,.04,.35),rot=(g_[m,2]*360+a[m]*200),img=S.sq); S.points(P[m],sz[m],np.stack([1.15-.4*g_[m,5],.78-.3*g_[m,5],.24*np.ones(m.sum()),np.ones(m.sum())],1),rot=(g_[m,2]*360+a[m]*200),img=S.sq)
    S.post.update(vig=.45,vcol=(.20,.12,.20),bloom=.42,paper=.35)
# ------------------------------------------------ floor: he presses them down
FX,FY=440.,20.; CX_,CY_=-470.,70.                                # where the horned face and the clawed hand come up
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
kneel=K(hx=-6,hy=62,lean=20,head=18,crest=8,fL=(40,2),fR=(-70,4),tL=0,tR=-20,hL=(112,-150),hR=(-34,-128),eL=1.,eR=-1.,sk=-6,fw=.22,ls=.78,c1=-22,c2=-38)
back_=acts.pose(kneel,lean=-10,head=-4,crest=-26,hL=(112,-262),hR=(-84,-256),eL=1.,eR=-1.,c1=-10,c2=-24)
leap=K(hx=0,hy=16,lean=46,head=-10,crest=-30,fL=(-34,-46),fR=(-118,-30),tL=30,tR=40,hL=(150,-206),hR=(132,-168),eL=-1.,eR=-1.,sk=-40,fw=.20,ls=.88,c1=-78,c2=-100)
pressA=K(hx=-6,hy=52,lean=52,head=-14,crest=-20,fL=(-10,2),fR=(-96,4),tL=0,tR=-24,hL=(172,-190),hR=(136,-160),eL=-1.,eR=-1.,sk=-20,fw=.22,ls=.80,c1=-52,c2=-70)
pressB=acts.pose(pressA,hx=2,hy=66,lean=66,head=-6,crest=10,hL=(176,-128),hR=(136,-104),c1=-38,c2=-54)
B1=[(T2,dict(kneel,x=-330.,y=372.),True,SH),
    (19.875,dict(back_,x=-345.,y=372.),True,SH,2),
    (20.375,dict(leap,x=-60.,y=330.),True,WO,3),
    (20.75,dict(pressA,x=60.,y=352.),True,WO,1),
    (20.875,dict(pressB,x=60.,y=352.),True,WO,3),
    (22.0,dict(back_,x=40.,y=372.),False,WO,2),
    (22.375,dict(leap,x=30.,y=340.),False,WO,3),
    (22.75,dict(pressA,x=-90.,y=372.),False,WO,1),
    (22.875,dict(pressB,x=-90.,y=372.),False,WO,3)]
def floor(S,t):
    p=step(t); li=.42+.10*math.sin(t*13)*math.sin(t*5); S.camera(0,0,0,1); zm=1.02; pan=(0.,-52.); press=.27; a=(150*press*.6-pan[1])*zm; ty=a/(1+.2*a/540); tx=0.
    S.shader(macro.SRC,dict(hub=S.hub,vel=S.vel,drawn=S.vel,press=press,hr=19.,hair=1.,rip=0.,rw=0.,li=li,zm=zm,pan=pan,dk=.24))
    # what pushes: 1 = the horned face on the right, 2 = the clawed hand on the left, and the lump that runs from one to the other
    a1=keys(p,[(19.625,0),(19.75,.45),(20.0,1.),(20.75,1.),(20.875,.72),(21.0,.40),(21.125,.16),(21.25,.0)]); a2=keys(p,[(21.625,0),(21.75,.45),(22.0,1.),(22.75,1.),(22.875,.72),(23.0,.40),(23.125,.16),(23.25,0)])
    u=prog(p,19.125,19.625); v=prog(p,21.25,21.75)
    def things():
        if a1>0: horned(S,FX,FY,560*(.90+.10*a1),7+3*math.sin(p*9),a1)
        if a2>0: TR.hand(S,CX_+20,CY_+40,560*(.9+.1*a2),n=5,spread=1.05,claw=1.,rot=-14+3*math.sin(p*8),wrist=.9,opacity=a2)
        if 0<u<1: x,y=path(u,[(tx+30,ty),(200,150),(FX,FY)]); lump(S,x,y,.85,210,140,20)
        if 0<v<1: x,y=path(v,[(FX,FY),(180,-170),(-160,-190),(CX_,CY_)]); lump(S,x,y,.85,210,140,-10)
        if t>23.125: lump(S,120+60*(p-23.125)*8,-240,.8,200,130,0); lump(S,560,190-50*(p-23.125)*8,.8,170,150,0)          # they do not stop
    TR.bulge(S,things,1.,height=1.0,crack=.25*smooth(prog(t,22.,23.)),wrinkle=.7,hatch=.55,thin=.6,detail=1.5)
    S.shader('uniform vec2 h; uniform float k; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.-h.x,-p.y*540.-h.y); float y=-q.y; float w=6.*(1.+y*.0012); float a=exp(-pow(abs(q.x)/w,1.5))*smoothstep(-6.,26.,y); vec3 c=mix(vec3(.52,.28,1.),vec3(.12,.9,1.),smoothstep(.3,.9,.5+.5*sin(y*.013-T*11.))); float cr=exp(-pow(abs(q.x)/(w*.30),2.))*smoothstep(-6.,26.,y); return vec4((c*a+vec3(.95,.9,1.1)*cr)*k,1.); }',dict(h=(tx,ty),k=.30),blend='add')
    q,fl,(fc,sw),held=beat(p,B1); x,y=q['x'],q['y']; h=880.; k=h/372.; w=math.exp(-held*2.2); q=acts.wob(p,q,.55 if q['lean']>40 else .25); q=mirror(q) if not fl else q
    for f in 'LR': Wd.contact(S,x+(1)*q['f'+f][0]*k,y+6+min(q['f'+f][1],0)*0,190,52,.55 if q['f'+f][1]>-10 else .25)
    Wd.contact(S,x+q['hx']*k,y+4,430,96,.42)
    Ac.actor(S,t,x,y,q,h=h,face=fc,swap=sw,flip=fl,front='LR',capes=((q['c1'],1.,.90),(q['c2'],.76,.76)),wind=.35,wave=.35,dim=(.96,.88,.86),light=(-.6,-.8),lit=.22,shade=.45,hot=(1.0,.80,.55),cool=(.46,.34,.56),seed=2)
    S.post.update(vig=.46,vcol=(.24,.15,.16),bloom=.40,paper=.35)
def mirror(q):
    """a pose written for facing right, turned to the left"""
    r=dict(q); m=lambda v:(-v[0],v[1])
    for a in('fL','fR','hL','hR'): r[a]=m(q[a])
    for a in('hx','lean','sk','c1','c2'): r[a]=-q[a]
    for a in('head','crest'): r[a]=q[a]
    r['eL'],r['eR']=-q['eL'],-q['eR']; return r
# ------------------------------------------------ sky: all of them at once
def sky_cam(T): return 0.,keys(T,[(T3,-88.),(TB,-88.),(TB+.6,-80.)]),keys(T,[(T3,1.20),(TB,1.20),(TB+.12,1.28,ease_out),(T4,1.22)])
cower=K(x=-96,hx=-4,hy=34,lean=-12,head=-30,crest=-30,fL=(40,2),fR=(-44,5),tL=0,tR=0,hL=(66,-300),hR=(-78,-150),eL=1.,eR=-1.,sk=-6,fw=.16,ls=.90,c1=-20,c2=-36,cl=-66,gf=.80,op=22)
stand=K(x=-104,hx=0,hy=6,lean=-4,head=-8,crest=-8,fL=(27,1),fR=(-19,4),tL=0,tR=0,hL=(58,-190),hR=(-60,-176),eL=1.,eR=-1.,sk=2,fw=.06,ls=.98,c1=-12,c2=-20,cl=-60,gf=.80,op=22)
B2=[(T3,stand,True,SH),(24.25,cower,True,SH,3)]
def pushers(S,p):
    a=lambda t0: keys(p,[(t0,0),(t0+.125,.5),(t0+.375,1.)]); w=3*math.sin(p*7)
    k=a(23.5); 
    if k>0: horned(S,470,-110,390*(.9+.1*k),8+w,k)
    k=a(23.75)
    if k>0: S.sprite(CAST+'worrier/wingL.png',-520,-150,h=560*(.9+.1*k),rot=-14-w,opacity=k)
    k=a(24.0)
    if k>0: TR.hand(S,20,-345,470*(.9+.1*k),n=8,spread=1.25,claw=.5,rot=180+w*.6,wrist=1.,opacity=k)
def sky(S,t,G):
    p=step(t); cx,cy,z=sky_cam(t); S.camera(cx,cy,0,z); S.sun=(.5,.5); q0,dy=G['world_pic'](S,12.7,1.22); G['night'](S,12.7,q0,.35)
    ck=smooth(prog(t,24.625,25.2)); tr=ck*(1.5+1.5*prog(t,24.9,TB)); S.shake=(tr*math.sin(t*67),tr*math.cos(t*59)); S.camera(cx,cy,0,z)
    TR.bulge(S,lambda: pushers(S,p),1.,height=1.0,crack=ck,wrinkle=.7,hatch=.45,thin=1.,detail=1.4)
    Wd.tower(S,12.7,0,1.,'back',shaft=False)
    q,fl,(fc,sw),held=beat(p,B2); q=acts.wob(p,q,.4 if t>24.25 else .15); x=q['x']; Wd.contact(S,x-4,113,200,30,.55)
    for d in 'LR': Wd.contact(S,x+q['f'+d][0],115+q['f'+d][1],46,11,.6)
    # he holds the Compass, half open, low at his side and nearly level, as in the burst that follows (standing upright beside him it was a letter A)
    a=Wd.HA+math.radians(q['cl']); L=math.hypot(855,2523)*Wd.CS*.72; hold=('front',lambda f: G['compassM'](S,(f['R'][0]+q['gf']*L*math.cos(a),f['R'][1]-q['gf']*L*math.sin(a)),q['cl'],.72,open_=q['op']))
    Ac.actor(S,t,x,114.,dict(q,gR=20.),face=fc,swap=sw,flip=fl,front='L',gripR=True,hold=hold,capes=((q['c1'],1.,.90),(q['c2'],.76,.76)),wind=.4,wave=.4,dim=(1.,.95,.90),light=(.1,-.99),lit=.35,shade=.35,hot=(1.0,.70,.9),cool=(.46,.34,.56))
    Wd.tower(S,12.7,0,1.,'front'); S.post.update(vig=.42,vcol=(.30,.20,.24),bloom=.40)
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
def his_circle(S,t,hot=1.):
    """the great gold circle burns, then breaks into arcs"""
    b=smooth(prog(t,T4+.15,T4+.6)); R=np.random.default_rng(3).random((14,3))
    for i in range(14):
        a0=-90+i*360/14.; gap=b*(.3+4.*R[i,0]**2); o=b*(R[i,1]-.5)*12; Wd.ring(S,np.array(Wd.CP)+np.array([math.cos(math.radians(a0+13)),math.sin(math.radians(a0+13))])*o,1000.,a0+gap,a0+360/14.-gap*.6+(.3 if b<=0 else 0),6.2,1.5*hot*(1-b)+.62*b,1.,col=(1.35-.35*b,.95-.31*b,.40-.18*b))
def TL(t): return (t-T4-.15)*.72                                 # the clock of the leaves
def opening(t): return keys(t,[(T4,.30),(T4+.70,1.,ease_out)])
def whole(S,t,G):
    p=step(t); u=t-T4; sh=9*math.exp(-u*3.2); S.shake=(sh*math.sin(t*67),sh*math.cos(t*59)); S.camera(0,80,0,TR_VK); S.sun=(.5,.46)
    tl=TL(t); fl,fu=sheet(S,t,G,tl,keys(t,[(T4,.96),(T4+1.2,.80)])); his_circle(S,t)
    T=TR.tear(S,TX,TY,TRR,t,open=opening(t),reach=2.7,arc=smooth(prog(t,T4+.35,T4+1.1)),ring=0.,amb=(.86,.80,.78),spill=1.1)
    stump(S,t,.42); S.leaf.fly(S,tl,fl,fu,dark=.25,rib=.42,clear=(0.,80.,430.,430.))
    # he: thrown up out of the middle and across the light, one slow turn, down on what is left of the tower
    k=prog(p,T4,T4+1.75); x=lerp(230,-150,k); y=lerp(-60,452,k)-1250*k*(1-k); rot=-18-342*smooth(k)
    if k<1:
        S.camera(x,y,0,TR_VK,rot); S.shake=((x-0)*TR_VK+S.shake[0],(y-80)*TR_VK+S.shake[1]); q=acts.pose(acts.blown,x=x,c1=-70+20*math.sin(p*9),c2=-96)
        Ac.actor(S,t,x,y+190,q,h=400.,face=SH[0],swap=SH[1],flip=True,front='L',gripR=True,hold=('front',lambda f: acts.Kg.held(S,t,f['R'],62.,f=.70,sc=.77,open_=20)),capes=((q['c1'],1.,.90),(q['c2'],.76,.76)),wind=1.,wave=1.,dim=(.80,.72,.82),lit=1.0,shade=.5,hot=(1.35,.72,1.30),light=(0.,1.))
        S.camera(0,80,0,TR_VK); S.shake=(sh*math.sin(t*67),sh*math.cos(t*59))
    else: fallen(S,t,-150.,FLY)
    S.post.update(vig=.40,vcol=(.22,.14,.24),bloom=.30,paper=.30,expo=1+.8*math.exp(-u*9))
TR_VK=.4655; FLY=506.                                             # the framing of film 2:28; the floor of the broken tower on the page
heap=K(hx=-10,hy=88,lean=44,head=-16,crest=26,fL=(30,2),fR=(-78,4),tL=0,tR=-30,hL=(104,-18),hR=(70,-8),eL=1.,eR=1.,sk=-10,fw=.28,ls=.70,c1=-40,c2=-58)
def fallen(S,t,x,y): Wd.contact(S,x,y+4,250,36,.6); Ac.actor(S,t,x,y,heap,h=372.,face=SH[0],swap=SH[1],flip=True,front='LR',capes=((-40,1.,.90),(-58,.76,.76)),wind=.3,wave=.3,dim=(.62,.54,.66),light=(0.,-1.),lit=1.1,shade=.7,hot=(1.35,.72,1.30))
def stump(S,t,d=.45,x=0.,y=None):
    """the broken tower of scene 10, low on the page"""
    y=FLY if y is None else y; s=600./1584.
    with S.group(keep=True) as m: S.sprite(S.sq,0,-1,sx=1912/8,sy=1076/8)
    with S.group(mask=m['tex']):
        for n in('back','front'): S.sprite(f'assets/cut/s10/tower_{n}.png',x,y,scale=s,anchor=(.5,.245),tint=(d*1.05,d*.86,d*1.08),contrast=1.05,sat=.8)
# ------------------------------------------------ they wait
def waiting(S,p,near):
    """six dark shapes, each clear of the next: everything that is to come. near 0..: they come"""
    z=1+near*1.2; X=lambda x:TX+x*z; Y=lambda y:TY+(y-100)*z+100; far,mid,close_=(.40,.24,.66),(.22,.09,.44),(.085,.025,.19); f=lambda c:dict(flat=.95,flatcol=c,edge=0.,rim=0.,shadow=0.); w=lambda s:1.4*math.sin(p*1.7+s); W=skia.Paint(Color4f=skia.Color4f(1,1,1,1),AntiAlias=True)
    # the tall one with many wings
    x,y=X(-6),Y(-96)
    for r,h,dy in((66,235,8),(112,215,46),(14,250,-8)):
        for m in(1,-1): S.sprite(WING,x+m*10*z,y+dy*z,h=h*z,rot=m*(r+w(r)),flip=m>0,anchor=(.96,.985),**f(mid))
    def body(c): c.drawCircle(0,-62,25,W); q=skia.Path(); q.moveTo(-15,-42); q.cubicTo(-34,-20,-22,40,-44,420); q.lineTo(44,420); q.cubicTo(22,40,34,-20,15,-42); q.close(); c.drawPath(q,W); c.drawCircle(0,-66,40,skia.Paint(Color4f=skia.Color4f(1,1,1,1),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=6))
    S.draw2d(body,key='s09tall2',w=200,h=900,x=x,y=y,sx=z,sy=z,**f(mid))
    # the pyramid
    def pyr(c):
        for i in range(6): c.drawRect(skia.Rect.MakeLTRB(-190+i*28,120-i*42,190-i*28,420),W)
        c.drawRect(skia.Rect.MakeLTRB(-36,-150,36,-80),W); c.drawRect(skia.Rect.MakeLTRB(-48,-162,48,-148),W)
    S.draw2d(pyr,key='s09pyr2',w=420,h=900,x=X(236),y=Y(40),sx=z*.74,sy=z*.74,**f(far))
    # the fan of arms
    for i in range(7): a=math.radians(-78+i*26+w(i)); r=112.; TR.hand(S,X(-14)+r*z*math.sin(a),Y(226)-r*z*math.cos(a),104*z,n=5,spread=.45,rot=math.degrees(a),wrist=.9,**f(close_))
    def disc(c): c.drawCircle(0,0,50,W); q=skia.Path(); q.moveTo(-44,20); q.lineTo(44,20); q.lineTo(70,420); q.lineTo(-70,420); q.close(); c.drawPath(q,W)
    S.draw2d(disc,key='s09disc2',w=160,h=900,x=X(-14),y=Y(226),sx=z,sy=z,**f(close_))
    # horns
    S.sitter.draw(X(196),Y(452),410*z,t=p,pose=dict(head=w(1)*2,armR=-30),face='waiting',seed=11,**f(close_))
    # the giant hand, over him
    r=33+w(2)*1.5; S.draw2d(lambda c:c.drawRect(skia.Rect.MakeLTRB(-50,0,50,900),W),key='s09arm',w=120,h=1900,x=X(-232)-math.sin(math.radians(r))*190*z,y=Y(-22)+math.cos(math.radians(r))*190*z,rot=r,sx=z,sy=z,**f(close_))
    TR.hand(S,X(-232),Y(-22),380*z,n=5,spread=.95,rot=r,wrist=1.1,**f(close_))
def wait(S,t,G):
    p=step(t); u=t-T5; near=pick(p,[(0,0.),(30.375,.07),(30.5,.18),(30.625,.36),(30.75,.62),(30.875,1.),(31.0,1.6),(31.125,2.4),(31.25,3.4)]); wh=smooth(prog(t,30.6,31.3)); z=1.17; cy=104.; S.camera(0,cy,0,z); S.sun=(.5,.5); fl,fu=sheet(S,t,G,TL(t),.72); his_circle(S,t)
    with S.group(keep=True) as F: TR.flames(S,TX,TY-30,TRR*2.15,t,1.,min(1.,wh*1.0)); waiting(S,p,near)
    TR.tear(S,TX,TY,TRR,t,behind=F,reach=2.7,arc=1.,ring=0.,amb=(.74,.66,.70),spill=1.2)
    if near>.3: waiting(S,p,near)                              # over the torn edge
    stump(S,t,.34)
    # he, small, from behind: his arms hang; when they come, he lifts them
    up=p>=30.375; x,y=-206.,FLY+4; pose=dict(armL=14,foreL=8,armR=-20,foreR=-14,head=-4 if not up else 6,torso=0 if not up else -5,h_compass=70) if not up else dict(armL=70,foreLo=60,armR=-62,foreR=-60,head=8,torso=-5,h_compass=60)
    Wd.contact(S,x,y+2,150,24,.6)
    with S.group(keep=True) as g: S.foolb.draw(x,y,318.,t=t,pose=add(pose,dangle(t,.7)),show=('robe','crown','compass')+(('openL',) if up else ()),seed=4,edge=.9,tint=(.86,.66,.76),shadow=.3)
    S.shader(Ac.INK,dict(g=g['tex'],px=(1/S.RW,1/S.RH),Ld=(.55,-.70),w=1.7*S.ss,lit=1.15,sh=.75,hot=(1.35,.80,1.35),cool=(.40,.28,.55),inkc=(.075,.035,.05),mul=(1.,1.,1.)))
    S.post.update(vig=.38*(1-wh),vcol=(.22,.14,.24),bloom=.24+.3*wh,paper=.28*(1-wh),grain=.022*(1-prog(t,30.9,31.2)),fade=smooth(prog(t,30.8,31.36)),fcol=(0xED/255,0xE3/255,1.),sharpen=.12)
def draw(S,t,G):
    G=dict(G,compassM=acts.compassM)
    if t<T2: close(S,t)
    elif t<T3: floor(S,t)
    elif t<TB: sky(S,t,G)
    elif t<T5: whole(S,t,G)
    else: wait(S,t,G)
