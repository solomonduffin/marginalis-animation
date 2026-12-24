"""s11 THE TOWN BESIEGED, version 3 (24 December, critique 1, round 1). The tear over the town; the rabbit that falls out of it and blows his horn; the snail and the shoe; the painter; and HE, who stops the hole with the sun, and so makes the night.
Clocks: N the scene's own second (all times in NOTES.md); TT(N) the clock on which the painter was first timed; R the second of version 1, used only in the last picture (birds, eyes).
Version 1: scenes/s11/v1/scene.py; version 2: out/versions/s11_c1r1/."""
import os,sys,math; H_=os.path.dirname(os.path.abspath(__file__)); R_=os.path.dirname(os.path.dirname(H_)); sys.path[:0]=[H_,os.path.join(R_,'scenes','t_drolleries'),R_]
from kit import *
from kit.hands import fists
from kit.tear import tear,small
from kit.acting import beats
import numpy as np, skia, moves as dm
DUR=21.; P='assets/plates/s11/'; C='assets/cut/s11/'; K='assets/cut/cast/'; sin,cos,pi=math.sin,math.cos,math.pi
import importlib.util as _u
def _mod(n,f): s=_u.spec_from_file_location(n,os.path.join(R_,f)); m=_u.module_from_spec(s); s.loader.exec_module(m); return m
vm=_mod('s11_vil','scenes/t_villagers/moves.py'); hh=_mod('s11_hh','scenes/t_heavenhell/moves.py')
N0,N1=11.,19.25      # his close shot: from .. to; then the last wide picture
CUT0,CUT1=12.75,15.375      # the same two cuts on the clock of version 1 (R)
DV0,RB0,RB1,RBL=.75,1.5,1.875,2.625      # a devil falls out of the tear; the horn rabbit sits in it, jumps, lands
HB,LAU=3.25,4.5      # the blast, and all the hats go; the laugh, when they are gone
UP0,UP1,PA0,PA1=5.,5.5,6.875,7.25      # the camera goes up to the tower; over to the painter
SH0,SH1,SH2=5.625,6.,6.25      # the snail: the boot is held over its eye; it comes down on it; the hand lets go
PT,PS,PI,PG,PB,PR=7.25,7.625,8.375,8.875,9.25,9.875      # the painter: the panel turns, he sees himself, he is insulted, he takes the brush, he paints over his picture, it is done
T2=[(14.75,13.3),(15.125,13.7),(16.5,16.75),(17.5,19.1)]
_RR=[0.]
def late(): return _RR[0]>=CUT1
def TT(R): return keys(R,T2,lambda u:u)
_step=step; _PN=[None,None]
def step(t): return _PN[1] if _PN[0]==t else _step(t)      # after the insert the clock of the gags runs fast; the paper people still change only 8 times a second
def setup(S):
    for n in('snail','rabbit','rabbit_horn','rabbit_spear','sitter','sol_red','sol_green','vil_yellow','vil_pointer','vil_overseer','vil_bluelady','vil_orange','vil_rosegown'): setattr(S,n,Puppet(S,K+n))
    S.snail.parts['shell']['img']='../../s10/shell_small.png'; [S.snail.parts[n].update(img=f'../../s10/snail_{n}.png') for n in('foot','neck','head')]; dm.SHELL='assets/cut/s10/shell_big.png'      # the same animal as in s10
    S.vgreen=Puppet(S,K+'vil_green'); S.painter=Puppet(S,K+'painter_rig'); S.fool=fists(S,Puppet(S,'assets/cut/fool/motley')); S.fool.parts['head']['img']='../../s11/head_c.png'      # with a whole neck (bake_c2.py)
    for f in('sky_day','sky_dusk','ground','town','castle','jround','middle','sun'): S.tex(P+f+'.png')
    for f in('ground','castle','middle','town','jround','sky'): S.tex(C+'h_'+f+'.png')
    [S.tex('assets/cut/s05/'+f+'.png') for f in('sun2_rays','sun2_awake','sun2_asleep')]
    for n in (FALLER,PEEK,OUTER): setattr(S,'d_'+n,Puppet(S,K+n))
    for q in(S.vgreen,S.vil_bluelady,S.vil_orange,S.vil_rosegown): q.parts['order_hat']['img']='../../s11/redhat.png'      # one clear red
    S.vgreen.parts['head']['faces']['laugh']='../../s11/laugh_green.png'; [S.tex(C+f) for f in('redhat.png','laugh_green.png','h_sunshock.png','hair_0.png','hair_1.png','hair_2.png','hair_3.png')]
    S.tex(TWR); S.tex(C+'rtower.png'); S.tex(dm.SHELL); S.tex(PORT); S.painter.parts['head']['faces']={'shock':'../../s11/painter_shock.png'}; [S.tex(C+f) for f in('shoe.png','painter_shock.png','legA_plain.png','battlement.png','h_middle_c.png','h_middle_d.png','head_c.png')]
    for f in('easel_back','easel_A','easel_B','pcity','bushA','bushB','splat','eye_white','eye_pup','eye_shut','eye_lid'): S.tex(C+f+'.png')
# ------------------------------------------------ light and camera
def dusk(t): return 1. if late() else 0.
def gz(y): return lerp(300,-150,clamp((y-215)/330,-.3,1.4))       # the ground is a plane: how deep a foot at height y stands
CAMN=[(0,(-150,-92,1.)),(RB1,(-150,-92,1.)),(RBL,(-352,108,1.40)),(UP0,(-352,108,1.40)),(UP1,(-566,-150,1.92)),(PA0,(-566,-150,1.92)),(PA1,(572,156,1.70)),(30,(572,156,1.70))]      # on the scene's own clock; it stands still while a face changes
FOCN=[(0,(60,-60,1000)),(RB1,(60,-60,1000)),(RBL,(-440,210,420)),(UP0,(-400,190,430)),(UP1,(-560,-80,330)),(PA0,(-590,-90,300)),(PA1,(590,195,430)),(30,(590,195,430))]   # where the light falls
LITN=[(0,0),(RB1,.1),(RBL,.72),(30,.8)]
SKYN=[(0,(-150,-350,142)),(RB1,(-150,-350,142)),(RBL,(330,-385,116)),(UP0,(330,-385,116)),(UP1,(700,-385,96)),(PA0,(700,-385,96)),(PA1,(-540,-395,98)),(30,(-540,-395,98))]      # where the tear stands on the screen: it is in the sky of every picture, for it is the cause of all this
def FX(t,near=1.,**k):
    """near 0..1: how black it goes when the sun stands behind it"""
    d=dusk(t); return dict(flat=d*(.55+.40*near),flatcol=(.24-.17*near,.065-.035*near,.10-.045*near),**k)
SPOT='''uniform vec2 c; uniform float r; uniform float k; uniform float d; uniform vec2 c2; uniform float r2; uniform float w2; uniform float e;
vec4 image(vec2 p){ vec2 q=(p-c)/vec2(1.25,1.); float n=.10*(fbm(p*2.2)-.5); float a=smoothstep(r*1.35,r*.45,length(q)+n); a=max(a,w2*smoothstep(r2*1.35,r2*.45,length(p-c2)+n)); vec3 lo=mix(vec3(1),mix(vec3(.50,.53,.70),vec3(.86,.78,.68),e),k), hi=mix(vec3(1),vec3(1.10,1.05,.96),k); vec3 m=mix(lo,hi,a); m=mix(m,vec3(1.),d); return vec4(m,1.); }'''
GLOW='''uniform vec2 c; uniform float r; uniform float k;
vec4 image(vec2 p){ float d=length(p-c)/r; float g=exp(-pow(max(d-.82,0.)*1.05,1.)*1.5); vec3 col=mix(vec3(.62,.05,.03),vec3(1.0,.42,.12),exp(-max(d-1.,0.)*2.2)); return vec4(col*g*k,0.); }'''
def warm(N): return 1-smoother(clamp((N-1.9)/.6)) if N<4 else smoother(clamp((N-UP0)/.5))*(1-smoother(clamp((N-PA0)/.45)))      # 1 in the wide pictures: the edge is a light warm brown, not the strong blue grey
def spot(S,N):
    if late(): return
    x,y,r=keys(N,FOCN); px,py=S.project(x,y,150); S.shader(SPOT,dict(c=(px/540,-py/540),r=r*S.cam[3]/540,c2=(9.,9.),r2=.01,w2=0.,k=keys(N,LITN)*.95,d=0.,e=warm(N)),blend='mul')
