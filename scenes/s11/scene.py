"""s11 THE TOWN BESIEGED. One painted set, four gags read left to right, then a red sun.
All positions are given as seen in the last, wide frame (camera 0,0, zoom 1)."""
import os,sys,math; H_=os.path.dirname(os.path.abspath(__file__)); R_=os.path.dirname(os.path.dirname(H_)); sys.path[:0]=[H_,os.path.join(R_,'scenes','t_drolleries'),R_]
from kit import *
from kit.page import leaves
import numpy as np, skia, moves as dm
DUR=17.0; P='assets/plates/s11/'; C='assets/cut/s11/'; K='assets/cut/cast/'; sin,cos,pi=math.sin,math.cos,math.pi
import importlib.util as _u
def _mod(n,f): s=_u.spec_from_file_location(n,os.path.join(R_,f)); m=_u.module_from_spec(s); s.loader.exec_module(m); return m
vm=_mod('s11_vil','scenes/t_villagers/moves.py'); hh=_mod('s11_hh','scenes/t_heavenhell/moves.py')
def setup(S):
    for n in('snail','rabbit','rabbit_horn','rabbit_spear','sitter','sol_red','sol_green','vil_yellow','vil_pointer','vil_overseer'): setattr(S,n,Puppet(S,K+n))
    S.painter=Puppet(S,K+'painter_rig'); S.mar=Puppet(S,'assets/cut/fool/marotte_short'); S.fool=Puppet(S,'assets/cut/fool/motley')
    for f in('sky_day','sky_dusk','ground','town','castle','jround','middle','sun'): S.tex(P+f+'.png')
    for f in('easel_back','easel_A','easel_B','babel','splat','eye_white','eye_pup','eye_shut','eye_lid'): S.tex(C+f+'.png')
FLOW=['redflower','pinkfl1','orangeflower','pinkfl2','redflower','trumpet']
# ------------------------------------------------ light and camera
def dusk(t): return ramp(t,13.7,15.7)
def gz(y): return lerp(300,-150,clamp((y-215)/330,-.3,1.4))       # the ground is a plane: how deep a foot at height y stands
CAM=[(0,(-700,150,1.50)),(1.2,(-700,150,1.50)),(3.0,(-640,163,1.66)),(4.4,(-560,163,1.68)),(5.15,(-545,-62,1.74)),(7.5,(-582,-92,2.0)),(7.95,(-582,-92,2.02)),(8.6,(562,152,1.58)),(11.55,(568,158,1.68)),(12.6,(0,0,1.)),(17,(0,0,1.))]
def cam(t): return keys(t,CAM,smoother)
FOC=[(0,(-800,260,430)),(1.4,(-800,215,430)),(4.4,(-560,215,430)),(5.0,(-560,-80,330)),(7.9,(-590,-90,300)),(8.5,(590,195,430)),(11.7,(590,195,430)),(12.4,(40,-60,900)),(12.9,(40,-60,900)),(13.4,(-60,330,430)),(14.2,(-60,330,430)),(15,(0,-60,1500)),(17,(0,-60,1500))]   # where the light falls
LIT=[(0,0),(.5,0),(1.6,1),(11.9,1),(12.6,.25),(13.0,.3),(13.4,.75),(14.0,.75),(14.6,0),(17,0)]
def FX(t,near=1.,**k):
    """near 0..1: how black it goes when the sun stands behind it"""
    d=dusk(t); return dict(flat=d*(.55+.40*near),flatcol=(.24-.17*near,.065-.035*near,.10-.045*near),**k)
SPOT='''uniform vec2 c; uniform float r; uniform float k; uniform float d;
vec4 image(vec2 p){ vec2 q=(p-c)/vec2(1.25,1.); float a=smoothstep(r*1.35,r*.45,length(q)+.10*(fbm(p*2.2)-.5)); vec3 lo=mix(vec3(1),vec3(.50,.53,.70),k), hi=mix(vec3(1),vec3(1.10,1.05,.96),k); vec3 m=mix(lo,hi,a); m=mix(m,vec3(1.),d); return vec4(m,1.); }'''
GLOW='''uniform vec2 c; uniform float r; uniform float k;
vec4 image(vec2 p){ float d=length(p-c)/r; float g=exp(-pow(max(d-.82,0.)*1.05,1.)*1.5); vec3 col=mix(vec3(.62,.05,.03),vec3(1.0,.42,.12),exp(-max(d-1.,0.)*2.2)); return vec4(col*g*k,0.); }'''
def spot(S,t):
    x,y,r=keys(t,FOC); px,py=S.project(x,y,150); k=keys(t,LIT); S.shader(SPOT,dict(c=(px/540,-py/540),r=r*S.cam[3]/540,k=k,d=dusk(t)),blend='mul')
