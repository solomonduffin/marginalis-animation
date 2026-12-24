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
N0,N1=11.25,19.125      # his close shot: from .. to; then the last wide picture
CUT0,CUT1=12.75,15.375      # the same two cuts on the clock of version 1 (R)
RB0,RBL=1.5,2.5      # the horn rabbit comes out of the tear; he lands
HB,HB2,LAU=3.125,3.75,4.25      # the blast; the women's hats; the laugh
UP0,UP1,PA0,PA1=4.875,5.375,6.875,7.375      # the camera goes up to the tower; over to the painter
SH0,SH1,SH2=5.25,5.875,6.375      # the snail: the shoe is held up; it leaves the hand; it hangs on the eye
#       new second -> clock of the gags. The pairs a ten thousandth apart are jumps
TN=[(0,.5),(6.8,8.2),(7.125,8.625),(7.25,8.75),(7.625,9.125),(8.3749,9.5),(8.375,9.625),(8.8749,9.74),(8.875,9.75),(8.9999,9.86),(9.,9.875),(9.2499,9.99),(9.25,10.),(9.4999,10.12),(9.5,10.125),(9.875,10.5),(10.1249,10.99),(10.125,11.),(10.5,11.375),(11.5,12.2)]
T2=[(14.75,13.3),(15.125,13.7),(16.5,16.75),(17.5,19.1)]
_RR=[0.]
def late(): return _RR[0]>=CUT1
def TT(R): return keys(R,T2,lambda u:u)
_step=step; _PN=[None,None]
def step(t): return _PN[1] if _PN[0]==t else _step(t)      # after the insert the clock of the gags runs fast; the paper people still change only 8 times a second
def setup(S):
    for n in('snail','rabbit','rabbit_horn','rabbit_spear','sitter','sol_red','sol_green','vil_yellow','vil_pointer','vil_overseer','vil_bluelady','vil_orange','vil_rosegown'): setattr(S,n,Puppet(S,K+n))
    S.snail.parts['shell']['img']='../../s10/shell_small.png'; [S.snail.parts[n].update(img=f'../../s10/snail_{n}.png') for n in('foot','neck','head')]; dm.SHELL='assets/cut/s10/shell_big.png'      # the same animal as in s10
    S.vgreen=Puppet(S,K+'vil_green'); S.painter=Puppet(S,K+'painter_rig'); S.fool=fists(S,Puppet(S,'assets/cut/fool/motley'))
    for f in('sky_day','sky_dusk','ground','town','castle','jround','middle','sun'): S.tex(P+f+'.png')
    for f in('ground','castle','middle','town','jround','sky'): S.tex(C+'h_'+f+'.png')
    [S.tex('assets/cut/s05/'+f+'.png') for f in('sun2_rays','sun2_awake','sun2_asleep')]
    for n in FALL+(PEEK,OUTER): setattr(S,'d_'+n,Puppet(S,K+n))
    for q in(S.vgreen,S.vil_bluelady,S.vil_orange,S.vil_rosegown): q.parts['order_hat']['img']='../../s11/redhat.png'      # one clear red
    S.vgreen.parts['head']['faces']['laugh']='../../s11/laugh_green.png'; [S.tex(C+f) for f in('redhat.png','laugh_green.png','h_sunshock.png','hair_0.png','hair_1.png','hair_2.png','hair_3.png')]
    S.tex(TWR); S.tex(C+'rtower.png'); S.tex(dm.SHELL); S.tex(PORT); S.painter.parts['head']['faces']={'shock':'../../s11/painter_shock.png'}; [S.tex(C+f) for f in('shoe.png','painter_shock.png','legA_plain.png','battlement.png','h_middle_c.png')]
    for f in('easel_back','easel_A','easel_B','pcity','bushA','bushB','splat','eye_white','eye_pup','eye_shut','eye_lid'): S.tex(C+f+'.png')
# ------------------------------------------------ light and camera
def dusk(t): return 1. if late() else 0.
def gz(y): return lerp(300,-150,clamp((y-215)/330,-.3,1.4))       # the ground is a plane: how deep a foot at height y stands
CAMN=[(0,(-150,-92,1.)),(1.875,(-150,-92,1.)),(RBL,(-352,108,1.40)),(UP0,(-352,108,1.40)),(UP1,(-566,-150,1.92)),(PA0,(-566,-150,1.92)),(PA1,(572,156,1.70)),(30,(572,156,1.70))]      # on the scene's own clock; it stands still while a face changes
FOCN=[(0,(60,-60,1000)),(1.875,(60,-60,1000)),(RBL,(-440,210,420)),(UP0,(-400,190,430)),(UP1,(-560,-80,330)),(PA0,(-590,-90,300)),(PA1,(590,195,430)),(30,(590,195,430))]   # where the light falls
LITN=[(0,0),(1.8,.1),(RBL,.72),(30,.8)]
SKYN=[(0,(-40,-393,100)),(1.875,(-40,-393,100)),(RBL,(330,-405,92)),(UP0,(330,-405,92)),(UP1,(720,-400,84)),(PA0,(720,-400,84)),(PA1,(-540,-408,90)),(30,(-540,-408,90))]      # where the tear stands on the screen: it is in the sky of every picture, for it is the cause of all this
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
TOWA=(362,-262,.40); SUNA=(172,-452,76)
FALL=('laundry','sulker'); PEEK='stocking'; OUTER='worrier'
FH=dict(sulker=250,laundry=254)      # how tall each is when he is down at the roofs
def unproj(S,sx,sy,z):
    """the stage point at depth z that stands at (sx,sy) of the screen, and the scale there"""
    a,b=S.project(0,0,z); k=S.project(1,0,z)[0]-a; return (sx-a)/k,(sy-b)/k,k