def contact(S,x,y,w,h=20,k=.42,z=0):
    d=dusk(S.T_)
    if d>.02: n=9; u=np.arange(n)/n; S.points(np.stack([x+x*.16*u,y+130*u],1),np.stack([w*(.85+.5*u),60+0*u],1),np.stack([.06+0*u,.02+0*u,.04+0*u,.34*d*(1-u)],1),z=z)
    S.points([[x,y],[x,y-1]],[[w,h],[w*.62,h*.55]],[(.07,.04,.07,k*.75),(.05,.03,.05,k)],z=z)
# ------------------------------------------------ the set
def back(S,t):
    d=dusk(t); S.sprite(HP(S,'sky_day')[0],0,-300,w=2500,z=9000)
    if d>0: S.sprite(P+'sky_dusk.png',0,-300,w=2500,z=9000,opacity=d)
    S.sprite('assets/plates/s02/far3.png',-60,-30,w=2900,anchor=(.5,0),z=4200,flat=.10+.82*d,flatcol=(lerp(.70,.30,d),lerp(.80,.07,d),lerp(.88,.10,d)))
    if late(): babel(S,t)
    else: flood(S,S.N)
TWR=C+'tower_plain.png'      # the tower of s09, its floor without numbers and letters (bake_last.py)
def ftower(S,p,x,y,k,z,fx,ffx,pose,face,flip,hf=1.30,**fk):
    """the one tower of the film (s09): floor centre at pixel (567,267) of 1134x2148; his feet near (450,300)"""
    q=k*660/1134; S.sprite(TWR,x,y,h=2148*q,anchor=(.5,267/2148),z=z,**fx); X,Y=x-60*q,y+46*q
    return S.fool.draw(X,Y,480*k*hf,t=p,z=z,flip=flip,seed=2,pose=pose,face=face,show=('robe','crown','compass','openL'),sleeves='front',**{**ffx,**fk})
# the first picture: the tear over the town, the sun beside it, he on his tower, and they fall out of it, one after the other
TOWA=(330,-196,.52); SUNA=(62,-404,112)
FALLER='laundry'; PEEK='stocking'; OUTER='worrier'
def unproj(S,sx,sy,z):
    """the stage point at depth z that stands at (sx,sy) of the screen, and the scale there"""
    a,b=S.project(0,0,z); k=S.project(1,0,z)[0]-a; return (sx-a)/k,(sy-b)/k,k
def flood(S,N):
    """over the town the tear, beside it the sun, as big; he on his tower. Out of the tear falls a devil, then the rabbit with the horn sits in it"""
    p=step(N); hz=dict(flat=.03,flatcol=(.46,.60,.78)); sx,sy,sr=keys(N,SKYN,smoother); X,Y,k=unproj(S,sx,sy,3000); r=sr/k; u=(p-DV0)/1.125
    def devil():
        h=lerp(215,270,min(1,u*2)); ro=-8-64*u; a=math.radians(ro); x,y=X+6+74*u,Y+(66,22)[min(1,int(u*9+1e-6))]+560*u**1.7; w=9*sin(p*5); S.d_laundry.draw(x-sin(a)*h*.5,y+cos(a)*h*.5,h,t=p,rot=ro,pose=dict(armL=-30+w,armR=30-w,legL=10+w,legR=-10-w,tail=2*w,head=-6),z=2990,seed=30,shadow=.35,shadow_blur=8,shadow_off=(4,8),**hz)
    def inside():
        if 0<=u<.2: devil()
        if RB0<=p<RB1: q=int(round((p-RB0)*8)); S.rabbit_horn.draw(X+4,Y+(250,200,186)[min(q,2)],236,t=p,pose=dict(horn=(20,10,0)[min(q,2)],head=(0,-4,-8)[min(q,2)],earL=30,earR=24,armR=-6),face='smug',z=2990,seed=4,shadow=.3,shadow_blur=8)
    out=smoother(clamp((N-RB1)/(RBL-RB1)))      # sun and tower leave the picture at the top while the camera goes down; nothing vanishes in a standing picture
    if N<RBL+.05: x,y,w=SUNA; y-=170*out; S.sprite('assets/cut/s05/sun2_rays.png',x,y,scale=w/660*.80,rot=11.25*(int(p*2)%2),z=3010); S.sprite('assets/cut/s05/sun2_awake.png',x,y,w=2*w,z=3010,emit=.10)
    S.points([[X,Y]],[[r*4.4,r*4.4]],(.42,.24,.86,.30),z=3000,blend='add')
    tear(S,X,Y,r,N,z=3000,amb=(1.,.97,.93),between=inside)
    if .2<=u<=1: devil()
    if N<UP1+.1: x,y,k=TOWA; ftower(S,p,x+50*out+240*smoother(clamp((N-UP0)/.5)),y-210*out,k,3000,dict(flat=.06,flatcol=(.46,.60,.78)),dict(),add(dangle(N,.6,1.5),dict(root=(3,0,0),torso=4,head=-4,crest=10,armL=62,foreLo=58,armR=-14,foreR=-16,h_compass=(12,0,0,1.2,1.2))),'worry',False)
FX_,FY_,FK=232,-232,.40      # the last picture: his tower stands where it stood in the first one, to the right of the tear; between them the sun has fallen
TX2,TY2=-70,-404
def babel(S,t):
    """the last picture: the tear is open again, he beside it on his tower"""
    p=step(S.N); S.points([[TX2,TY2]],[[380,380]],(.50,.26,.95,.30+.05*sin(p*7.3)),z=3000,blend='add'); small(S,TX2,TY2,58,S.N,z=3000,amb=(.66,.40,.42)); redsun(S)
    ftower(S,p,FX_,FY_,FK,3000,dict(flat=.92,flatcol=(.17,.04,.075)),dict(flat=.90,flatcol=(.10,.02,.045)),add(dangle(p,.4,1.5),dict(torso=5,head=12,crest=20,armR=-6,foreR=-6,h_compass=(10,0,0,1.3,1.3),armL=6,foreLo=6)),'shock',False)
def redsun(S):
    """it has dropped out of the hole and sinks behind the roofs to its old place (0,-60), w=456"""
    u=1-(1-clamp((step(S.N)-N1)/1.))**2; x,y=0,lerp(-78,-60,u); S.shader(GLOW,dict(c=(x/540,-y/540),r=220/540,k=.85),blend='add'); S.sprite(P+'sun.png',x,y,w=456,screen=True,emit=.10)
HG_=C+"h_ground.png"      # the crisp ground (bake_heart.py); the dusk after the close shot keeps the old one, it belongs to s12, too
def ground(S,t):
    d=dusk(t); ys=np.linspace(212,820,9); q=np.array([[S.project(x,y,gz(y)) for x in np.linspace(-1720,1720,9)] for y in ys]); tn=tuple(lerp(a,b,d) for a,b in((1.,.86),(1.,.24),(1.,.15))); xx=np.linspace(-1,1,9)[None]*1.8; yy=np.linspace(0,1,9)[:,None]
    S.mesh(HG_ if S.R_<CUT1 else P+"ground.png",q,screen=True,tint=tn,shade=1-d*(1-np.clip(.22+.95*np.exp(-(xx/1.0)**2),0,1)*(1-.45*yy)))
def HP(S,n): return (C+'h_'+n.replace('_day','')+'.png',2.) if S.R_<CUT1 else (P+n+'.png',1.)      # the set with firm edges, pen strokes and paper grain, twice the picture points (bake_heart.py); after 15.375 the old one, which s12 takes over
def plate(S,n,x0,y0,k,z,t,near,**fx): f,q=HP(S,n); S.sprite(f,x0,y0,scale=1/k/q,anchor=(0,0),z=z,**{**FX(t,near),**fx})
def middle(S,t): plate(S,'middle',-420,-260,1.6,900,t,.84,shadow=0);  S.sprite(C+'rtower.png',95,150,h=250,anchor=(.5,1),z=900,**FX(t,.84,shadow=.25,shadow_blur=6,shadow_off=(4,4)))      # a tower where two pieces of the painted town meet; its foot is behind the wall
def wall(S,t): S.sprite(C+'wall_front.png',-420,-260,scale=1/1.6,anchor=(0,0),z=900,**FX(t,.84,shadow=0))
JX,JY,JW=-555,-200,250
def castle(S,t):
    plate(S,'castle',-1250,-560,1.6,270,t,.92,shadow=.25,shadow_blur=14); knights(S,t); S.sprite(HP(S,'jround')[0],JX,JY,w=JW,anchor=(0,0),z=260,**FX(t,.95,shadow=.35,shadow_blur=14,shadow_off=(7,8))); [S.sprite(im,x,y,w=84,rot=ro+so,anchor=an,z=259,edge=.85,**FX(t,.95,shadow=.5,shadow_blur=7,shadow_off=(4,6))) for im,x,y,ro,an,so in(((PORTW[0],-490,0,-1,(.5,.5),0),(PORTV[1],-424,-50,15,(.06,.05),2.2*sin(step(t)*2.3)*(1-dusk(t)))))]; snail(S,t)