def contact(S,x,y,w,h=20,k=.42,z=0):
    d=dusk(S.T_)
    if d>.02: n=9; u=np.arange(n)/n; S.points(np.stack([x+x*.16*u,y+130*u],1),np.stack([w*(.85+.5*u),60+0*u],1),np.stack([.06+0*u,.02+0*u,.04+0*u,.34*d*(1-u)],1),z=z)
    S.points([[x,y],[x,y-1]],[[w,h],[w*.62,h*.55]],[(.07,.04,.07,k*.75),(.05,.03,.05,k)],z=z)
# ------------------------------------------------ the set
def back(S,t):
    d=dusk(t); S.sprite(P+'sky_day.png',0,-300,w=2500,z=9000); 
    if d>0: S.sprite(P+'sky_dusk.png',0,-300,w=2500,z=9000,opacity=d)
    sunrise(S,t)
    S.sprite('assets/plates/s02/far3.png',-60,-30,w=2900,anchor=(.5,0),z=4200,flat=.10+.82*d,flatcol=(lerp(.70,.30,d),lerp(.80,.07,d),lerp(.88,.10,d)))
    babel(S,t)
def babel(S,t):
    """the Fool's tower, very far off, and the tear still open over it"""
    d=dusk(t); x,y,w=-262,60,104; f=dict(flat=.42+.50*d,flatcol=(lerp(.42,.20,d),lerp(.56,.045,d),lerp(.74,.08,d))); p=step(t); kk=(1-.45*d)*(1-.92*ramp(t,4.5,4.9)*(1-ramp(t,8.1,8.5))); yt=y-w*1505/509; k=(1+.9*prog(p,13.25,13.5)*(1-prog(p,14.,14.3)))*kk*(.62+.22*sin(p*7.3)+.16*sin(p*13.1))
    S.points([[x,yt+4]],[[260,260]],(.62,.42,1.,.42*k),z=2600,blend='add'); S.sprite(C+'babel.png',x,y,w=w,anchor=(.5,1),z=2600,**f)
    S.fool.draw(x+27,yt+33,50,t=t,z=2600,flip=True,seed=2,pose=dict(head=-8),flat=.22+.68*d,flatcol=f['flatcol']); S.points([[x-2,yt-34],[x-2,yt-34]],[[80,110],[17,72]],[(.75,.5,1.2,.7*k),(1.5,1.3,1.7,k)],z=2600,blend='add')
def sunrise(S,t):
    p=step(t); u=prog(p,14.,16.); 
    if p<14: return
    e=1-(1-u)**2.4; x=-330*(1-e); y=-60+470*(1-e)-26*sin(min(1,u*1.12)*pi)*(u>.7); k=dusk(t)
    S.shader(GLOW,dict(c=(x/540,-y/540),r=220/540,k=.85*k*e),blend='add')
    S.sprite(P+'sun.png',x,y,w=456,rot=-300*(1-e),screen=True,emit=.10)
def ground(S,t):
    d=dusk(t); ys=np.linspace(212,820,9); q=np.array([[S.project(x,y,gz(y)) for x in np.linspace(-1720,1720,9)] for y in ys]); tn=tuple(lerp(a,b,d) for a,b in((1.,.86),(1.,.24),(1.,.15))); xx=np.linspace(-1,1,9)[None]*1.8; yy=np.linspace(0,1,9)[:,None]
    S.mesh(P+'ground.png',q,screen=True,tint=tn,shade=1-d*(1-np.clip(.22+.95*np.exp(-(xx/1.0)**2),0,1)*(1-.45*yy)))