def fallpos(i,p,X,Y):
    """number i leaves the tear at .1+.7*i and is down behind the roofs 1.8 s later; he turns over slowly"""
    u=(p-(.1+.7*i))/1.8; return u,X-8-(72,52)[i]*u,Y+30+450*u**1.4,lerp(.5,1.,min(1,u*1.5)),(1 if i%2 else -1)*(16+170*u)
def flood(S,N):
    p=step(N); hz=dict(flat=.05,flatcol=(.46,.60,.78)); sx,sy,sr=keys(N,SKYN,smoother); X,Y,k=unproj(S,sx,sy,3000); r=sr/k
    def one(i):
        u,x,y,k,ro=fallpos(i,p,X,Y); n=FALL[i]; h=FH[n]*k; P_=getattr(S,'d_'+n); a=math.radians(ro)      # turned round his middle, not round his feet
        w=9*sin(p*5+i); P_.draw(x-sin(a)*h*.5,y+cos(a)*h*.5,h,t=p,rot=ro,pose=dict(armL=-30+w,armR=30-w,legL=10+w,legR=-10-w,tail=2*w,head=-6),z=2990,seed=30+i,shadow=.35,shadow_blur=8,shadow_off=(4,8),**hz)
    I=[i for i in range(len(FALL)) if 0<=fallpos(i,p,X,Y)[0]<=1]
    if N<2.7: x,y,w=SUNA; S.sprite('assets/cut/s05/sun2_rays.png',x,y,scale=w/660*.80,rot=11.25*(int(p*2)%2),z=3010); S.sprite('assets/cut/s05/sun2_awake.png',x,y,w=2*w,z=3010,emit=.10)
    S.points([[X,Y]],[[r*4.4,r*4.4]],(.42,.24,.86,.30),z=3000,blend='add')
    tear(S,X,Y,r,N,z=3000,amb=(1.,.97,.93),between=lambda:[one(i) for i in I if fallpos(i,p,X,Y)[0]<.16])
    for i in reversed(I):
        if fallpos(i,p,X,Y)[0]>=.16: one(i)
    if N<3.2: x,y,k=TOWA; ftower(S,p,x,y,k,3000,dict(flat=.10,flatcol=(.46,.60,.78)),dict(flat=.02,flatcol=(.46,.60,.78)),add(dangle(N,.6,1.5),dict(root=(5,0,0),torso=4,head=-4,crest=10,armL=62,foreLo=58,armR=-14,foreR=-16,h_compass=(12,0,0,1.2,1.2))),'worry',False)
FX_,FY_,FK=226,-268,.30      # the last picture: his tower stands where it stood in the first one, to the right of the tear; between them the sun has fallen
TX2,TY2=-70,-404
def babel(S,t):
    """the last picture: the tear is open again, he beside it on his tower"""
    p=step(S.N); S.points([[TX2,TY2]],[[380,380]],(.50,.26,.95,.30+.05*sin(p*7.3)),z=3000,blend='add'); small(S,TX2,TY2,58,S.N,z=3000,amb=(.66,.40,.42)); redsun(S)
    ftower(S,p,FX_,FY_,FK,3000,dict(flat=.92,flatcol=(.17,.04,.075)),dict(flat=.30,flatcol=(.12,.01,.02)),add(dangle(p,.6,1.5),dict(torso=6,head=7,crest=26,armR=-12,foreR=-10,h_compass=(15,0,0,1.3,1.3),armL=34,foreLo=122)),'shock',False)
def redsun(S):
    """it has dropped out of the hole and sinks behind the roofs to its old place (0,-60), w=456"""
    u=1-(1-clamp((step(S.N)-N1)/1.))**2; x,y=0,lerp(-128,-60,u); S.shader(GLOW,dict(c=(x/540,-y/540),r=220/540,k=.85),blend='add'); S.sprite(P+'sun.png',x,y,w=456,screen=True,emit=.10)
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
def snail(S,t):
    """the snail comes up to the tower as in the margins of the old books: an attack. The shoe hits its eye; it looks at us"""
    N=S.N; p=step(N); c=min(5.6,1.6+.68*p) if not late() else 5.6; n=math.floor(c); y=240-23*(n+smooth(c-n)); k=.55*max(0,1-abs(p-SH2-.125)/.25)
    pose=dm.snail_crawl(c/.9,.9) if c<5.6 else {}; look=1. if p>=RBL else 0.; pose=padd(pose,dict(neck=-14*look,head=-14*look,eyeL=-26*look,eyeR=-22*look))
    if p>=SH2: pose=padd(pose,dict(eyeL=keys(p,[(SH2,36),(SH2+.125,-4),(SH2+.25,16),(SH2+.375,2)],lambda u:u),eyeR=26))
    pose=padd(pose,dm.snail_hide(k)) if k>0 else pose; face='shock' if late() else pick(p,[(0,'calm'),(SH2,'blink'),(SH2+.25,'us')])
    S.M_snail=S.snail.draw(JX+21,y,212,t=N,pose=pose,face=face,flip=True,rot=-90,z=240,seed=1,**FX(t,.95,shadow=.4,shadow_blur=12,shadow_off=(6,7)))