def town(S,t): plate(S,'town',200,-560,1.6,330,t,.92,shadow=.3,shadow_blur=16,shadow_off=(-6,8))
# ------------------------------------------------ gag 2: the snail and the wall
def padd(*q):
    o={}
    for d in q:
        for k,v in d.items():
            v=tuple(v) if isinstance(v,tuple) else (v,); v=v+(0,0,0,1.,1.)[len(v):]; a=o.get(k,(0,0,0,1.,1.)); o[k]=(a[0]+v[0],a[1]+v[1],a[2]+v[2],a[3]*v[3],a[4]*v[4])
    return o
def snail_at(S):
    """the snail climbs up the tower as in the margins of the old books: an attack. It looks the man in the face; he claps his boot over its eye; it draws in and slides down again, and looks at us with the eye it has left"""
    N=S.N; p=step(N); late_=late(); c=5.6 if late_ else min(5.6,1.6+.8*p); n=math.floor(c); up=0. if late_ else ramp(p,4.4,5.375); y=240-23*(n+smooth(c-n))-SNUP*up
    pose=dm.snail_crawl(c/.9,.9) if c<5.6 else {}; look=1. if p>=RBL else 0.
    if late_: return y,padd(pose,dict(neck=-14,head=-14,eyeL=-26,eyeR=4)),'shock'
    pose=padd(pose,dict(neck=lerp(-14,-40,up)*look,head=lerp(-14,-44,up)*look,eyeL=lerp(-26,-30,up)*look,eyeR=lerp(-22,-16,up)*look))
    if p>=SH1:
        k=int(round((p-SH1)*8)); d=(0.,0.,.45,.8,1.)[min(k,4)]; pose=padd(dm.snail_hide((.30,.34,.40,.30,.24)[min(k,4)]),dict(neck=lerp(-40,-16,d),head=lerp(-44,-12,d),eyeL=lerp(-30,-76,d),eyeR=lerp(-16,-56,d))); y+=58*d
    return y,pose,pick(p,[(0,'calm'),(SH1,'shock'),(SH2+.25,'us')])
def snail(S,t):
    y,pose,face=snail_at(S); S.M_snail=S.snail.draw(JX+21,y,212,t=S.N,pose=pose,face=face,flip=True,rot=-90,z=240,seed=1,**FX(t,.95,shadow=.4,shadow_blur=12,shadow_off=(6,7)))
SNUP=40.; BOOT_EYE='eyeL'
def aim2(P,keys_,part,pt,tx,ty,pose,g,n=16,st=1.,**k):
    """the two angles (joints keys_) that bring the point pt of part to (tx,ty)"""
    a=np.array(g,float); f0=lambda a:np.array(P.point(P.solve(pose={**pose,keys_[0]:(float(a[0]),0,0,st,st),keys_[1]:float(a[1])},**k),part,*pt))-(tx,ty)
    for _ in range(n): f=f0(a); J=np.stack([(f0(a+(.5,0))-f)/.5,(f0(a+(0,.5))-f)/.5],1); a=a+np.clip(np.linalg.solve(J.T@J+.02*np.eye(2),-J.T@f),-25,25)
    return {keys_[0]:(float(a[0]),0,0,st,st),keys_[1]:float(a[1])}
CREW=[('sol_red',-352,-30,276,'scared','shock'),('vil_yellow',-488,-34,288,'angry','happy')]
HAND=('foreL',372,196); SHOE=C+'shoe.png'; BW=98.
def boot_at(S):
    """(x, y) of the opening of the boot, upside down: over the eye of the snail, then on it"""
    p=step(S.N); y,pose,_=snail_at(S); M=S.snail.solve(JX+21,y,212,pose=pose,flip=True,rot=-90,seed=1,t=S.N); ex,ey=S.snail.point(M,BOOT_EYE,108,90); k=int(round((p-SH0)*8)); return ex,ey+26+(0 if p>=SH1 else (-20,-40,-44,-44)[max(0,min(k,3))])
def boot(S,t):
    x,y=boot_at(S); S.sprite(SHOE,x,y,w=BW,rot=180-6,flip=True,anchor=(.66,.09),z=236,edge=.85,sat=.86,**FX(t,.95,shadow=.35,shadow_blur=7,shadow_off=(4,6)))
def held(S): return not late() and SH0<=step(S.N)<SH2
def yellow(S,p):
    """his arm: down; the hand on the heel of the boot; down again. It is the same hand all the time"""
    if late() or p<SH0-.125: return dict(armL=30,foreL=24,torso=4)
    if p<SH0: return dict(armL=-20,foreL=-20,torso=2)
    if p>=SH2: return dict(armL=(-10,24)[min(1,int(round((p-SH2)*8)))],foreL=(-10,24)[min(1,int(round((p-SH2)*8)))],torso=-4,head=-6)
    x,y=boot_at(S); po=dict(torso=-3 if p<SH1 else -9,head=4 if p<SH1 else -4); n_,X,Y,h=CREW[1][:4]; return {**po,**aim2(S.vil_yellow,('armL','foreL'),*(HAND[0],HAND[1:]),x+.14*BW,y-.52*BW,po,(-30,20),x=X,y=Y,height=h,flip=True,seed=21,t=p)}
def knights(S,t):
    """two men behind the parapet: the soldier trembles, the other one has taken off his boot"""
    N=S.N; p=step(N)
    for i,(n_,x,y,h,f0,f1) in enumerate(CREW):
        P_=getattr(S,n_); on=not late() and 4.8<N<7.6; hit=p>=SH2; q=yellow(S,p) if i==1 else {}
        if i<1 and not late(): q=add(q,vm.TREMBLE(P_,p)) if on and not hit else q
        if i<1 and (hit or late()): q=dict(q,head=-6,torso=-3)
        a=dict(t=p,pose=q,face=('shock' if late() else f1) if hit or late() else f0,flip=True,seed=20+i); low=('hips','legL','legR','shinL','shinR')+(('armL','foreL') if i==0 else ()); f=FX(t,.95,shadow=.25,shadow_blur=6,shadow_off=(3,4)); P_.draw(x,y,h,hide=low,z=262,**a,**f)
        if i==1: S.yellow_=lambda P_=P_,x=x,y=y,h=h,a=a,f=f:P_.draw(x,y,h,hide=[n for n in P_.parts if n!='foreL'],z=234,**a,**f)
def missiles(S,t):
    """the boot in his hand; on the eye of the snail; there it stays"""
    if step(S.N)<SH0: return
    boot(S,t)
    if held(S): S.yellow_()      # his fist lies over the heel
# ------------------------------------------------ his city: the painter's portraits of him, his golden statue, a man in the red hat of Order
PORT='assets/cut/s06/port0.png'; PORTW=(C+'port_w1.png',C+'port_w2.png'); PORTV=(PORTW[0],C+'port_w3.png',PORTW[1],C+'port_w4.png')
def portraits(S,t):
    q=step(t); back_=dict(flat=.12*(1-ramp(q,4.6,5.)*ramp(q,7.6,8.6)),flatcol=(.36,.33,.32)) if dusk(t)<=0 else {}      # behind the gag of the hats they step back
    for i,(x,y,w,ro) in enumerate(((-262,138,82,-3),(-166,134,82,2),(-60,138,82,-2),(36,146,82,11))): S.sprite(PORTV[i],x,y,w=w,rot=ro,anchor=(.5,.5),z=890,edge=.85,**{**FX(t,.84,shadow=.45,shadow_blur=5,shadow_off=(3,5)),**back_})
def dust(S,x,y,n,z):
    """little clouds of dust as a penman draws them: three curls with an ink line"""
    def f(c):
        for x0,r in((-92,17),(-58,24),(-20,18),(24,20),(62,25),(98,16)):
            c.drawCircle(x0,-r*.6,r,skia.Paint(AntiAlias=True,Color=0xFFE2D0A4)); c.drawCircle(x0,-r*.6,r,skia.Paint(AntiAlias=True,Color=0xFF4A3018,Style=skia.Paint.kStroke_Style,StrokeWidth=2.6)); q=skia.Path(); q.addArc(skia.Rect.MakeXYWH(x0-r*.5,-r*1.1,r,r),200,230); c.drawPath(q,skia.Paint(AntiAlias=True,Color=0xFF7A5630,Style=skia.Paint.kStroke_Style,StrokeWidth=2.))
    S.draw2d(f,key='dust',w=260,h=90,x=x,y=y,z=z-4,sx=.95+.2*n,sy=.55-.15*n)