def plate(S,n,x0,y0,k,z,t,near,**fx): S.sprite(P+n+'.png',x0,y0,scale=1/k,anchor=(0,0),z=z,**{**FX(t,near),**fx})
def middle(S,t): plate(S,'middle',-420,-260,1.6,900,t,.84,shadow=0)
JX,JY,JW=-555,-200,250
def castle(S,t):
    plate(S,'castle',-1250,-560,1.6,270,t,.92,shadow=.25,shadow_blur=14); knights(S,t); S.sprite(P+'jround.png',JX,JY,w=JW,anchor=(0,0),z=260,**FX(t,.95,shadow=.35,shadow_blur=14,shadow_off=(7,8))); snail(S,t)
def town(S,t): plate(S,'town',200,-560,1.6,330,t,.92,shadow=.3,shadow_blur=16,shadow_off=(-6,8))
# ------------------------------------------------ gag 2: the snail and the wall
def padd(*q):
    o={}
    for d in q:
        for k,v in d.items():
            v=tuple(v) if isinstance(v,tuple) else (v,); v=v+(0,0,0,1.,1.)[len(v):]; a=o.get(k,(0,0,0,1.,1.)); o[k]=(a[0]+v[0],a[1]+v[1],a[2]+v[2],a[3]*v[3],a[4]*v[4])
    return o
def climb(p): return p*.9 if p<7 else 6.3 if p<8.4 else 6.3+(min(p,13.9)-8.4)*.3
def snail(S,t):
    p=step(t); c=climb(p); n=math.floor(c); y=240-23*(n+smooth(c-n)); stop=7.<=p<8.4 or p>13.9
    pose=dm.snail_crawl(c/.9,.9) if not stop else {}; k=.62*max(0,1-abs(p-5.375)/.3)+.75*max(0,1-abs(p-7.)/.2)
    look=ramp(p,4.5,5.)*(1-ramp(p,8.4,9.)); pose=padd(pose,dict(neck=-14*look,head=-14*look,eyeL=-26*look,eyeR=-22*look))
    if 5.75<=p<6.75: pose=padd(pose,dict(head=5*sin(p*9),eyeL=9*sin(p*9+1),eyeR=9*sin(p*9)))
    if 7.125<=p<8.4: pose=padd(pose,dict(eyeL=keys(p,[(7.125,34),(7.25,-6),(7.375,12),(7.5,5)],lambda u:u)))
    if p>14.4: pose=padd(pose,dict(neck=-24,head=-22,eyeL=-34,eyeR=-30))
    pose=padd(pose,dm.snail_hide(k)) if k>0 else pose; face=pick(p,[(0,'calm'),(5.125,'shock'),(5.375,'blink'),(5.625,'calm'),(5.875,'happy'),(6.875,'blink'),(7.125,'us'),(7.625,'blink'),(7.75,'us'),(8.5,'happy'),(14.4,'shock')])
    S.M_snail=S.snail.draw(JX+21,y,212,t=t,pose=pose,face=face,flip=True,rot=-90,z=240,seed=1,**FX(t,.95,shadow=.4,shadow_blur=12,shadow_off=(6,7)))
def knights(S,t):
    p=step(t); y=-106; z=262
    for i,(P_,x,h) in enumerate(((S.vil_overseer,-402,172),(S.sol_green,-356,174),(S.vil_yellow,-452,172),(S.sol_red,-494,174))):
        a=(p*1.45+i*.29)%1 if 4.875<p<7.4 else -1; up=(-52*smooth(a/.45) if a<.45 else lerp(-52,38,smooth((a-.45)/.2)) if a<.65 else 38*(1-smooth((a-.65)/.35))) if a>=0 else 0; turn=p>14.4+.125*i
        face='shock' if (p<5.1 or 7.1<p<8.6 or turn) else 'angry' if p<7.1 else 'scared'; po=add(vm.TREMBLE(P_,p) if p<14 else {},dict(armL=up,armR=up*.7,torso=-up*.12)); j=-9*sin(pi*clamp(a)) if a>=0 else 0
        hi=('hat',) if i in(0,2) and p>6.5+.125*i else (); P_.draw(x,y+j+2*sin(p*9+i),h,t=t,pose=po,face=face,flip=not turn,hide=hi,z=z,seed=20+i,**FX(t,.95,shadow=.25,shadow_blur=6,shadow_off=(3,4)))