#          x    y   h    face before, after the throw
CREW=[('sol_red',-362,-30,276,'scared','shock'),('vil_yellow',-486,-34,288,'angry','shock')]
HAND=('foreL',382,186); ARM=dict(show=dict(armL=-116,foreL=52),back=dict(armL=-150,foreL=0,torso=-9,head=-6),go=dict(armL=-42,foreL=-22,torso=9,head=4),after=dict(armL=6,foreL=8,torso=12,head=8),still=dict(armL=30,foreL=24,torso=4))
def thrower(p): return ARM['still'] if p<SH0-.125 or p>=SH1+.5 else dict(armL=-10,foreL=-20) if p<SH0 else ARM['show'] if p<SH1-.25 else ARM['back'] if p<SH1 else ARM['go'] if p<SH1+.125 else ARM['after']
def knights(S,t):
    """two men behind the parapet, air between them: the soldier trembles, the other one has taken off his boot"""
    N=S.N; p=step(N)
    for i,(n_,x,y,h,f0,f1) in enumerate(CREW):
        P_=getattr(S,n_); on=not late() and 4.8<N<7.6; hit=p>=SH2+.25; q=thrower(p) if i==1 and on else {}
        if i<1 and not late(): q=add(q,vm.TREMBLE(P_,p)) if on and not hit else q
        if hit and i<1 or late(): q=dict(q,head=-6,torso=-3)
        M=P_.draw(x,y,h,t=p,pose=q,face=f1 if hit or late() else f0,flip=True,hide=('hips','legL','legR','shinL','shinR'),z=262,seed=20+i,**FX(t,.95,shadow=.25,shadow_blur=6,shadow_off=(3,4)))
        if i==1: S.hand2=P_.point(M,*HAND)
SHOE=C+'shoe.png'
def missiles(S,t):
    """the shoe: held up, thrown, on the eye"""
    p=step(S.N); sh=dict(z=235,edge=.85,sat=.86,**FX(t,.95,shadow=.35,shadow_blur=7,shadow_off=(4,6))); W=92
    if p<SH0-.125: return
    ex,ey=S.snail.point(S.M_snail,'eyeL',20,20)
    if p<SH1: x,y=S.hand2; S.sprite(SHOE,x,y-4,w=W,rot=6 if p>=SH0 else -14,anchor=(.66,.10),**sh)
    elif p<SH2:
        u=(p-SH1+.125)/(SH2-SH1+.125); P_=S.vil_yellow; x0,y0=P_.point(P_.solve(*CREW[1][1:4],pose=ARM['back'],flip=True,seed=21,t=SH1-.125),*HAND); S.sprite(SHOE,lerp(x0,ex,u),lerp(y0,ey,u)-58*sin(pi*u),w=W,rot=-374*u,anchor=(.5,.5),**sh)
    else: S.sprite(SHOE,ex,ey+6,w=W,rot=-16+(4*sin(p*5) if p<SH2+1 else 0),anchor=(.66,.20),**sh)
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
CROWD=[('vil_bluelady',-10,190,262,21,5),('vil_orange',92,184,252,22,5),('vil_rosegown',196,190,256,24,5)]      # name, x, y of the (hidden) feet, height, seed, how many poses after the blast her hat is off
def hatbird(S,x0,y0,q,w,i,z,**f):
    """a red hat, blown off, has two wings: it beats them, one pose up, one pose down, and flies away up into the sky. q = seconds since it left the head"""
    k=int(round(q*8)); w_=(k//2)%2; a=(38,-20)[w_] if k>=3 else (4,-4,20)[k]; v=.66; dx=(150,96,120,150)[i]*v; x=x0+dx*q; y=y0-(24,58,70)[min(k,2)]-(300,270,285,300)[i]*v*max(0,q-.25)+(0,16)[w_]-700*max(0,(S.N-UP0)/.5)**2; ro=(-14,-8,-12,-16)[i]      # first it lifts, a hat; then the wings open; two poses up, two down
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
        if 0<=q<3.6: hatbird(S,x,y,q,w,i,-20 if i==0 else 860,**f)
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
    if (N>=UP1+.05 and not late()) or front!=(0<=j<6) or p<RB0: return      # while he blows, the horn is before the man's face
    x,g,h=HARE; y_=0
    if p<RBL:      # he comes out of the tear, head over heels, and falls into the picture; the camera goes with him
        u=(p-RB0+.125)/(RBL-RB0+.125); x0,y0=-188,-462; x=lerp(x0,x,u**.9); y=y0-150*u+(g-y0+150)*u*u; h=lerp(96,h,u**.7); ro=-360*u; a=math.radians(ro); w=10*sin(p*9)
        S.rabbit_horn.draw(x-sin(a)*h*.5,y-h*.5+cos(a)*h*.5,h,t=p,rot=ro,pose=dict(legL=26+w,legR=-22-w,armR=-20+w,horn=10+w,earL=-20-w,earR=-14+w),face='shock',z=gz(g)-6,seed=4,**FX(S.T_,1.,shadow=.42,shadow_blur=12,shadow_off=(6,12))); return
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
def flipx(p,ts):
    """1 .. 0 .. 1 squash while the panel turns on its easel"""
    for a in ts:
        if a<=p<a+.375: return [.62,.10,.72][int((p-a)*8+1e-6)]
    return 1.
def sitting(S,t):
    p=step(t); g=432; z=gz(g); f=FX(t,1.,shadow=.42,shadow_blur=10,shadow_off=(5,8)); sunk=p>14.6
    ex,ey,eh=532,g-14,372; im=pick(p,[(0,'easel_back'),(8.875,'easel_A'),(10.25,'easel_back'),(11.125,'easel_B')]); sx=flipx(p,(8.75,10.125,11.0)); work=10.125<=p<11.0; sh=3*sin(p*40) if work and p>=10.5 else 0
    [contact(S,ex+a_,ey+b_,w_,11,.5,z=z) for a_,b_,w_ in(((-74*sx,-3,52),(2,-19,40),(78*sx,-3,52)) if dusk(t)<=0 else ((-72*sx,0,60),(2,-16,46),(80*sx,0,60)))]; work and sitter(S,t,p,g,z,f)      # while he paints he is behind the panel
    if sx<1: S.sprite(C+im+'.png',ex,ey,h=eh,anchor=(.5,1),z=z,crop=(0,.622,1,1),**f); S.sprite(C+im+'.png',ex,ey,h=eh,sx=sx,anchor=(.5,1),z=z,crop=(0,0,1,.624),**f)      # only the panel turns
    else: S.sprite(C+im+'.png',ex+sh,ey,h=eh,anchor=(.5,1),rot=sh*.4,z=z,**f)
    painter(S,t,p,g,z,f); work or sitter(S,t,p,g,z,f)
    if 9.75<=p<10.125: tug(S,p,z,f)
    if p>=10.7:      # her dress and her hat get some of it, not her face: it has to be read
        for j,(q_,a,b,r_,c) in enumerate((('torso',600,560,40,(.80,.14,.08)),('head',330,170,26,(.10,.28,.62)),('torso',500,900,34,(.93,.72,.20)))):
            if p>=10.7+.1*j: q=S.painter.point(S.M_p,q_,a,b); k=1-.9*dusk(t); S.points([q],[[r_,r_]],(c[0]*k,c[1]*k,c[2]*k,1),rot=70*j,img=C+'splat.png',z=z)
    a=p-11.375
    if 0<=a<.5: k=[.40,.60,.52,.36][int(a*8)]; S.draw2d(goldstar,key='goldstar2',w=130,h=130,x=ex+40,y=ey-318,z=z-5,rot=[0,14,4,18][int(a*8)],sx=k,sy=k,edge=.6)      # a star of gold leaf with an ink line, as in a painted sky
    if 10.4<=p<11.25:      # drops of paint fly from his brush, over the edge of the panel, to her: each one keeps its own way
        r=np.random.RandomState(21); COL=[(.60,.13,.09),(.13,.23,.43),(.76,.56,.19),(.82,.77,.66),(.16,.33,.22)]
        for i in range(34):
            t0=10.42+.013*i+r.uniform(0,.03); hit=i%3==0; x0,y0=ex+(r.uniform(-140,-118) if i%2 or hit else r.uniform(-90,100)),ey-(r.uniform(250,340) if i%2 or hit else r.uniform(352,372)); T=r.uniform(.42,.6); x1,y1=(270+r.uniform(-14,30),g-r.uniform(205,265)) if hit else (ex+r.uniform(-250,170),g-r.uniform(-4,60)); hgt=r.uniform(60,130); w_=r.uniform(11,21); c=COL[r.randint(5)]; u=(p-t0)/T
            if not 0<=u<=1: continue
            X=lerp(x0,x1,u); Y=lerp(y0,y1,u)-hgt*4*u*(1-u); vx,vy=x1-x0,(y1-y0)-hgt*4*(1-2*u); an=math.degrees(math.atan2(vy,vx)); st=1.75
            S.draw2d(drop(c),key=f'drop{COL.index(c)}',w=60,h=30,x=X,y=Y,z=z-10,rot=an,sx=w_/27,sy=w_/33,shadow=.25,shadow_blur=4,shadow_off=(3,4))
def tug(S,p,z,f):
    """the brush between the two of them: his claw is on it, she does not let go, then it is his"""
    a=S.painter.point(S.M_p,'foreR',318,42); b=S.sitter.point(S.M_s,'foreL',100,262); u=(.35,.62,.96)[int((p-9.75)*8+1e-6)]; S.draw2d(brush,key='brush',w=110,h=20,x=lerp(a[0],b[0],u),y=lerp(a[1],b[1],u),z=z,rot=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])),**{**f,'shadow':.2})