GX,GY,GH=-412,474,392
CROWD=[('vil_bluelady',-10,190,262,21,2),('vil_orange',92,184,252,22,2),('vil_rosegown',196,190,256,24,2)]      # name, x, y of the (hidden) feet, height, seed, how many poses after the blast her hat is off
def hatbird(S,x0,y0,q,w,i,z,**f):
    """a red hat, blown off, has two wings: it beats them, one pose up, one pose down, and flies away up into the sky. q = seconds since it left the head"""
    k=int(round(q*8)); w_=(k//2)%2; a=(38,-20)[w_] if k>=3 else (4,-4,20)[k]; dx=(66,64,80,100)[i]; e=max(0,q-.25); x=x0+dx*q; y=y0-(24,58,70)[min(k,2)]-(400,215,210,220)[i]*e*(.75+.45*e)+(0,14)[w_]; ro=(-14,-8,-12,-16)[i]      # first it lifts, a hat; then the wings open; two poses up, two down
    for sd in(0,1): S.sprite(C+'redhat.png',x,y,w=w,rot=ro+(a if sd==0 else -a),anchor=(.5,.62),crop=(0,0,.505,1) if sd==0 else (.495,0,1,1),z=z,edge=.85,**f)
def crowd(S,N):
    """three women on the wall of the town, against the sky: the red hat, the ordered smile. The blast takes their hats too; they stare at him who blew; then they laugh"""
    if N>=UP1+.05: return
    p=step(N); j=int(round((p-HB)*8)); sink=300*smoother(clamp((N-UP0)/.5)); L=int(round((LAU-HB)*8))+1      # they go down behind the wall while the camera goes up
    for i,(n_,x,y,h,sd,d) in enumerate(CROWD):
        P_=getattr(S,n_); f=FX(0,.84,shadow=.42,shadow_blur=10,shadow_off=(5,8)); side=P_.rig.get('side',{}); up=P_.rig.get('up',{}); hop=0; po={**side,'order_hat':(0,0,0,1.25,1.25)}; fc='order'; show=('order',)
        if j>=d: show=(); fc='shock'; po=dict(side,head=7,torso=3)
        if j>=L: k=(j//2)%2; po=dict(up,head=(-7,3)[k],torso=(-2,2)[k]); fc='happy'; hop=(0,8)[k]
        P_.draw(x,y-hop+sink,h,t=p,pose=po,face=fc,show=show,flip=True,z=880,seed=sd,**f)
def hats(S,N):
    p=step(N); f=FX(0,1.,shadow=.35,shadow_blur=10,shadow_off=(6,10))
    for i,(x,y,w,d) in enumerate([(GX+14,GY-GH+24,122,0)]+[(x,y-h+14,84,d) for n_,x,y,h,sd,d in CROWD]):
        q=p-HB-.125*d
        if 0<=q<1.5: hatbird(S,x,y,q,w,i,-20 if i==0 else 860,**f)
def redhat(S,N):
    """in front of everybody, near to us: the man in the red hat, stiff, with the same neat smile. The horn blows the hat away: hair on end, eyes wide, for six poses; then he laughs, hands on his belly"""
    p=step(N)
    if N>=UP1+.05 and not late(): return
    P_=S.vgreen; j=int(round((p-HB)*8)); JL=int(round((LAU-HB)*8)); away=230*smoother(clamp((N-UP0)/.45)) if not late() else 0; side=P_.rig.get('side',{}); x,y=GX,GY; fc='order'; po={**side,'order_hat':(0,0,0,1.3,1.3)}; show=('order',); hop=0; sq=1.; hair=None
    if j>=0:
        show=()
        if j<JL or late(): i=min(2,j); po={**side,'torso':(13,10,8)[i],'head':(14,16,12)[i],'armL':side.get('armL',0)+(34,28,24)[i],'armR':side.get('armR',0)-(34,30,26)[i]}; fc='shock'; hair=min(j,5); x+=(8,14,14)[i]      # what was that?
        else: a=((j-JL)//2)%2; po={**side,'torso':(-8,3)[a],'head':(-16,-2)[a],'armL':(46,34)[a],'foreL':(-104,-92)[a],'armR':(-40,-26)[a],'foreR':(96,82)[a]}; fc='laugh'; hop=(8,0)[a]; sq=(1.03,.965)[a]; x+=12
    z=gz(y); y+=away; f=FX(S.T_,1.,shadow=.42,shadow_blur=12,shadow_off=(6,9)); contact(S,x,y+2,120,18,.5,z=z); M=P_.solve(x,y-hop,GH,pose=po,squash=sq,seed=15,t=p)
    if hair is not None: S.sprite_m(C+f'hair_{hair%4}.png',M['head']@np.array([[.64,0,200-.64*140],[0,.64,60-.64*240],[0,0,1.]]),z=z,edge=.85,**f)      # the picture is made double size, head pixel (x,y) at (2x-260,2y+120); here a little larger, held at the crown of his head
    P_.draw(x,y-hop,GH,t=p,pose=po,face=fc,show=show,z=z,seed=15,squash=sq,**f)
# ------------------------------------------------ gag 1: the horn
HARE=(-674,472,300)      # where the horn rabbit stands while he blows, his size
def horn(S,N,front=False):
    """the horn: small and fat, blows with the whole body. He plants himself before the man in the red hat, fills his cheeks, blows into his face; then he lets the horn sink and is pleased with himself"""
    p=step(N); j=int(round((p-HB)*8)); jl=int(round((RBL-HB)*8))
    if (N>=UP1+.05 and not late()) or front!=(0<=j<6) or p<RB1: return      # while he blows, the horn is before the man's face
    x,g,h=HARE; y_=0
    if p<RB1: return      # he still sits in the tear (flood)
    if p<RBL:      # he jumps out of it, feet first, his ears fly; the camera goes with him
        u=(p-RB1+.125)/(RBL-RB1+.125); x=lerp(-292,x,u**.8); y0=-240; y=y0-130*u+(g-y0+130)*u*u; h=lerp(236,h,u); w=9*sin(p*11)
        S.rabbit_horn.draw(x,y,h,t=p,rot=-10+10*u+w*.3,pose=dict(legL=24+w,legR=-20-w,armR=-24+w,horn=6+w,head=-6,earL=-30-w,earR=-22+w),face='shock',z=gz(g)-6,seed=4,**FX(S.T_,1.,shadow=.42,shadow_blur=12,shadow_off=(6,12))); return
    if late(): po=dict(root=(-3,0,0),horn=50,head=-8,armR=16); fc='shock'
    elif j<-3: d_=j-jl; po=dict(root=(-4,0,0,*((1.14,.80) if d_==0 else (.97,1.05) if d_==1 else (1.,1.))),horn=(34,8)[min(1,d_)] if d_<2 else 20,head=(16,-4)[min(1,d_)] if d_<2 else 4); fc='blink' if d_==0 else 'smug'; d_<3 and dust(S,x,g+8,d_,gz(g))      # down; and up to something
    elif j<0: i=j+3; po=dict(root=((-9,-15,-18)[i],0,0,(1.02,.97,.94)[i],(1.,1.04,1.07)[i]),head=(-6,-12,-15)[i],horn=(6,2,0)[i],earL=(10,24,34)[i],earR=(8,18,26)[i],armR=(-4,-10,-12)[i]); fc='angry'
    elif j<6: i=(0,1,0,1,2,3)[j]; po=dict(root=((13,11,12,7)[i],0,0,1.07,1.),head=(-14,-13,-14,-9)[i],horn=((-10,0,0,1.18,1.30),(-9,0,0,1.10,1.18),(-10,0,0,1.10,1.18),(-6,0,0,1.04,1.06))[i],earL=(-34,-24,-32,-10)[i],earR=(-26,-18,-26,-8)[i],armR=(-12,-10,-12,-6)[i],legL=8,legR=-6); fc='blink'; y_=(10,4,8,0)[i]
    else: i=min(2,j-6); a=(j//2)%2 if j>=9 else 0; po=dict(root=(-3-3*a,0,0),head=(-4,-8,-10)[i]-5*a,horn=(20,44,56)[i],earL=(0,14,18)[i]+8*a,earR=(0,10,14)[i]+6*a,armR=(4,14,18)[i]); fc='happy'; x+=(4,12,18)[i]
    e_=44 if not 0<=j<6 else 62; po['earL']=po.get('earL',0)+e_; po['earR']=po.get('earR',0)+e_-8
    po['armR']=po.get('armR',0)-(30 if j<6 else 6)
    z=gz(g); g+=230*smoother(clamp((N-UP0)/.45)) if not late() else 0; f=FX(S.T_,1.,shadow=.42,shadow_blur=12,shadow_off=(6,9)); contact(S,x,g+2,104,17,.5,z=z)
    M=S.rabbit_horn.draw(x,g-y_,h,t=p,pose=po,face=fc,z=z,seed=4,**f)
    if 0<=j<4: blast(S,*HORN(S,M),z,j%2)
def HORN(S,M):
    w,h=S.tex(K+'rabbit_horn/'+S.rabbit_horn.parts['horn']['img']).size; return S.rabbit_horn.point(M,'horn',w*HM[0],h*HM[1])
HM=(.97,.12)      # the mouth of the horn, as a share of its picture
def blast(S,x,y,z,n):
    """three short ink strokes that come out of the mouth of the horn, as a penman would draw a noise"""
    def f(c):
        for wd,col in((9.,0xFF2A1612),(4.6,0xFFF0E2BE)):
            g=skia.Paint(AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap,StrokeWidth=wd,Color=col)
            for a,l0,l1 in((-112,16,44),(-74,18,54),(78,20,48),(112,18,40)): r=math.radians(a); c.drawLine(l0*cos(r),l0*sin(r),l1*cos(r),l1*sin(r),g)      # they fan out round the mouth of the horn and leave his face free
    S.draw2d(f,key='blast3',w=140,h=130,x=x+2,y=y+4,z=z,sx=1+.12*n,sy=1+.12*n)
# ------------------------------------------------ gag 3: the sitting
QX,EX,DX,PG_=344,556,782,432      # the painter, the easel, the devil on his drum, the ground
def panel(S,im,x,y,z,f,sx=1.,**k):
    if sx<1: S.sprite(C+im+'.png',x,y,h=372,anchor=(.5,1),z=z,crop=(0,.622,1,1),**f); S.sprite(C+im+'.png',x,y,h=372,sx=sx,anchor=(.5,1),z=z,crop=(0,0,1,.624),**f)      # only the panel turns
    else: S.sprite(C+im+'.png',x,y,h=372,anchor=(.5,1),z=z,**f)
def night(S,t):
    """the last picture: black shapes, they look to the sun; he has let the brush fall"""
    p=step(t); g=PG_; z=gz(g); f=FX(t,1.,shadow=.42,shadow_blur=10,shadow_off=(5,8)); [contact(S,532+a_,g-14+b_,w_,11,.5,z=z) for a_,b_,w_ in((-72,0,60),(2,-16,46),(80,0,60))]; panel(S,'easel_B',532,g-14,z,f)
    contact(S,302,g,200,20,z=z); S.painter.draw(298,g-2,350,t=t,pose=dict(foreR=30,torso=-7,head=-4),seed=3,z=z,flip=True,**f); contact(S,806,g+4,140,16,.5,z=z); S.sprite(K+'tub.png',806,g+5,w=119,anchor=(.5,1),z=z,**f)
    S.sitter.draw(806,g,410,t=t,pose=dict(head=-9,torso=-2,armL=10,foreL=0,armR=-6,foreR=8),face='waiting',z=z,seed=11,**f); S.draw2d(brush,key='brush',w=110,h=20,x=654,y=g+6,z=z,rot=-172,**{**f,'shadow':.2})
STROKE=[(488,96),(626,88),(486,134),(628,128),(484,172),(630,166),(484,210),(630,204),(486,246),(630,244)]      # the way of his brush over the panel, two points for each pose
def sitting(S,t):
    if late(): night(S,t); return
    p=step(S.N); g=PG_; z=gz(g); f=FX(t,1.,shadow=.42,shadow_blur=10,shadow_off=(5,8)); k=int(round((p-PT)*8)); sx={0:.62,1:.10,2:.72}.get(k,1.); n=int(round((p-PB)*8)); done=p>=PR
    [contact(S,EX+a_,g-14+b_,w_,11,.5,z=z) for a_,b_,w_ in((-74*sx,-3,52),(2,-19,40),(78*sx,-3,52))]; panel(S,'easel_back' if k<1 else 'easel_B' if done else 'easel_A',EX,g-14,z,f,sx)
    if 0<=n and not done:      # stroke by stroke her picture goes over his
        def w(c):
            q=skia.Path(); P_=STROKE[:2*n+2]; q.moveTo(*P_[0]); [q.lineTo(*v) for v in P_[1:]]; c.translate(-EX,-160); c.clipRect(skia.Rect.MakeLTRB(490,62,622,250)); c.drawPath(q,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF,Style=skia.Paint.kStroke_Style,StrokeWidth=46,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
        with S.group(keep=True) as m: S.draw2d(w,key=f'strokes{n}',w=220,h=260,x=EX,y=160,z=z)
        with S.group(keep=True) as h: panel(S,'easel_B',EX,g-14,z,{**f,'shadow':0})
        S.layer(h,mask=m['tex'])
    tip=None if n<0 or done else STROKE[2*n+1]; painter(S,t,p,g,z,f); sitter(S,t,p,g,z,f,tip)
def stick(S,hx,hy,tx,ty,z,f):
    """the brush, large enough to be seen: from the hand (hx,hy) towards (tx,ty)"""
    a=math.atan2(ty-hy,tx-hx); q=1.45; S.draw2d(brush,key='brush',w=110,h=20,x=hx+28*q*cos(a),y=hy+28*q*sin(a),z=z,rot=math.degrees(a),sx=q,sy=q,**{**f,'shadow':.25})
def brush(cv):
    g=skia.Paint(AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap,StrokeWidth=5,Color=0xFF3A2214); cv.drawLine(-46,0,26,0,g); g.setColor(0xFF8A5A2C); g.setStrokeWidth(2.6); cv.drawLine(-46,-.5,26,-.5,g); g.setColor(0xFFD9A93E); g.setStrokeWidth(6.4); cv.drawLine(22,0,32,0,g); g.setColor(0xFFB3241A); g.setStrokeWidth(9); cv.drawLine(34,0,45,0,g)
def painter(S,t,p,g,z,f):
    """proud: she points with the brush at her work. He takes it; she draws back, her hand stays empty; then she sees herself"""
    k=int(round((p-PG)*8)); x=QX; face=None; pose=dict(foreR=2,torso=1,head=-4,pot=2)
    if 0<=k: x+=(4,14,-6)[k] if k<3 else -34; pose=dict(foreR=(4,10,-20)[k] if k<3 else 24,torso=(2,6,-3)[k] if k<3 else -5,head=(-2,4,0)[k] if k<3 else 4,pot=4)
    if p>=PR+.125: x-=10; face='shock'; pose=dict(torso=-11,head=-8,foreR=-46,pot=16)      # so that is how she looks
    contact(S,x+4,g,200,20,z=z); S.M_p=M=S.painter.draw(x,g-2,350,t=t,pose=pose,face=face,seed=3,z=z,**f); S.Bp=hx,hy=S.painter.point(M,'foreR',318,42)
    if k<0: stick(S,hx,hy,hx+90,hy-16,z,f)
def sitter(S,t,p,g,z,f,tip):
    """he keeps his seat: he leans from it, his arm does the rest"""
    H=410; k=int(round((p-PG)*8)); rot=0.; pose=hh.preen(p); face=pick(p,[(0,'vain'),(PS,'shock'),(PI,'insulted'),(PR+.125,'pleased')]); want=None; ps=dict(head=10,torso=-2,armL=2,foreL=-4,armR=-6,foreR=6)
    if PT<=p<PS: pose=ps
    if PS<=p<PI: pose=dict(head=-4,torso=3,armL=34,foreL=-46,armR=-46,foreR=-60,legL=16,legR=-16)
    if PI<=p<PG: pose=dict(head=-9,torso=3,armL=16,foreL=-26,armR=-10,foreR=10)
    if k>=0 and p<PB: rot=(-12,-13,-8)[k]; b=S.Bp; pose=dict(head=2,torso=-6,armR=-24,foreR=6,legL=-rot,legR=-rot); want=((b[0]+58,b[1]-8),(b[0]+58,b[1]-8),(600,206))[k]
    if tip: rot=-8.; pose=dict(head=4,torso=-5,armR=-20,foreR=-10,legL=8,legR=8); want=(tip[0]+72,tip[1]+34)
    if p>=PR+.125: pose=dict(head=-8,torso=2,armL=26,foreL=-30,armR=-10,foreR=16)
    elif p>=PR: rot=-4.; pose=dict(head=0,torso=-2,armL=30,foreL=-20,armR=-14,foreR=0,legL=4,legR=4)
    x=DX-.34*H*sin(math.radians(rot)); st=1.16 if k in(0,1) else 1.
    if want: pose.update(aim2(S.sitter,('armL','foreL'),'foreL',(80,290),*want,pose,(60,20),st=st,x=x,y=g,height=H,rot=rot,seed=11,t=t))
    contact(S,DX,g+4,420,26,.34,z=z); [contact(S,DX+a_,g+b_,44,10,.55,z=z) for a_,b_ in((-52,5),(50,2))]; S.sprite(K+'tub.png',DX,g+H*.012,w=H*.29,anchor=(.5,1),z=z,**f); M=S.sitter.draw(x,g,H,t=t,pose=pose,face=face,z=z,seed=11,rot=rot,**f)
    if k<0: return
    hx,hy=S.sitter.point(M,'foreL',80,290)
    if k<2: b=S.Bp; stick(S,*b,b[0]+90,b[1]-16,z,f)      # both have it
    elif p<PB: stick(S,hx,hy,hx-80,hy-40,z,f)
    elif tip: stick(S,hx,hy,*tip,z,f)
    else: stick(S,hx,hy,hx+34,hy-90,z,f)
# ------------------------------------------------ gag 4: the windows
ZT,ZM,ZC=330,900,260
EYES=[(405,-174,40,0,ZT,12.375),(455,-174,40,0,ZT,12.375),(296,-48,44,0,ZT,12.5),(372,-54,44,0,ZT,12.5),(213,22,32,0,ZM,12.625),(251,20,32,0,ZM,12.625),(-72,12,44,0,ZM,12.75),(-138,12,44,0,ZM,12.75),(-352,-80,40,0,ZC,12.875),(-422,-78,52,0,ZC,12.875),(-495,-80,46,0,ZC,13.),(-861,-452,54,0,ZC,13.25),
 (880,-128,42,0,ZT,12.625),(611,-236,44,0,ZT,12.75),(702,-248,50,0,ZT,12.875),(761,-250,50,0,ZT,12.875),(814,-250,40,0,ZT,13.),(721,-80,50,0,ZT,13.25),(776,-80,50,0,ZT,13.25)]      # the last two are the ones of the insert; they sit where the scan had two round plaques
SHUT=[2,2,3,3,4,4,5,5,4,4,4,0, 0,3,1,1,1,2,2]
def eyes(S,t):
    """by day they close in small groups (11.2 to 12.0), at dusk they open once more and close again, group by group; every eye has a half shut stage"""
    p=step(t); R=S.R_; q=step(R); fx_,fy_,_=keys(S.N,FOCN); d=dusk(t)
    for i,(x,y,w,ro,z,t0) in enumerate(EYES):
        f=FX(t,.95); e2=N1+.625+.125*SHUT[i]; N=step(S.N); again=late() and N<e2+.125; k=0. if late() else 1.      # in the last picture they still glow, and go out one group after the other
        if again: f=dict(emit=.55*d,bright=1-.1*d,tint=(1,lerp(1,.62,d),lerp(1,.30,d))); k=.46 if N>=e2 else 1.; w*=1.3
        if i in(4,5) and S.N<PA0: continue      # the women stand before this house
        S.points([[x,y]],[[w*1.25,w*.95]],(.05,.02,.03,.8*(1-d)),z=z)
        if k>0:
            tx,ty=(0,-60) if again else (-40,-330) if S.N<1.9 else (fx_,fy_); dx,dy=tx-x,ty-y; n=math.hypot(dx,dy)+1e-6; m=min(1,n/260); lx,ly=dx/n*m,dy/n*m; wd=1.
            if (p*8+i*13)%61<1 and not late() and S.N>3: S.sprite(C+'eye_shut.png',x,y,w=w,rot=ro,z=z,**f); continue
            S.sprite(C+'eye_white.png',x,y+w*.05*(k<1),w=w*wd,rot=ro,sy=k,z=z,**f); S.sprite(C+'eye_pup.png',x+lx*w*.13,y+ly*w*.055+w*.05*(k<1),w=w*wd,rot=ro,sy=k,z=z,glint=.5,**f); S.sprite(C+'eye_lid.png',x,y-w*.02*(wd>1)+w*.06*(k<1),w=w*wd,rot=ro,sy=.7 if k<1 else 1.,z=z,**f)
        else: S.sprite(C+'eye_shut.png',x,y,w=w,rot=ro,z=z,**f)
# ------------------------------------------------ HE, close: he stops the hole with the sun. All times in poses (1/8 s) after N0
#   0 worry: the hole, a devil falls out, another climbs up in it | CUP concentrate, the Compass comes up to the hole | CRM its points stand on the rim | CSQ he presses it shut: it gives, it springs back
#   CID that is it! the sun: round, as big as the hole | CGO the Compass, open as it was, goes up to the sun | CSH it fits | CSW the swing | CIN in, for 4 poses the light goes out | CAW the Compass goes down, happy
#   CRED the sun reddens from its edge | CSK shock | CSE the sky turns red | CDR the sun slips out of the hole and falls behind the roofs; the light is back
CUP,CRM,CSQ,CID,CGO,CSH,CSW,CIN,CAW,CRED,CSK,CSE,CDR=12,14,16,20,24,27,31,40,44,49,52,51,59
LEG=2664.
TX,TY,TR=-556,-44,168.      # the tear
SX0,SY0,SR=-196,-328,166.      # the sun, just as big
FX0,FY0,FS=(-20,340),(-84,336),660.      # his fist when he pushes the sun into the tear; when he takes it from the sky; from the fist to the middle of the sun
HX,HY,HH=470,2262,2620      # him
def _ang(a,b): return math.degrees(math.atan2(b[0]-a[0],a[1]-b[1]))
HALF=11.0; HOLEH=13.9      # half the angle of the Compass when its points hold the sun by the rim
def way(n):
    """pose n of the close shot -> (middle of the sun, fist, angle of the Compass 0 = up, half the angle between its legs, what the sun does)"""
    A0,A1=_ang(FY0,(SX0,SY0)),_ang(FX0,(TX,TY)); m=CIN-CSW-1
    if n<CRM: k=max(0,n-CUP); return (SX0,SY0),(FX0[0]+(60,16)[k],FX0[1]+(330,70)[k]),A1+(14,3)[k],HOLEH+(1,2.5)[k],'free'
    if n<CGO: q={CSQ:1.6,CSQ+1:2.8,CSQ+2:2.6}.get(n,-.6 if n==CSQ+3 else 0.); return (SX0,SY0),(FX0[0]-3*q,FX0[1]-2*q),A1,HOLEH-q,'free'
    if n<CSH: u=smooth((n-CGO+1)/(CSH-CGO+1)); return (SX0,SY0),(lerp(FX0[0],FY0[0],u),lerp(FX0[1],FY0[1],u)),lerp(A1,A0,u),HOLEH,'free'
    if n<CSW: return (SX0,SY0),FY0,A0,HOLEH-.6 if n==CSH else HALF,'free' if n==CSH else 'held'
    if n<CIN:      # the swing of a clock's hand round his fist, slow at both ends
        u=(n-CSW+1)/(m+1); u=.5*u+.5*smooth(u) if u<1 else 1.; F=(lerp(FY0[0],FX0[0],u),lerp(FY0[1],FX0[1],u)); a=lerp(A0,A1,u); r=lerp(math.hypot(SX0-FY0[0],SY0-FY0[1]),math.hypot(TX-FX0[0],TY-FX0[1]),u)-26*(n>=CIN-2); q=math.radians(a); return (F[0]+r*sin(q),F[1]-r*cos(q)),F,a,HALF,'held'
    if n<CAW: return (TX,TY),(FX0[0]-(10 if n<CIN+2 else 4),FX0[1]-(6 if n<CIN+2 else 2)),A1,HALF,'in'
    k=min(n-CAW,1); return (TX,TY),((-6,430),(30,640))[k],A1+(6,16)[k],(9,7)[k],'in' if n<CDR else 'out'      # he lets the Compass sink, out of the picture
def pinch(n):
    """how far the hole gives when he presses it"""
    return {CSQ:.07,CSQ+1:.13,CSQ+2:.12,CSQ+3:.03}.get(n,0.)
def drop_(n):
    """the red sun slips out of the hole and falls straight down behind the roofs: (x, y, turn)"""
    k=n-CDR; return TX+(0,3,6,8,10,11,12)[min(k,6)],TY+(14,40,86,146,206,256,286)[min(k,6)]+min(4.*max(0,k-6),30),(3,6,9,12,14,15,16)[min(k,6)]
RED=(CRED,CRED+10)      # poses in which the sun turns red, from its edge to its middle
def red(u): return clamp((u*8-RED[0])/(RED[1]-RED[0]))
def eve(u): return .86*smooth(clamp((u*8-CSE)/8.))
def light(t):
    """the light in the hole: out when the sun is in it, back when the sun has fallen out"""
    n=(t-N0)*8; return 1.-smooth(clamp((n-CIN)/4.)) if n<CDR else smooth(clamp((n-CDR-1)/4.))
RIM='''uniform vec2 c; uniform float r; uniform float a; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.)-c; float l=length(q)/r+.07*(fbm(p*7.)-.5)*step(.001,a)*step(a,.999); float k=smoothstep(a-.10,a+.05,l); return vec4(k); }'''
def sunface(S,x,y,n,st,u,**fx):
    """the sun he made in scene 5. Free: rays, awake. Between the points: wide eyes. In the hole it turns red from the edge"""
    f=dict(z=0,edge=.85,**fx)
    q=.80 if n<CSH else {CSH:.75,CSH+1:.69,CSH+2:.62}.get(n,0.) if n<CSW else 0.      # its rays draw in, between the points
    if q: S.sprite('assets/cut/s05/sun2_rays.png',x,y,scale=SR/660*q,rot=11.25*((n//4)%2) if n<CID else 0,z=0,shadow=.25,shadow_blur=6,shadow_off=(3,6))
    im='../s11/h_sunshock.png' if st!='free' else 'sun2_awake.png'; sh=dict(shadow=.35,shadow_blur=12,shadow_off=(7,12)) if st not in('in','out') else {}
    sx,sy=(.965,1.03) if st=='held' else (1.,1.); r=red(u); w=2*SR*(1.02 if st in('in','out') else 1.)
    S.sprite('assets/cut/s05/'+im,x,y,w=w,sx=sx,sy=sy,emit=.10,**{**sh,**f})
    if r>0:
        with S.group(keep=True) as m: S.shader(RIM,dict(c=(x,y),r=SR*1.02,a=1.08*(1-r)))
        with S.group(keep=True) as g: S.sprite(P+'sun.png',x,y,w=w*456/440*1.01,z=0,emit=.10)
        S.layer(g,mask=m['tex'])
HIM=[dict(t=N0,pose=dict(root=(2,0,0),torso=3,head=-3,crest=6),face='worry',swap={'eyes':'left'}),
     dict(t=N0+CUP/8,pose=dict(root=(-.5,0,0),torso=-3,head=-5,crest=-6),face='concentrate',swap={'eyes':'left'},mv=2),
     dict(t=N0+CSQ/8,pose=dict(root=(-1.2,0,0),torso=-4,head=-10,crest=-16),face='concentrate',swap={'eyes':'left'},mv=2),
     dict(t=N0+CID/8,pose=dict(root=(0,-8,0),torso=-1,head=13,crest=34),face='concentrate',swap={'eyes':'up','brows':'up','mouth':'smile'},mv=2),
     dict(t=N0+CSW/8,pose=dict(root=(-1.5,0,0),torso=-4,head=-6,crest=-10),face='concentrate',swap={'eyes':'left'},mv=8,ant=False),
     dict(t=N0+CAW/8,pose=dict(root=(1,0,0),torso=1,head=6,crest=14),face='happy',swap={}),
     dict(t=N0+CSK/8,pose=dict(root=(4,-6,0),torso=4,head=7,crest=32),face='shock',swap={'eyes':'left'},mv=2)]
MID2=-576+2*525      # the turned copy: its left end meets the right end of the first
WIN=[(557,435,70),(451,435,70),(1013,451,50),(1074,448,50)]      # the eyes in the houses below: place on the plate, width
def compass_up(S,hx,hy,ax,half,L,z,screen,**fx):
    """the Compass, hinge at (hx,hy), pointing along ax (degrees, 0 = up, clockwise), half the angle between the legs. Its arc runs from leg to leg and ends at both"""
    from kit.puppet import mat
    k=L/LEG; d='assets/cut/fool/compass/'; A=mat(hx,hy,180+ax+18.7-half,-k,k,871,52); B=mat(hx,hy,180+ax-19.+half,-k,k,78,-52); J=mat(hx,hy,ax,k,k,144,129); r=1250*k
    def arc(c):
        o=skia.Rect.MakeLTRB(-r,-r,r,r); g=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style)
        for w,col in((24,0xFF3A220C),(18,0xFFC8922A),(7,0xFFEBC765)): g.setStrokeWidth(w); g.setColor(col); c.drawArc(o,-90-half,2*half,False,g)
    if half>6: S.draw2d(arc,key=f'arc{half:.1f}_{r:.0f}',w=2*r+40,h=2*r+40,x=hx,y=hy,rot=ax,z=z,**fx)
    for f,M in((C+'legA_plain',A),(d+'legB',B),(d+'joint',J)): S.sprite_m(f+'.png',M,z=z,screen=screen,**fx)
def aim(P,x,y,H,ps,t,tx,ty,g,flip=True,**k):
    """the two angles of his left arm that bring the fist to (tx,ty)"""
    a,b=g; pv=P.parts['handL']['pivot']
    def e(a,b): M=P.solve(x,y,H,{**ps,'armL':a,'foreL':b},flip,t=t,seed=2); q=P.point(M,'handL',*pv); return np.array([q[0]-tx,q[1]-ty])/H
    for _ in range(14):
        f=e(a,b); J=np.stack([(e(a+.5,b)-f)/.5,(e(a,b+.5)-f)/.5],1); d=np.linalg.solve(J.T@J+1e-9*np.eye(2),-J.T@f); a+=float(np.clip(d[0],-25,25)); b+=float(np.clip(d[1],-25,25))
    return a,b
EVE='''uniform vec2 c; uniform float d;
vec4 image(vec2 p){ float l=length((p-c)*vec2(.8,1.)); float n=.12*(fbm(p*2.)-.5); float a=smoothstep(1.9,.10,l+n); vec3 m=mix(vec3(.50,.20,.26),vec3(1.16,.64,.40),a); return vec4(mix(vec3(1.),m,d),1.); }'''
def close(S,N):
    u=N-N0; p=step(N); n=int(math.floor(step(u)*8+1e-6)); d=eve(step(u)); r=red(step(u)); S.camera(0,0,0,1.); S.post.update(vig=.34,vcol=(.34,.26,.34),bloom=.42,paper=.45,sat=1.05,contrast=1.02)
    (sx,sy),F,ax,half,st=way(n); lt=light(N)
    S.sprite(P+'sky_day.png',0,-110,w=2700,z=2600)
    if d>0: S.sprite(P+'sky_dusk.png',0,-110,w=2700,z=2600,opacity=min(1,d*1.35))
    fc=lambda a,b:tuple(lerp(q,w,min(1,1.6*d)) for q,w in zip(a,b))
    S.sprite('assets/plates/s02/far3.png',-60,235,w=2500,anchor=(.5,0),z=1800,flat=.22+.60*d,flatcol=fc((.62,.76,.88),(.62,.20,.14)))
    if lt>.01: S.points([[TX,TY]],[[TR*5.6,TR*5.6]],(.42,.22,.90,(.46+.05*sin(p*7.3))*lt),z=0,blend='add')      # its glow on the sky, below the skin: one sees it go out
    if st=='free': sunface(S,sx,sy,n,st,u)
    # the hole: what climbs up in it, and later the sun
    Pk=getattr(S,'d_'+PEEK); up=(1.,1.,1.,1.,.82,.55,.30,.12,0.)[min(n,8)] if n<CDR else (1.,1.,1.,.82,.55,.30,.12,0.)[min(n-CDR,7)]
    def inside():
        if (n<CIN+1 or n>CDR+2) and up<1: Pk.draw(TX+16,TY+500+360*up,620,t=p,pose=dict(head=(-10,6)[(n//7)%2] if n<CUP or n>CDR else -8,torso=2),z=0,seed=41,flip=False,tint=(1.05,.98,1.08),bright=1.25,shadow=.3)
        if st=='in': S.points([[TX,TY]],[[TR*3.4,TR*3.4]],(.04,.01,.05,.9*(1-lt))); sunface(S,sx,sy,n,st,u)
    tear(S,TX,TY,TR,N,glow=light,between=inside,amb=tuple(lerp(a,b,d) for a,b in((1.,1.),(.985,.80),(.95,.72))),shut=pinch(n))
    if n<13:      # one who is out already falls down behind the roofs
        q=n/12.; h=300; ro=-10-150*q; a=math.radians(ro); x,y=TX+50+110*q,TY+130+620*q**1.6; w=8*sin(p*5); S.d_worrier.draw(x-sin(a)*h*.5,y+cos(a)*h*.5,h,t=p,rot=ro,pose=dict(wingL=-24+w,wingR=20-w,head=-8,armL=w),z=0,seed=42,shadow=.4,shadow_blur=12,shadow_off=(8,12))
    if st=='out': x,y,ro=drop_(n); S.sprite(P+'sun.png',x,y,w=2.04*SR*456/440,rot=ro,z=0,emit=.10,shadow=.3,shadow_blur=14,shadow_off=(7,12)); S.shader(GLOW,dict(c=(x/540,-y/540),r=SR/540*1.1,k=.40),blend='add')
    # the town below him, and on beyond the edge of the plate: the same piece turned round
    mx,my,mk=-570,948,.98; tw=dict(flat=.10+.62*d,flatcol=fc((.50,.62,.76),(.16,.03,.07)))
    S.sprite(C+'h_middle_d.png',MID2,my,scale=mk/2,anchor=(.5,1),z=700,flip=True,**tw); S.sprite(C+'h_middle_c.png',mx,my,scale=mk/2,anchor=(.5,1),z=700,**tw)
    for i,(ex,ey,w) in enumerate(WIN):      # they look at the hole; when the sky turns red they glow (they shut in the last picture)
        o=1.; X,Y=mx+(ex-752)*mk,my+(ey-992)*mk; g=dict(z=700,flat=.08*(1-d),flatcol=(.50,.62,.76),emit=.75*d if o>0 else 0.); tx,ty=TX-X,TY-Y; m=math.hypot(tx,ty)+1e-6; m=min(1,m/200)/m
        S.points([[X,Y]],[[w*1.25,w*.95]],(.05,.02,.03,.8*(1-d)),z=700)
        if o>0: S.sprite(C+'eye_white.png',X,Y+w*.05*(o<1),w=w,sy=o,**g); S.sprite(C+'eye_pup.png',X+tx*m*w*.13,Y+ty*m*w*.055+w*.05*(o<1),w=w,sy=o,glint=.5,**g); S.sprite(C+'eye_lid.png',X,Y+w*.06*(o<1),w=w,sy=.7 if o<1 else 1.,**g)
        else: S.sprite(C+'eye_shut.png',X,Y,w=w,tint=(1,1-.4*d,1-.5*d),**g)
    if d>0: S.shader(EVE,dict(c=(TX/540,-TY/540),d=d),blend='mul')
    S.sprite(C+'battlement.png',-28,268,w=1230,anchor=(0,0),z=0,tint=(1.,1-.42*d,1-.55*d),bright=1-.35*d,shadow=.45,shadow_blur=20,shadow_off=(-10,8))      # he stands on his tower: the parapet behind him
    a=beats(N,HIM,soft=.35); ll=dict(tint=(1.,1-.36*d,1-.46*d),shadow=.42,shadow_blur=16,shadow_off=(10,14),rim=.3); show=('robe','crown'); P_=S.fool; ps=add(dict(a['pose']),dict(armR=14,foreR=12)); k_=dict(z=0,flip=False,seed=2,face=a['face'],swap=a['swap'],show=show,parts_fx=dict(crown=dict(glint=.5)),**ll)
    if n<CUP or n>=CAW+2: P_.draw(HX,HY,HH,t=p,pose=add(ps,dict(armL=8)),sleeves='behind',**k_)      # the hands are below the picture
    else:
        q=math.radians(ax); hx,hy=F[0]-46*sin(q),F[1]+46*cos(q); al,bl=aim(P_,HX,HY,HH,ps,p,F[0],F[1],(27,140),flip=False); ps={**ps,'armL':al,'foreL':bl}
        M=P_.draw(HX,HY,HH,t=p,pose=ps,hide=('handL','tasA'),sleeves='front',**k_)
        if st=='held': sunface(S,sx,sy,n,st,u)
        D=(FS+76)/cos(math.radians(HALF)); compass_up(S,hx,hy,ax,half,D,0,True,edge=.85,**{**ll,'shadow_blur':10,'shadow_off':(7,10)})
        from kit.puppet import mat; m=M['handL']; k=math.sqrt(abs(np.linalg.det(m[:2,:2]))); S.sprite_m(os.path.join(P_.dir,P_.parts['handL']['img']),mat(F[0],F[1],180+ax+8,k,k,*P_.parts['handL']['pivot']),z=0,**{'edge':getattr(S,'edge',0.),**ll})      # the wrist towards the sleeve, the fingers across the shaft
    if r>0 and st=='in': S.shader(GLOW,dict(c=(TX/540,-TY/540),r=SR/540*1.2,k=.55*max(d,.4*r)),blend='add')
# ------------------------------------------------ birds put up by the sun
def _bird(up):
    def f(c):
        p=skia.Path(); h=-13 if up else 9; p.moveTo(-30,h); p.quadTo(-14,h*.2-5,0,0); p.quadTo(14,h*.2-5,30,h); p.quadTo(13,h*.2+3,5,6); p.lineTo(0,10); p.lineTo(-5,6); p.quadTo(-13,h*.2+3,-30,h); c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xFF1C0A12))
    return f
BIRDS=[_bird(True),_bird(False)]
def birds(S,t):
    """on the scene's own clock; they fly off slower and slower into the distance and are still there, small, at the cut (and after it: out/handover/s11_tail)"""
    R=S.R_; p=step(R); r=np.random.RandomState(12)
    if R<15.3: return
    for i in range(7):
        x0=r.uniform(-150,190); d=1 if i%3 else -1; t0=15.42+.05*(i//2)+(i%2)*.03; vx=d*r.uniform(230,430); vy=-r.uniform(150,270); w=r.uniform(17,30); q=p-t0
        if q<0: continue
        e=.62*(1-math.exp(-q/.62))+.05*q; k=.30+.70*math.exp(-q/.55); x=x0+vx*1.5*e; y=-40+vy*1.55*e-40*sin(min(q,1.2)*2.4)*k+4*sin(q*9+i); S.draw2d(BIRDS[int(p*8+i)%2],key=f'bird{int(p*8+i)%2}',w=64*k,h=40*k,x=x,y=y,z=800,rot=-14*d) if abs(x)<1050 and y>-620 else None
# ------------------------------------------------ near things
def near(S,t):
    d=dusk(t); f=dict(flat=.12+.85*d,flatcol=(.045,.02,.035)); S.sprite('assets/plates/s02/near_grass.png',-560,706,w=2300,anchor=(.5,1),z=-230,**f); S.sprite('assets/plates/s02/near_grass.png',990,710,w=2100,anchor=(.5,1),flip=True,z=-230,**f)
    u=1. if late() else 0.
    if u>0: S.sprite('assets/plates/s02/near_branch.png',1015+520*(1-u)+4*sin(t*.7),-734-130*(1-u),w=640,anchor=(.05,0),flip=True,rot=-3+1.1*sin(t*.9),screen=True,sharp=1.6,flat=.40+.55*d,flatcol=(.03,.025,.035))
VSH=1400.      # the contract with s10: the spiral centre slides left in a straight line, x=-VSH*t, and never stops
def shx(R): return -VSH*R-1500*max(0,R-.25)**2      # the same speed at the cut, then faster: the town is there sooner
def shell(S,R):
    if shx(R)>-3300: dm.shell_fill(S,3600,x=shx(R),screen=True,edge=.85,shadow=.55 if R>.01 else 0,shadow_blur=40,shadow_off=(34,20))
def draw(S,t):
    S.N=N=t; shot=1 if N<N0 else 2 if N<N1 else 3; 
    if shot==2: _RR[0]=S.R_=14.; _PN[:]=[None,None]; close(S,N); return
    if shot==1: R=0.; _PN[:]=[None,None]
    else: R=15.5+(N-N1)/(DUR-N1); t=max(15.25,TT(R)); _PN[:]=[t,max(15.25,_step(TT(_step(R))))]      # the paper people stand still in the last picture
    _RR[0]=S.R_=R; S.T_=t
    if shot==1:
        x,y,zm=keys(N,CAMN,smoother); e=warm(N); v=ramp(N,.05,1.2); S.camera(x,y,0,zm); S.post.update(vig=lerp(.34,.15,e)*v,vcol=(lerp(.34,.46,e),lerp(.26,.32,e),lerp(.34,.20,e)),bloom=.42,paper=.45,sat=1.05,contrast=1.02)
    else: S.camera(0,0,0,1.); S.post.update(vig=.34,vcol=(.34,.26,.34),bloom=.42,paper=.45,sat=1.05,contrast=1.02)
    back(S,t); birds(S,t); middle(S,t)
    if PA0+.1<N<PA1+.2: S.sprite(C+'bushB.png',-425,250,h=430,anchor=(.5,1),z=890,flat=.10,flatcol=(.50,.60,.70))      # a tree before the left end of the painted wall: it shows only in the fast pan
    if shot==1: crowd(S,N)
    wall(S,t); portraits(S,t); castle(S,t); town(S,t); eyes(S,t); ground(S,t); missiles(S,t); sitting(S,t); horn(S,N); redhat(S,N)
    if shot==1: horn(S,N,True); hats(S,N)
    near(S,t); spot(S,N); shell(S,N)