def missiles(S,t):
    """flowers, then hats, thrown at the snail; three flowers stay on it"""
    p=step(t); r=np.random.RandomState(7); d=dusk(t); rows=[]
    for i in range(20):
        t0=4.875+i*.1+(i%3)*.05; tx,ty=-600+r.uniform(-95,25),r.uniform(-150,70); x0=(-500,-446,-388,-336)[i%4]; u=(p-t0)/.5; L=r.uniform(34,50); sp=r.uniform(-420,420); fx=r.uniform(20,110)
        if u<0: continue
        if u<1: x,y=lerp(x0,tx,u),lerp(-250,ty,u*u)-70*sin(pi*u)
        else: v=p-t0-.5; x,y=tx-fx*min(v,.9),ty-90*v+560*v*v; gy=236+(i*37%30); y=min(y,gy)
        rows.append((FLOW[i%len(FLOW)],x,y,-90+sp*min(u,1.6),L))
    if rows and p>=4.8:
        if p>5.4 and hasattr(S,'M_snail'):
            for i,(pt,a,b,an) in enumerate((('shell',180,60,-150),('neck',150,120,-120),('shell',420,120,-60))):
                if p>5.4+.25*i: q=S.snail.point(S.M_snail,pt,a,b); rows.append((FLOW[(i*2+1)%6],q[0],q[1],an+6*sin(p*4+i),46))
        leaves(S,rows,z=235,shadow=.3,off=(3,5),blur=5,glint=.2,tint=tuple(lerp(1,v,d) for v in(.10,.04,.06)))
    for i,(h,t0,tx,ty,w) in enumerate((('hat_mauve',6.5,-655,-60,58),('hat_grey',6.625,-690,60,58),('hat_straw',6.625,-690,-250,96))):
        u=(p-t0)/.5
        if u<0: continue
        if u<1: x,y=lerp(-446+58*(i==1),tx,u),lerp(-262,ty,u*u if i<2 else u)-(70 if i<2 else 80)*sin(pi*u); ro=460*u if i<2 else 375*u-15
        elif i==2: continue
        else: v=p-t0-.5; x,y=tx-60*min(v,.7),min(240+8*i,ty-80*v+560*v*v); ro=460+70*min(v,1)
        S.sprite(K+h+'.png',x,y,w=w,rot=ro,z=235,**FX(t,.95,shadow=.3,shadow_blur=6,shadow_off=(3,4)))
    if p>=7.125: x,y=S.snail.point(S.M_snail,'eyeL',20,20); S.sprite(K+'hat_straw.png',x,y+3,w=96,rot=-5+4*sin(p*5),anchor=(.5,.74),z=235,**FX(t,.95,shadow=.35,shadow_blur=6,shadow_off=(3,4)))   # the straw hat stays on