def drop(c):
    """a drop of paint in flight, with an ink line; its round end goes first"""
    def f(cv):
        k=skia.Path(); k.moveTo(-26,0); k.cubicTo(-12,-3,-4,-9.5,7,-9.5); k.cubicTo(20,-9.5,20,9.5,7,9.5); k.cubicTo(-4,9.5,-12,3,-26,0); k.close(); col=lambda q,a=1.:skia.Color4f(*[min(1,v*q) for v in c],a).toColor()
        cv.drawPath(k,skia.Paint(AntiAlias=True,Color=col(1.))); lo=skia.Paint(AntiAlias=True,Color=col(.62),StrokeWidth=3.2,StrokeCap=skia.Paint.kRound_Cap,Style=skia.Paint.kStroke_Style); q=skia.Path(); q.moveTo(-6,5); q.quadTo(6,9,13,3); cv.drawPath(q,lo)
        hi=skia.Paint(AntiAlias=True,Color=col(1.18),StrokeWidth=2.,StrokeCap=skia.Paint.kRound_Cap); cv.drawLine(-9,-2,-1,-4.5,hi); cv.drawPath(k,skia.Paint(AntiAlias=True,Color=0xFF2A1610,Style=skia.Paint.kStroke_Style,StrokeWidth=1.7,StrokeJoin=skia.Paint.kRound_Join))
    return f
def goldstar(cv):
    q=skia.Path(); n=8
    for i in range(2*n): r=(52 if i%4==0 else 34) if i%2==0 else 9.5; a_=pi*i/n-pi/2; (q.moveTo if i==0 else q.lineTo)(r*cos(a_),r*sin(a_))
    q.close(); cv.drawPath(q,skia.Paint(AntiAlias=True,Color=0xFFE9B93C)); cv.drawPath(q,skia.Paint(AntiAlias=True,Color=0xFF4A2A10,Style=skia.Paint.kStroke_Style,StrokeWidth=4.2,StrokeJoin=skia.Paint.kRound_Join))
    g=skia.Paint(AntiAlias=True,Color=0xFFF6D985,StrokeWidth=2.6,StrokeCap=skia.Paint.kRound_Cap)
    for i in range(n): a_=2*pi*i/n-pi/2; cv.drawLine(6*cos(a_),6*sin(a_),(36 if i%2==0 else 22)*cos(a_),(36 if i%2==0 else 22)*sin(a_),g)
def brush(cv):
    g=skia.Paint(AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap,StrokeWidth=5,Color=0xFF3A2214); cv.drawLine(-46,0,26,0,g); g.setColor(0xFF8A5A2C); g.setStrokeWidth(2.6); cv.drawLine(-46,-.5,26,-.5,g); g.setColor(0xFFD9A93E); g.setStrokeWidth(6.4); cv.drawLine(22,0,32,0,g); g.setColor(0xFFB3241A); g.setStrokeWidth(9); cv.drawLine(34,0,45,0,g)
def painter(S,t,p,g,z,f):
    x=298; H=350; shy=ramp(p,9.75,10.1)-ramp(p,14.4,14.6); act=p<8.625; st=sin(p*5.2)*(.4+.6*(sin(p*1.3)>-.3)) if act else 0; x-=40*shy; look=5 if (p*.8)%1<.3 else -2; turn=p>14.75
    pose=dict(foreR=(-9+13*st) if act else (-34 if p<9.25 else -30 if p<9.5 else -16 if p<9.75 else (-6,-8,-20)[int((p-9.75)*8)] if p<10.125 else 30),torso=(1.5*sin(p) if act else -3 if p<9.25 else -7),head=(look if act else -6 if p<9.25 else 9 if p<10 else -9 if p<11.2 else (12 if p<11.8 else -4)),pot=2*sin(p*2))
    if 9.75<=p<10.125: i=int((p-9.75)*8+1e-6); x+=(26,40,64)[i]; pose.update(torso=(-4,-8,14)[i],head=(-2,-10,10)[i])
    hop=0; aghast=11.25<=p<14.4
    if aghast: x-=14; pose=dict(torso=-11,head=-8,foreR=-46,pot=16)      # so that is how she looks
    contact(S,x+4,g,200,20,z=z); S.M_p=M=S.painter.draw(x,g-2-hop,H,t=t,pose=pose,face='shock' if aghast else None,seed=3,z=z,flip=turn,**f)
    if p<9.75: a=S.painter.point(M,'foreR',318,42); S.draw2d(brush,key='brush',w=110,h=20,x=a[0]+4,y=a[1]-2,z=z,rot=-28+14*st if act else -62,**{**f,'shadow':.2})
def sitter(S,t,p,g,z,f):
    x=806; H=410; lean=ramp(p,8.875,9.1)*.35+ramp(p,9.99,10.13)*.75-ramp(p,11.,11.25)*1.1; face=pick(p,[(0,'vain'),(8.375,'waiting'),(9.125,'shock'),(9.625,'insulted'),(11.125,'pleased'),(12.75,'vain'),(14.5,'shock'),(15.1,'waiting')])
    pose=hh.preen(p)
    if 8.375<=p<8.875: pose=dict(head=8,torso=2,armL=6,foreL=-8,armR=-6,foreR=10)
    if 8.875<=p<9.125: pose=dict(head=10,torso=-2,armL=2,foreL=-4,armR=-6,foreR=6)
    if 9.125<=p<9.625: pose=dict(head=-4,torso=3,armL=34,foreL=-46,armR=-46,foreR=-60,legL=16,legR=-16)
    if 9.625<=p<10: q=sin((p-9.625)*50); pose=dict(head=-9+3*q,torso=3,armL=16,foreL=-26,armR=-10,foreR=10+4*q)
    if 9.75<=p<10.125: i=int((p-9.75)*8+1e-6); lean=(2.2,2.6,1.7)[i]; face=('insulted','insulted','insulted')[i]; pose=dict(head=(-6,-4,-10)[i],torso=(-6,-8,4)[i],armL=(70,74,60)[i],foreL=(22,16,20)[i],armR=-24,foreR=6,legR=-8)
    if 10.125<=p<11: q=sin(p*41); c=sin(p*29); pose=dict(head=7+3*c,torso=-6,armL=50+13*q,foreL=26+22*c,armR=-20-8*c,foreR=-10,legL=3*q)
    if 11.<=p<12.75: pose=dict(head=-8+2*sin(p*5),torso=2,armL=26 if p<11.75 else 12,foreL=36 if p<11.75 else -6,armR=-10,foreR=16)
    if p>14.5: pose=dict(head=-9,torso=-2,armL=10,foreL=0,armR=-6,foreR=8)
    contact(S,x,g+4,420,26,.34,z=z); [contact(S,x+a_,g+b_,44,10,.55,z=z) for a_,b_ in((-52,5),(50,2))] if dusk(t)<=0 else contact(S,x,g+4,140,16,.5,z=z); hop=0
    S.sprite(K+'tub.png',x,g+H*.012,w=H*.29,anchor=(.5,1),z=z,**f); M=S.sitter.draw(x-42*lean,g+hop,H,t=t,pose=pose,face=face,z=z,seed=11,rot=-7*lean,**f); S.M_s=M
    if 10.125<=p<14.5: a=S.sitter.point(M,'foreL',100,330 if p<11 else 262); S.draw2d(brush,key='brush',w=110,h=20,x=a[0]-(14 if p<11 else 0),y=a[1],z=z,rot=(-160+30*sin(p*41)) if p<11 else -112,**{**f,'shadow':.2})
    elif p>=14.5: q=clamp((p-14.5)/.3); S.draw2d(brush,key='brush',w=110,h=20,x=664-10*q,y=282+(g+6-282)*q*q,z=z,rot=-112-60*q,**{**f,'shadow':.2})      # the sun: he lets it fall