# ------------------------------------------------ gag 1: the hunt goes home
def march(p): return keys(p,[(0,-1160),(4.6,-560),(5.4,-500),(5.75,-490)],lambda u:u)
BODY=('body','head','earL','earR','legR','legL','tail','eye','spear')
def hunt(S,t):
    p=step(t); x=march(p); mv=p<5.75; g=402; z=gz(g); h=262; f=FX(t,1.,shadow=.42,shadow_blur=10,shadow_off=(5,8)); fa={**f,'shadow':.2}; late=p>14.5
    w=lambda q:dm.beast_walk(p+q,1.25) if mv else dict(head=2*sin(p*2+q*9),earL=5*sin(p*3+q*5)); bob=-7*abs(sin(2*pi*p*1.25)) if mv else 0; py=g-192; sw=4.*sin(2*pi*(p-.18)*1.25) if mv else 1.4*sin(p*2)
    for dx,w_ in((-385,90),(-190,95),(195,95),(365,95),(0,280)): contact(S,x+dx,g+2,w_,16,.42 if dx else .24,z=z)
    fr=pick(p,[(0,'calm'),(2.5,'front'),(3.,'front_blink'),(3.125,'front'),(3.75,'front_happy'),(4.25,'calm'),(9,'front'),(10,'calm'),(14.375,'front_shock'),(14.75,'calm')])
    S.rabbit_spear.draw(x-385,g-3,h*.95,t=t,pose=w(.3),face='angry' if p<14.4 else 'shock',z=z,seed=5,**f)
    cr=((S.rabbit_spear,195,w(.0),'smug' if p<14.4 else 'shock',6),(S.rabbit,-190,w(.4),fr,3))
    for P_,dx,po,fc,sd in cr: P_.draw(x+dx,g,h,t=t,pose=po,face=fc,hide=('spear',),z=z,seed=sd,**f)
    # the hunter: hands and feet over the pole, belly up
    k=sin(p*13)*(1 if 1.5<p<2.6 or 3.2<p<4.2 else .15); pose=dict(armL=82+3*k,armR=-92+3*k,foreR=-8,legL=-68-4*k,shinL=-10,legR=-74+4*k,shinR=-12,head=16+9*sin(p*3.1)+5*k,torso=6)
    hf=pick(p,[(0,'scared'),(2.,'shock'),(2.6,'scared'),(3.25,'sad'),(3.5,'blink'),(3.625,'sad'),(4.25,'scared'),(14.4,'shock')]); q=S.vil_pointer; M=q.draw(x+168,py+bob+158,400,t=t,pose=pose,face=hf,rot=-90+sw,z=z,seed=8,**f)
    S.sprite(C+'pole.png',x+4,py+bob,w=540,rot=.8*sin(p*5),z=z,**FX(t,1.,shadow=.4,shadow_blur=8,shadow_off=(4,8)))
    for pt,pr in(('foreR',(60,190)),('shinR',(70,190))): a=q.point(M,pt,*pr); S.sprite(C+'rope.png',a[0],py+bob,h=42,z=z,**f)
    for P_,dx,po,fc,sd in cr: P_.draw(x+dx,g,h,t=t,pose=po,face=fc,hide=BODY,z=z,seed=sd,**fa)
    S.rabbit_horn.draw(x+372,g+4,h*1.02,t=t,pose=add(w(.2),dm.play(p,'rabbit_horn') if p<14.4 else {}),face='happy' if p<14.4 else 'shock',z=z,seed=4,**f)
# ------------------------------------------------ gag 3: the sitting
def flipx(p,ts):
    """1 .. 0 .. 1 squash while the panel turns on its easel"""
    for a in ts:
        if a<=p<a+.375: return [.62,.10,.72][int((p-a)*8+1e-6)]
    return 1.
def sitting(S,t):
    p=step(t); g=432; z=gz(g); f=FX(t,1.,shadow=.42,shadow_blur=10,shadow_off=(5,8)); sunk=p>14.6
    ex,ey,eh=532,g-14,372; im=pick(p,[(0,'easel_back'),(8.875,'easel_A'),(10.0,'easel_back'),(11.125,'easel_B')]); sx=flipx(p,(8.75,9.875,11.0)); work=10.125<=p<11.0; sh=3*sin(p*40) if work else 0
    [contact(S,ex+a_,ey+b_,w_,11,.5,z=z) for a_,b_,w_ in((-72*sx,0,60),(2,-16,46),(80*sx,0,60))]; S.sprite(C+im+'.png',ex+sh,ey,h=eh,sx=sx,anchor=(.5,1),rot=sh*.4,z=z,**f)
    painter(S,t,p,g,z,f); sitter(S,t,p,g,z,f)
    if p>=10.25:      # the painter gets some of it
        for j,(a,b,r_,c) in enumerate(((385,430,17,(.80,.14,.08)),(432,285,14,(.10,.28,.62)),(494,405,12,(.93,.72,.20)))):
            if p>=10.25+.25*j: q=S.painter.point(S.M_p,'head',a,b); k=1-.9*dusk(t); S.points([q],[[r_*1.5,r_*1.5]],(c[0]*k,c[1]*k,c[2]*k,1),rot=70*j,img=C+'splat.png',z=z)
    a=p-11.375
    if 0<=a<.5: k=[.7,1.,.75,.35][int(a*8)]; X,Y=ex+52,ey-300; S.points([[X,Y],[X,Y],[X,Y]],[[150*k,13],[13,150*k],[46*k,46*k]],(1.6*k,1.35*k,.8*k,1),z=z-5,blend='add')
    if 10.1<=p<11.4:
        r=np.random.RandomState(int(p*8)); n=30; a=r.uniform(-3.2,.1,n); d=r.uniform(50,185,n); col=np.array([(.80,.16,.10,1),(.13,.30,.62,1),(.95,.74,.24,1),(.94,.90,.80,1),(.16,.45,.30,1)])[r.randint(5,size=n)]
        if work: S.points(np.stack([ex+30+np.cos(a)*d,ey-250+np.sin(a)*d*.8],1),np.stack([r.uniform(12,34,n)*(1-.45*(d>120)),r.uniform(12,34,n)*(1-.45*(d>120))],1),col,rot=r.uniform(0,360,n),img=C+'splat.png',z=z-10)