# ------------------------------------------------ gag 4: the windows
ZT,ZM,ZC=330,900,260
EYES=[(405,-174,40,0,ZT,12.375),(455,-174,40,0,ZT,12.375),(296,-48,44,0,ZT,12.5),(372,-54,44,0,ZT,12.5),(213,22,32,0,ZM,12.625),(251,20,32,0,ZM,12.625),(-72,12,44,0,ZM,12.75),(-138,12,44,0,ZM,12.75),(-352,-80,40,0,ZC,12.875),(-422,-78,52,0,ZC,12.875),(-495,-80,46,0,ZC,13.),(-861,-452,54,0,ZC,13.25),
 (880,-128,42,0,ZT,12.625),(611,-236,44,0,ZT,12.75),(702,-248,50,0,ZT,12.875),(761,-250,50,0,ZT,12.875),(814,-250,40,0,ZT,13.),(721,-80,50,0,ZT,13.25),(776,-80,50,0,ZT,13.25)]      # the last two are the ones of the insert; they sit where the scan had two round plaques
SHUT=[2,2,3,3,4,4,5,5,4,4,4,0, 0,3,1,1,1,2,2]
def eyes(S,t):
    """by day they close in small groups (11.2 to 12.0), at dusk they open once more and close again, group by group; every eye has a half shut stage"""
    p=step(t); R=S.R_; q=step(R); fx_,fy_,_=keys(S.N,FOCN); d=dusk(t)
    for i,(x,y,w,ro,z,t0) in enumerate(EYES):
        f=FX(t,.95); e2=15.92+.078*SHUT[i]; again=late() and R<e2+.085; k=0. if late() else 1.      # in the last picture they still glow, and go out one group after the other
        if again: f=dict(emit=.55*d,bright=1-.1*d,tint=(1,lerp(1,.62,d),lerp(1,.30,d))); k=.46 if R>=e2 else 1.
        if i in(4,5) and S.N<PA0: continue      # the women stand before this house
        S.points([[x,y]],[[w*1.25,w*.95]],(.05,.02,.03,.8*(1-d)),z=z)
        if k>0:
            tx,ty=(0,-60) if again else (-40,-330) if S.N<1.9 else (fx_,fy_); dx,dy=tx-x,ty-y; n=math.hypot(dx,dy)+1e-6; m=min(1,n/260); lx,ly=dx/n*m,dy/n*m; wd=1.
            if (p*8+i*13)%61<1 and not late() and S.N>3: S.sprite(C+'eye_shut.png',x,y,w=w,rot=ro,z=z,**f); continue
            S.sprite(C+'eye_white.png',x,y+w*.05*(k<1),w=w*wd,rot=ro,sy=k,z=z,**f); S.sprite(C+'eye_pup.png',x+lx*w*.13,y+ly*w*.055+w*.05*(k<1),w=w*wd,rot=ro,sy=k,z=z,glint=.5,**f); S.sprite(C+'eye_lid.png',x,y-w*.02*(wd>1)+w*.06*(k<1),w=w*wd,rot=ro,sy=.7 if k<1 else 1.,z=z,**f)
        else: S.sprite(C+'eye_shut.png',x,y,w=w,rot=ro,z=z,**f)
# ------------------------------------------------ HE, close: he stops the hole with the sun. All times in poses (1/8 s) after N0
#   0 worry: the hole, a devil falls out, another climbs up in it | 8 the sun: round, as big | 14 that is it! | CUP concentrate, the Compass comes up | CSH it shuts on the sun
#   CSW the swing | CIN in, for 4 poses the light goes out | CAW the Compass away, happy | CRED the sun reddens from its edge | CSK shock | CSE the sky turns red, +7, +8 the windows shut their eyes
#   CDR the sun slips out of the hole and falls behind the roofs; the light is back
CUP,CSH,CSW,CIN,CAW,CRED,CSK,CSE,CDR=21,24,27,36,40,45,48,46,55
LEG=2664.
TX,TY,TR=-556,14,168.      # the tear
SX0,SY0,SR=-208,-316,166.      # the sun, just as big
FX0,FY0,FS=(-20,392),(-94,372),660.      # his fist when he pushes the sun into the tear; when he takes it from the sky; from the fist to the middle of the sun
HX,HY,HH=470,2262,2620      # him
def _ang(a,b): return math.degrees(math.atan2(b[0]-a[0],a[1]-b[1]))
HALF=11.9      # half the angle of the Compass when its points hold the sun by the rim
def way(n):
    """pose n of the close shot -> (middle of the sun, fist, angle of the Compass 0 = up, half the angle between its legs, what the sun does)"""
    A0,A1=_ang(FY0,(SX0,SY0)),_ang(FX0,(TX,TY)); m=CIN-CSW-1
    if n<CSH: dy={CUP:760,CUP+1:330,CUP+2:60}.get(n,24); return (SX0,SY0),(FY0[0],FY0[1]+dy),A0,(20 if n>=CUP+2 else 8),'free'
    if n<CSW: return (SX0,SY0),FY0,A0,HALF,'held'
    if n<CIN:      # the swing of a clock's hand round his fist, slow at both ends
        u=(n-CSW+1)/(m+1); u=.5*u+.5*smooth(u) if u<1 else 1.; F=(lerp(FY0[0],FX0[0],u),lerp(FY0[1],FX0[1],u)); a=lerp(A0,A1,u); r=lerp(math.hypot(SX0-FY0[0],SY0-FY0[1]),math.hypot(TX-FX0[0],TY-FX0[1]),u)-26*(n>=CIN-2); q=math.radians(a); return (F[0]+r*sin(q),F[1]-r*cos(q)),F,a,HALF,'held'
    if n<CAW: return (TX,TY),(FX0[0]-(10 if n<CIN+2 else 4),FX0[1]-(6 if n<CIN+2 else 2)),A1,HALF,'in'
    k=min(n-CAW,2); st='in' if n<CDR else 'out'; sk=0 if n<CSK else 1      # he takes the Compass to him, its points down; he does not let go of it
    return (TX,TY),((60,350),(150,372),(196,352))[k] if not sk else (206,306),(A1-30,-118,-168)[k],(10,7,5)[k],st