def brush(cv):
    g=skia.Paint(AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap,StrokeWidth=5,Color=0xFF3A2214); cv.drawLine(-46,0,26,0,g); g.setColor(0xFF8A5A2C); g.setStrokeWidth(2.6); cv.drawLine(-46,-.5,26,-.5,g); g.setColor(0xFFD9A93E); g.setStrokeWidth(6.4); cv.drawLine(22,0,32,0,g); g.setColor(0xFFB3241A); g.setStrokeWidth(9); cv.drawLine(34,0,45,0,g)
def painter(S,t,p,g,z,f):
    x=298; H=350; shy=ramp(p,9.75,10.1)-ramp(p,14.4,14.6); act=p<8.625; st=sin(p*5.2)*(.4+.6*(sin(p*1.3)>-.3)) if act else 0; x-=40*shy; look=5 if (p*.8)%1<.3 else -2; turn=p>14.75
    pose=dict(foreR=(-9+13*st) if act else (-30 if p<9.5 else -16 if p<10 else 30),torso=(1.5*sin(p) if act else -3 if p<9.25 else -7),head=(look if act else -6 if p<9.25 else 9 if p<10 else -9 if p<11.2 else (12 if p<11.8 else -4)),pot=2*sin(p*2))
    contact(S,x+4,g,200,20,z=z); S.M_p=M=S.painter.draw(x,g-2,H,t=t,pose=pose,seed=3,z=z,flip=turn,**f)
    if p<10: a=S.painter.point(M,'foreR',318,42); S.draw2d(brush,key='brush',w=110,h=20,x=a[0]+4,y=a[1]-2,z=z,rot=-28+14*st if act else -62,**{**f,'shadow':.2})
def sitter(S,t,p,g,z,f):
    x=806; H=410; lean=ramp(p,8.875,9.1)*.35+ramp(p,9.9,10.1)*.75-ramp(p,11.,11.25)*1.1; face=pick(p,[(0,'vain'),(8.375,'waiting'),(9.125,'shock'),(9.625,'insulted'),(11.125,'pleased'),(12.75,'vain'),(14.5,'shock'),(15.1,'waiting')])
    pose=hh.preen(p)
    if 8.375<=p<8.875: pose=dict(head=8,torso=2,armL=6,foreL=-8,armR=-6,foreR=10)
    if 8.875<=p<9.125: pose=dict(head=10,torso=-2,armL=2,foreL=-4,armR=-6,foreR=6)
    if 9.125<=p<9.625: pose=dict(head=-4,torso=3,armL=34,foreL=-46,armR=-46,foreR=-60,legL=5,legR=-5)
    if 9.625<=p<10: q=sin((p-9.625)*50); pose=dict(head=-9+3*q,torso=3,armL=16,foreL=-26,armR=-10,foreR=10+4*q)
    if 10<=p<11: q=sin(p*41); c=sin(p*29); pose=dict(head=7+3*c,torso=-6,armL=50+13*q,foreL=26+22*c,armR=-20-8*c,foreR=-10,legL=3*q)
    if 11.<=p<12.75: pose=dict(head=-8+2*sin(p*5),torso=2,armL=26 if p<11.75 else 12,foreL=36 if p<11.75 else -6,armR=-10,foreR=16)
    if p>14.5: pose=dict(head=-9,torso=-2,armL=10,foreL=0,armR=-6,foreR=8)
    contact(S,x,g+4,420,26,.34,z=z); contact(S,x,g+4,140,16,.5,z=z); hop=-20*sin(pi*clamp((p-9.125)/.25)) if 9.125<=p<9.4 else 0
    S.sprite(K+'tub.png',x,g+H*.012,w=H*.29,anchor=(.5,1),z=z,**f); M=S.sitter.draw(x-58*lean,g+hop,H,t=t,pose=pose,face=face,z=z,seed=11,rot=-5*lean,**f); S.M_s=M
    if 10<=p<14.5: a=S.sitter.point(M,'foreL',100,330 if p<11 else 262); S.draw2d(brush,key='brush',w=110,h=20,x=a[0]-(14 if p<11 else 0),y=a[1],z=z,rot=(-160+30*sin(p*41)) if p<11 else -112,**{**f,'shadow':.2})
    elif p>=14.5: q=clamp((p-14.5)/.3); S.draw2d(brush,key='brush',w=110,h=20,x=664-10*q,y=282+(g+6-282)*q*q,z=z,rot=-112-60*q,**{**f,'shadow':.2})      # the sun: he lets it fall
# ------------------------------------------------ gag 4: the windows
ZT,ZM,ZC=330,900,260
EYES=[(405,-174,40,0,ZT,12.375),(455,-174,40,0,ZT,12.375),(296,-48,44,0,ZT,12.5),(372,-54,44,0,ZT,12.5),(213,22,32,0,ZM,12.625),(251,20,32,0,ZM,12.625),(-72,12,44,0,ZM,12.75),(-138,12,44,0,ZM,12.75),(-352,-80,40,0,ZC,12.875),(-422,-78,52,0,ZC,12.875),(-495,-80,46,0,ZC,13.),(-861,-452,54,0,ZC,13.125),
 (880,-128,42,0,ZT,12.625),(611,-236,44,0,ZT,12.75),(702,-248,50,0,ZT,12.875),(761,-250,50,0,ZT,12.875),(814,-250,40,0,ZT,13.),(751,-146,58,0,ZT,13.25)]
def eyes(S,t):
    p=step(t); fx_,fy_,_=keys(t,FOC); d=dusk(t)
    for i,(x,y,w,ro,z,t0) in enumerate(EYES):
        a=p-t0; last=i==len(EYES)-1; again=14.875+(i*7%18)*.035<=p<16.375; f=FX(t,.95); 
        if again: f=dict(emit=.55*d,bright=1-.1*d,tint=(1,lerp(1,.62,d),lerp(1,.30,d)))
        S.points([[x,y]],[[w*1.25,w*.95]],(.05,.02,.03,.8*(1-d)),z=z)
        if a<0 or again or (last and .5<=a<1.):
            tx,ty=(0,-60) if again else (fx_,fy_); dx,dy=tx-x,ty-y; n=math.hypot(dx,dy)+1e-6; m=min(1,n/260); lx,ly=dx/n*m,dy/n*m
            if last and .5<=a<1.: lx,ly=(-1,0) if a<.75 else (1,0)
            wd=1.14 if (9.1<p<9.6 or -.25<a<0 or 14.8<p<15.6) else 1.
            if (p*8+i*13)%37<1 and not again: S.sprite(C+'eye_shut.png',x,y,w=w,rot=ro,z=z,**f); continue
            S.sprite(C+'eye_white.png',x,y,w=w*wd,rot=ro,z=z,**f); S.sprite(C+'eye_pup.png',x+lx*w*.13,y+ly*w*.055,w=w*wd,rot=ro,z=z,glint=.5,**f); S.sprite(C+'eye_lid.png',x,y-w*.02*(wd>1),w=w*wd,rot=ro,z=z,**f)
        else: n=0<=a<.125; S.sprite(C+'eye_shut.png',x,y,w=w*(1.28 if n else 1.),rot=ro,sy=.8 if n else 1.,z=z,**f)
# ------------------------------------------------ the Marotte
HOPS=[(2.625,-1290),(3.125,-1190),(3.625,-1095),(4.125,-1000),(4.625,-900),(11.0,-620),(11.5,-520),(12.,-400),(12.375,-285),(12.75,-160),(13.125,-20),(14.125,-20),(14.5,80),(17.5,80)]
def marotte(S,t):
    """hops after them, stops, looks for the Fool up on the far tower, hops on, and is stopped by the sun"""
    p=step(t)
    if p<2.625: return
    x=HOPS[-1][1]; j=0; sq=1.
    for (a,xa),(b,xb) in zip(HOPS,HOPS[1:]):
        if a<=p<b: u=min(1,(p-a)/.3); mv=xb!=xa; x=lerp(xa,xb,smooth(u)) if mv else xa; j=sin(pi*u) if mv else 0; sq=.86 if (mv and 1<=(p-a)/.3<1.5) or (not mv and p-a<.12) else 1.; break
    look=13.25<=p<14.125; end=p>=14.75; face=pick(p,[(0,'worry'),(12,'worry'),(13.25,'wonder'),(13.625,'sad'),(14.125,'worry'),(14.75,'shock'),(15.5,'wonder')]); g=508; z=gz(g); lean=-15 if look else -9 if end else 9*(j-.3) if j else 0
    contact(S,x,g+2,74*(1-.4*j),15,.5,z=z); S.mar.draw(x,g-62*j,272,t=t,squash=sq,face=face,flip=look,pose=dict(root=(lean,0,0),head=lean*.9,crest=-14*j+6,earL=16*j-5-(8 if look else 0),earR=-16*j+5,thread=12*sin(p*7)),z=z,seed=9,**FX(t,1.,shadow=.42,shadow_blur=9,shadow_off=(5,8)))