def drop_(n):
    """the red sun slips out of the hole and falls straight down behind the roofs: (x, y, turn)"""
    k=n-CDR; return TX+(0,3,6,8,10,11,12)[min(k,6)],TY+(16,42,92,164,246,310,342)[min(k,6)]+min(3.*max(0,k-6),30),(3,6,9,12,14,15,16)[min(k,6)]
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
    q=1. if n<CSH else {CSH:.72,CSH+1:.45}.get(n,0.)      # its rays draw in, between the points
    if q: S.sprite('assets/cut/s05/sun2_rays.png',x,y,scale=SR/660*lerp(.55,.80,(q-.45)/.55 if q<1 else 1.),rot=11.25*((n//4)%2) if q==1 else 0,z=0,shadow=.25,shadow_blur=6,shadow_off=(3,6))
    im='../s11/h_sunshock.png' if st!='free' else 'sun2_awake.png'; sh=dict(shadow=.35,shadow_blur=12,shadow_off=(7,12)) if st not in('in','out') else {}
    sx,sy=(.965,1.03) if st=='held' else (1.,1.); r=red(u); w=2*SR*(1.02 if st in('in','out') else 1.)
    S.sprite('assets/cut/s05/'+im,x,y,w=w,sx=sx,sy=sy,emit=.10,**{**sh,**f})
    if r>0:
        with S.group(keep=True) as m: S.shader(RIM,dict(c=(x,y),r=SR*1.02,a=1.08*(1-r)))
        with S.group(keep=True) as g: S.sprite(P+'sun.png',x,y,w=w*456/440*1.01,z=0,emit=.10)
        S.layer(g,mask=m['tex'])
HIM=[dict(t=N0,pose=dict(root=(2,0,0),torso=3,head=-3,crest=6),face='worry',swap={'eyes':'left'}),
     dict(t=N0+8/8,pose=dict(root=(1,0,0),torso=1,head=11,crest=14),face='worry',swap={'eyes':'up'}),
     dict(t=N0+14/8,pose=dict(root=(-1,-10,0),torso=-3,head=13,crest=34),face='worry',swap={'eyes':'up','brows':'up','mouth':'o'},mv=2),
     dict(t=N0+CUP/8,pose=dict(root=(0,0,0),torso=-2,head=5,crest=4),face='concentrate',swap={'eyes':'up'}),
     dict(t=N0+CSW/8,pose=dict(root=(-4,0,0),torso=-6,head=-4,crest=-10),face='concentrate',swap={'eyes':'left'},mv=8,ant=False),
     dict(t=N0+CAW/8,pose=dict(root=(1,0,0),torso=1,head=6,crest=14),face='happy',swap={}),
     dict(t=N0+CSK/8,pose=dict(root=(4,-6,0),torso=4,head=7,crest=32),face='shock',swap={'eyes':'left'},mv=2)]
MID2=-570+2*525      # the turned copy: its left end meets the right end of the first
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
        if (n<CIN+1 or n>CDR+2) and up<1: Pk.draw(TX+16,TY+500+360*up,620,t=p,pose=dict(head=(-10,6)[(n//7)%2] if n<CUP or n>CDR else 10,torso=2),z=0,seed=41,flip=False,tint=(1.05,.98,1.08),bright=1.25,shadow=.3)
        if st=='in': S.points([[TX,TY]],[[TR*3.4,TR*3.4]],(.04,.01,.05,.9*(1-lt))); sunface(S,sx,sy,n,st,u)
    tear(S,TX,TY,TR,N,glow=light,between=inside,amb=tuple(lerp(a,b,d) for a,b in((1.,1.),(.985,.80),(.95,.72))))
    if n<13:      # one who is out already falls down behind the roofs
        q=n/12.; h=300; ro=-10-150*q; a=math.radians(ro); x,y=TX+50+110*q,TY+130+620*q**1.6; w=8*sin(p*5); S.d_worrier.draw(x-sin(a)*h*.5,y+cos(a)*h*.5,h,t=p,rot=ro,pose=dict(wingL=-24+w,wingR=20-w,head=-8,armL=w),z=0,seed=42,shadow=.4,shadow_blur=12,shadow_off=(8,12))
    if st=='out': x,y,ro=drop_(n); S.sprite(P+'sun.png',x,y,w=2.04*SR*456/440,rot=ro,z=0,emit=.10,shadow=.3,shadow_blur=14,shadow_off=(7,12)); S.shader(GLOW,dict(c=(x/540,-y/540),r=SR/540*1.1,k=.40),blend='add')
    # the town below him, and on beyond the edge of the plate: the same piece turned round
    mx,my,mk=-570,948,.98; tw=dict(flat=.10+.62*d,flatcol=fc((.50,.62,.76),(.16,.03,.07)))
    S.sprite(C+'h_middle_c.png',MID2,my,scale=mk/2,anchor=(.5,1),z=700,flip=True,**tw); S.sprite(C+'h_middle_c.png',mx,my,scale=mk/2,anchor=(.5,1),z=700,**tw)
    S.sprite(C+'rtower.png',mx+72*mk,my-190,h=470,anchor=(.5,1),z=700,**tw)
    for i,(ex,ey,w) in enumerate(WIN):      # they look at the hole; when the sky turns red they glow, then they shut, two and two
        n0=CSE+(7,7,8,8)[i]; o=1. if n<n0 else .46 if n==n0 else 0.; X,Y=mx+(ex-752)*mk,my+(ey-992)*mk; g=dict(z=700,flat=.08*(1-d),flatcol=(.50,.62,.76),emit=.75*d if o>0 else 0.); tx,ty=TX-X,TY-Y; m=math.hypot(tx,ty)+1e-6; m=min(1,m/200)/m
        S.points([[X,Y]],[[w*1.25,w*.95]],(.05,.02,.03,.8*(1-d)),z=700)
        if o>0: S.sprite(C+'eye_white.png',X,Y+w*.05*(o<1),w=w,sy=o,**g); S.sprite(C+'eye_pup.png',X+tx*m*w*.13,Y+ty*m*w*.055+w*.05*(o<1),w=w,sy=o,glint=.5,**g); S.sprite(C+'eye_lid.png',X,Y+w*.06*(o<1),w=w,sy=.7 if o<1 else 1.,**g)
        else: S.sprite(C+'eye_shut.png',X,Y,w=w,tint=(1,1-.4*d,1-.5*d),**g)
    if d>0: S.shader(EVE,dict(c=(TX/540,-TY/540),d=d),blend='mul')
    S.sprite(C+'battlement.png',-28,268,w=1230,anchor=(0,0),z=0,tint=(1.,1-.42*d,1-.55*d),bright=1-.35*d,shadow=.45,shadow_blur=20,shadow_off=(-10,8))      # he stands on his tower: the parapet behind him
    a=beats(N,HIM,soft=.35); ll=dict(tint=(1.,1-.36*d,1-.46*d),shadow=.42,shadow_blur=16,shadow_off=(10,14),rim=.3); show=('robe','crown'); P_=S.fool; ps=add(dict(a['pose']),dict(armR=14,foreR=12)); k_=dict(z=0,flip=False,seed=2,face=a['face'],swap=a['swap'],show=show,parts_fx=dict(crown=dict(glint=.5)),**ll)
    if n<CUP: P_.draw(HX,HY,HH,t=p,pose=add(ps,dict(armL=8)),sleeves='behind',**k_)      # the hands are below the picture
    else:
        q=math.radians(ax); hx,hy=F[0]-46*sin(q),F[1]+46*cos(q); al,bl=aim(P_,HX,HY,HH,ps,p,F[0],F[1],(27,140) if n<CAW else (10,120),flip=False); ps={**ps,'armL':al,'foreL':bl}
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
    for i in range(13):
        x0=r.uniform(-150,190); d=1 if i%3 else -1; t0=15.42+.05*(i//2)+(i%2)*.03; vx=d*r.uniform(230,430); vy=-r.uniform(150,270); w=r.uniform(17,30); q=p-t0
        if q<0: continue
        e=.62*(1-math.exp(-q/.62))+.05*q; k=.30+.70*math.exp(-q/.55); x=x0+vx*1.5*e; y=-40+vy*1.55*e-40*sin(min(q,1.2)*2.4)*k+4*sin(q*9+i); S.draw2d(BIRDS[int(p*8+i)%2],key=f'bird{int(p*8+i)%2}',w=64*k,h=40*k,x=x,y=y,z=800,rot=-14*d) if abs(x)<1050 and y>-620 else None
# ------------------------------------------------ near things
def near(S,t):
    d=dusk(t); f=dict(flat=.12+.85*d,flatcol=(.045,.02,.035)); S.sprite('assets/plates/s02/near_grass.png',-560,706,w=2300,anchor=(.5,1),z=-230,**f); S.sprite('assets/plates/s02/near_grass.png',990,710,w=2100,anchor=(.5,1),flip=True,z=-230,**f)
    u=1. if late() else 0.
    if u>0: S.sprite('assets/plates/s02/near_branch.png',1015+520*(1-u)+4*sin(t*.7),-734-130*(1-u),w=640,anchor=(.05,0),flip=True,rot=-3+1.1*sin(t*.9),screen=True,sharp=1.6,flat=.40+.55*d,flatcol=(.03,.025,.035))
VSH=1400.      # the contract with s10: the spiral centre slides left in a straight line, x=-VSH*t, and never stops
def shell(S,R):
    if VSH*R<3300: dm.shell_fill(S,3600,x=-VSH*R,screen=True,edge=.85,shadow=.55 if R>.01 else 0,shadow_blur=40,shadow_off=(34,20))
def draw(S,t):
    S.N=N=t; shot=1 if N<N0 else 2 if N<N1 else 3; tt=lambda v:keys(v,TN,lambda u:u)
    if shot==2: _RR[0]=S.R_=14.; _PN[:]=[None,None]; close(S,N); return
    if shot==1: t=tt(N); R=0.; _PN[:]=[t,_step(tt(_step(N)))]
    else: R=15.5+(N-N1)/(DUR-N1); t=max(15.25,TT(R)); _PN[:]=[t,max(15.25,_step(TT(_step(R))))]      # the paper people stand still in the last picture
    _RR[0]=S.R_=R; S.T_=t
    if shot==1:
        x,y,zm=keys(N,CAMN,smoother); e=warm(N); v=ramp(N,.05,1.2); S.camera(x,y,0,zm); S.post.update(vig=lerp(.34,.15,e)*v,vcol=(lerp(.34,.46,e),lerp(.26,.32,e),lerp(.34,.20,e)),bloom=.42,paper=.45,sat=1.05,contrast=1.02)
    else: S.camera(0,0,0,1.); S.post.update(vig=.34,vcol=(.34,.26,.34),bloom=.42,paper=.45,sat=1.05,contrast=1.02)
    back(S,t); birds(S,t); middle(S,t)
    if PA0<N<PA1+.2: S.sprite(C+'bushB.png',-425,250,h=430,anchor=(.5,1),z=890,flat=.10,flatcol=(.50,.60,.70))      # a tree before the left end of the painted wall: it shows only in the fast pan
    if shot==1: crowd(S,N)
    wall(S,t); portraits(S,t); castle(S,t); town(S,t); eyes(S,t); ground(S,t); missiles(S,t); sitting(S,t); horn(S,N); redhat(S,N)
    if shot==1: horn(S,N,True); hats(S,N)
    near(S,t); spot(S,N); shell(S,N)