# ------------------------------------------------ birds put up by the sun
def _bird(up):
    def f(c):
        p=skia.Path(); h=-13 if up else 9; p.moveTo(-30,h); p.quadTo(-14,h*.2-5,0,0); p.quadTo(14,h*.2-5,30,h); p.quadTo(13,h*.2+3,5,6); p.lineTo(0,10); p.lineTo(-5,6); p.quadTo(-13,h*.2+3,-30,h); c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xFF1C0A12))
    return f
BIRDS=[_bird(True),_bird(False)]
def birds(S,t):
    p=step(t); r=np.random.RandomState(12); k=1-ramp(p,15.5,16.6)      # they shrink into the distance: the sky is empty at the cut
    for i in range(13):
        x0=r.uniform(-150,190); d=1 if i%3 else -1; t0=14.5+.125*(i//2)+(i%2)*.0625; vx=d*r.uniform(230,430); vy=-r.uniform(120,250); w=r.uniform(17,30); q=p-t0
        if q<0: continue
        x=x0+vx*q; y=-40+vy*q-46*sin(min(q,1.2)*2.4)+8*sin(q*9+i); S.draw2d(BIRDS[int(p*8+i)%2],key=f'bird{int(p*8+i)%2}',w=64*k,h=40*k,x=x,y=y,z=800,rot=-14*d) if abs(x)<1050 and y>-620 and k>.12 else None
# ------------------------------------------------ near things
def near(S,t):
    d=dusk(t); f=dict(flat=.12+.85*d,flatcol=(.045,.02,.035)); S.sprite('assets/plates/s02/near_grass.png',-560,706,w=2300,anchor=(.5,1),z=-230,**f); S.sprite('assets/plates/s02/near_grass.png',990,710,w=2100,anchor=(.5,1),flip=True,z=-230,**f)
    if 7.9<t<8.75: S.sprite('assets/plates/s02/fg_tree.png',40,640,h=1500,anchor=(.148,1),z=-480,sharp=2.2,flat=.5,flatcol=(.03,.03,.03))      # the pan passes behind a near tree
    u=ramp(t,11.9,13.2)
    if u>0: S.sprite('assets/plates/s02/near_branch.png',1015+520*(1-u)+4*sin(t*.7),-734-130*(1-u),w=640,anchor=(.05,0),flip=True,rot=-3+1.1*sin(t*.9),screen=True,sharp=1.6,flat=.40+.55*d,flatcol=(.03,.025,.035))
def shell(S,t):
    if t>2.4: return
    u=prog(t,.30,1.95); e=u*u*(3-2*u)*.5+.5*u**1.6; dm.shell_fill(S,3600,x=-3150*e,y=26*sin(e*9)*e,rot=-7*e,screen=True,shadow=.55 if t>.2 else 0,shadow_blur=40,shadow_off=(34,20))
def draw(S,t):
    S.T_=t; x,y,zm=cam(t); S.camera(x,y,0,zm); v=ramp(t,.4,1.6); d=dusk(t); S.post.update(vig=.34*v,vcol=(.34,.26,.34),bloom=.42,paper=.45,sat=1.05,contrast=1.02)
    back(S,t); birds(S,t); middle(S,t); castle(S,t); town(S,t); eyes(S,t); ground(S,t); missiles(S,t); sitting(S,t); hunt(S,t); near(S,t); marotte(S,t); spot(S,t); shell(S,t)
