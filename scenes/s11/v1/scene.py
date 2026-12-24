"""s11 THE TOWN BESIEGED. One painted set, four gags read left to right, then a red sun.
All positions are given as seen in the last, wide frame (camera 0,0, zoom 1).
Two clocks: t is the scene's own second; TT(t) is the older, longer clock on which the gags were first timed. The shell, the insert with the Fool and the Marotte in the wide shot use t, everything else TT(t)."""
import os,sys,math; H_=os.path.dirname(os.path.abspath(__file__)); R_=os.path.dirname(os.path.dirname(H_)); sys.path[:0]=[H_,os.path.join(R_,'scenes','t_drolleries'),R_]
from kit import *
from kit.page import leaves
from kit.hands import fists
import numpy as np, skia, moves as dm
DUR=16.5; P='assets/plates/s11/'; C='assets/cut/s11/'; K='assets/cut/cast/'; sin,cos,pi=math.sin,math.cos,math.pi
import importlib.util as _u
def _mod(n,f): s=_u.spec_from_file_location(n,os.path.join(R_,f)); m=_u.module_from_spec(s); s.loader.exec_module(m); return m
vm=_mod('s11_vil','scenes/t_villagers/moves.py'); hh=_mod('s11_hh','scenes/t_heavenhell/moves.py')
CUT0,CUT1=12.75,15.375      # the insert: the Fool on his tower; he himself pulls the sun down
TW=[(0,.5),(5.5,6.),(6.25,7.),(6.625,7.375),(6.6251,7.625),(10.5,11.5),(11.75,12.9),(12.75,13.25)]
_RR=[0.]
T2=[(14.75,13.3),(15.125,13.7),(16.5,16.75),(17.5,19.1)]      # after the insert: first half a second in which only the Marotte moves, then the evening
def TT(t):
    if t<CUT1 and t>=CUT0: return 14.
    return keys(t,TW,lambda u:u) if t<CUT0 else keys(t,T2,lambda u:u)
_step=step; _PN=[None,None]
def step(t): return _PN[1] if _PN[0]==t else _step(t)      # after the insert the clock of the gags runs fast; the paper people still change only 8 times a second
def setup(S):
    for n in('snail','rabbit','rabbit_horn','rabbit_spear','sitter','sol_red','sol_green','vil_yellow','vil_pointer','vil_overseer','vil_bluelady','vil_orange','vil_rosegown'): setattr(S,n,Puppet(S,K+n))
    S.snail.parts['shell']['img']='../../s10/shell_small.png'; [S.snail.parts[n].update(img=f'../../s10/snail_{n}.png') for n in('foot','neck','head')]; dm.SHELL='assets/cut/s10/shell_big.png'      # the same animal as in s10
    S.vgreen=Puppet(S,K+'vil_green'); S.painter=Puppet(S,K+'painter_rig'); S.mar=Puppet(S,'assets/cut/fool/marotte_short'); S.fool=fists(S,Puppet(S,'assets/cut/fool/motley'))
    for f in('sky_day','sky_dusk','ground','town','castle','jround','middle','sun'): S.tex(P+f+'.png')
    for f in('ground','castle','middle','town','jround','sky'): S.tex(C+'h_'+f+'.png')
    S.w10=None
    for q in(S.vgreen,S.vil_bluelady,S.vil_orange,S.vil_rosegown): q.parts['order_hat']['img']='../../s11/redhat.png'      # one clear red
    S.vgreen.parts['head']['faces']['laugh']='../../s11/laugh_green.png'; [S.tex(C+f) for f in('redhat.png','laugh_green.png','hair_0.png','hair_1.png','hair_2.png','hair_3.png')]
    S.tex(TWR); S.tex(C+'rtower.png'); S.tex(dm.SHELL); S.tex(PORT); S.tex(STAT); S.tex(K+'hat_of_order.png')
    for f in('easel_back','easel_A','easel_B','pcity','bushA','bushB','splat','eye_white','eye_pup','eye_shut','eye_lid'): S.tex(C+f+'.png')
FLOW=['orangeflower','bell5','redflower','bell4','orangeflower','bell9']
# ------------------------------------------------ light and camera
def dusk(t): return ramp(t,13.7,15.7) if _RR[0]<CUT1 else max(ramp(t,13.7,15.7),lerp(.76,1.,smooth(clamp((_RR[0]-CUT1)/.62))))      # after the insert the sky is orange already
def gz(y): return lerp(300,-150,clamp((y-215)/330,-.3,1.4))       # the ground is a plane: how deep a foot at height y stands
WA,WA2=(58,-112,1.22),(64,-120,1.26)      # the shot in which he gives the order: nearer to him, the open sky round his head
CAM=[(0,(-440,142,1.42)),(1.1,(-440,142,1.42)),(1.875,(-470,168,1.74)),(3.0,(-462,166,1.84)),(3.75,(-386,72,1.55)),(4.35,(-384,62,1.55)),(5.15,(-545,-140,1.88)),(7.5,(-574,-158,2.04)),(7.95,(-574,-158,2.06)),(8.6,(570,154,1.66)),(12.0,(580,163,1.90)),(12.72,WA),(13.25,WA2),(13.251,(-70,26,1.10)),(13.9,(-78,26,1.11)),(16.75,(0,0,1.)),(17,(0,0,1.))]
def cam(t): return keys(t,CAM,smoother)
FOC=[(0,(-60,110,560)),(1.2,(-120,130,560)),(1.7,(-440,235,330)),(3.1,(-420,220,330)),(3.7,(-170,60,470)),(4.4,(-170,60,500)),(5.0,(-560,-80,330)),(7.9,(-590,-90,300)),(8.5,(590,195,430)),(11.7,(590,195,430)),(12.4,(40,-60,900)),(12.75,(40,-60,900)),(13.05,(50,330,330)),(13.3,(40,330,330)),(14.1,(-90,300,330)),(15,(0,-60,1500)),(17,(0,-60,1500))]   # where the light falls
LIT=[(0,0),(.5,.2),(1.6,1),(11.9,1),(12.2,.88),(13.25,.92),(13.251,.8),(14.0,.7),(14.6,0),(17,0)]
def FX(t,near=1.,**k):
    """near 0..1: how black it goes when the sun stands behind it"""
    d=dusk(t); return dict(flat=d*(.55+.40*near),flatcol=(.24-.17*near,.065-.035*near,.10-.045*near),**k)
SPOT='''uniform vec2 c; uniform float r; uniform float k; uniform float d; uniform vec2 c2; uniform float r2; uniform float w2; uniform float e;
vec4 image(vec2 p){ vec2 q=(p-c)/vec2(1.25,1.); float n=.10*(fbm(p*2.2)-.5); float a=smoothstep(r*1.35,r*.45,length(q)+n); a=max(a,w2*smoothstep(r2*1.35,r2*.45,length(p-c2)+n)); vec3 lo=mix(vec3(1),mix(vec3(.50,.53,.70),vec3(.86,.78,.68),e),k), hi=mix(vec3(1),vec3(1.10,1.05,.96),k); vec3 m=mix(lo,hi,a); m=mix(m,vec3(1.),d); return vec4(m,1.); }'''
GLOW='''uniform vec2 c; uniform float r; uniform float k;
vec4 image(vec2 p){ float d=length(p-c)/r; float g=exp(-pow(max(d-.82,0.)*1.05,1.)*1.5); vec3 col=mix(vec3(.62,.05,.03),vec3(1.0,.42,.12),exp(-max(d-1.,0.)*2.2)); return vec4(col*g*k,0.); }'''
def warm(R): return smoother(clamp((R-3.9)/.75))*(1-smoother(clamp((R-7.12)/.48)))+smoother(clamp((R-10.95)/.5)) if R<CUT0 else 0.      # 1 in the two wide shots of the town: the edge is then a light warm brown, not the strong blue grey; it changes only while the camera moves
def spot(S,t):
    x,y,r=keys(t,FOC); px,py=S.project(x,y,150); qx,qy=S.project(FX_,FY_-70,3000); r2=250*ramp(t,12.75,13.05)*(1-ramp(t,14.1,14.6))+.01; k=keys(t,LIT)*(.70+.30*ramp(t,4.4,5.) if t<8 else 1.); w2=1.; R=S.R_
    if 10.9<R<CUT0:      # the light leaves the painter and finds him; a second, weaker one finds the Marotte, everything else falls into shadow
        u=smoother(clamp((R-11.)/.7)); ax,ay,ak=kingat(R); ax,ay=S.project(ax-10,ay-150*ak/.38,3000); px,py=lerp(px,ax,u),lerp(py,ay,u); r=lerp(r,330,u); qx,qy=S.project(66,190,-10); r2=190*ramp(R,11.5,11.9)+.01; w2=.8
    S.shader(SPOT,dict(c=(px/540,-py/540),r=r*S.cam[3]/540,c2=(qx/540,-qy/540),r2=r2*S.cam[3]/540,w2=w2,k=k,d=dusk(t),e=warm(R)),blend='mul')
def contact(S,x,y,w,h=20,k=.42,z=0):
    d=dusk(S.T_)
    if d>.02: n=9; u=np.arange(n)/n; S.points(np.stack([x+x*.16*u,y+130*u],1),np.stack([w*(.85+.5*u),60+0*u],1),np.stack([.06+0*u,.02+0*u,.04+0*u,.34*d*(1-u)],1),z=z)
    S.points([[x,y],[x,y-1]],[[w,h],[w*.62,h*.55]],[(.07,.04,.07,k*.75),(.05,.03,.05,k)],z=z)
# ------------------------------------------------ the set
def back(S,t):
    d=dusk(t); S.sprite(HP(S,'sky_day')[0],0,-300,w=2500,z=9000); 
    if d>0: S.sprite(P+'sky_dusk.png',0,-300,w=2500,z=9000,opacity=d)
    sunrise(S,t)
    S.sprite('assets/plates/s02/far3.png',-60,-30,w=2900,anchor=(.5,0),z=4200,flat=.10+.82*d,flatcol=(lerp(.70,.30,d),lerp(.80,.07,d),lerp(.88,.10,d)))
    babel(S,t)

FX_,FY_,FK=-226,-286,.275      # middle of the red wheel on top of the Fool's round tower, and its scale (FK*660 = width of its crown)
def kingat(R): return (lerp(-760,-190,smoother(clamp((R-10.95)/.6))),-176,.385) if 7<R<CUT0 else (FX_,FY_,FK)      # in the shot of the order he is nearer to us; before it he is out of the picture
TWR=C+'tower_plain.png'      # the tower of s09, its floor without numbers and letters (bake_last.py)
def ftower(S,p,x,y,k,z,fx,ffx,pose,face,flip,hf=1.30,**fk):
    """the one tower of the film (s09): floor centre at pixel (567,267) of 1134x2148; his feet near (450,300)"""
    q=k*660/1134; S.sprite(TWR,x,y,h=2148*q,anchor=(.5,267/2148),z=z,**fx); X,Y=x-60*q,y+46*q
    if z<100: S.points([[X+14*q,Y-6*q],[X+6*q,Y-4*q]],[[330*q,44*q],[190*q,26*q]],[(.10,.03,.02,.45),(.08,.02,.02,.55)],z=z)
    if CUT1<=p<PULL:      # he still has it by the Compass
        n=int((step(p)-CUT1)*8+1e-6); ps=dict(root=((3,5,7,7)[min(3,n)],0,0),torso=(-2,3,6,8)[min(3,n)],head=(-4,2,6,8)[min(3,n)],crest=(-10,-4,6,10)[min(3,n)],armR=-10,foreR=-8); sx,sy,_,_=sunpos(step(p)); a,b=unproj(S,sx,sy,z)
        return pull(S,X,Y,480*k*hf,step(p),z,ps,'power',{'mouth':'smirk'},None,(a,b),{**ffx,**fk},gold=True)
    return S.fool.draw(X,Y,480*k*hf,t=p,z=z,flip=flip,seed=2,pose=pose,face=face,show=('robe','crown','compass','openL'),sleeves='front',**{**ffx,**fk})
def far_pose(R):
    """R: the scene's own second. He waves the Compass at the town; after the insert he has turned away"""
    if R<CUT0:      # proud; he draws the hand back; the order, the whole arm flung out over the town, the hand going along with the eyes that shut
        n=int(math.floor((R-11.5)*8+1e-6)); low=dict(armR=-26,foreR=-30,h_compass=(34,0,0,1.15,1.15))
        if n<0: return dict(low,root=(-1,0,0),head=-5,armL=52,foreLo=-96),'smug',True
        if n<2: return dict(low,root=(-6,0,0),torso=-6,head=-(10,13)[n],crest=-10,armL=(150,168)[n],foreLo=(20,26)[n],),'angry',True
        i=n-2; a=(112,100,96,90,84,78,74,72)[min(7,i)]; return dict(low,root=((8,6,5,5,4,4,4,4)[min(7,i)],0,0),torso=(8,6)[min(1,i)],head=(9,6,5,6,3,5,3,4)[min(7,i)],crest=(18,8)[min(1,i)],armL=a,foreLo=(-8,2)[min(1,i)]),'angry',True
    if R<CUT1: q=(R*1.1)%1; w=18*sin(2*pi*q); return dict(root=(3*sin(2*pi*q),0,0),armR=-72+.4*w,foreR=-42+.4*w,h_compass=(-69-.8*w,0,0,1.5,1.5),armL=104,foreLo=24+1.6*w,head=-6),'delight',True
    return dict(torso=7,head=15,crest=20,armR=-12,foreR=-10,h_compass=(15,0,0,1.4,1.4),armL=9,foreLo=4),'sad',False
def babel(S,t):
    """the Fool's tower, round, the red wheel on top, him with crown and Compass, and the tear still open beside him"""
    if t<8.25: return      # behind the tilt up the wall there is only sky
    R=S.R_; d=dusk(t); x,y,k_=kingat(R); dk=min(1,d*2.2); f=dict(flat=lerp(.10,.92,min(1,d*1.5)),flatcol=(lerp(.46,.17,dk),lerp(.60,.04,dk),lerp(.78,.075,dk))); p=step(R); q,fc,fp=far_pose(p); near_=k_>.3
    fl_=prog(p,11.625,11.75)*(1-prog(p,12.375,12.75)); k=(1-.5*d)*(.8+.8*fl_+.12*sin(p*7.3)); X,Y=(x-205,y-150) if near_ else (x-112,y-104); rr=(50 if near_ else 44)*(1+.14*fl_)
    S.points([[X,Y]],[[360+150*fl_,360+150*fl_]],(.50,.26,.95,.40*k),z=3000,blend='add')
    if not getattr(S,'cpu',0):
        if S.w10 is None: S.w10=_mod('s11_w10','scenes/s10/world.py')
        sx,sy=S.project(X,Y,3000); x0,y0=sx/S.cam[3]+S.cam[0],sy/S.cam[3]+S.cam[1]      # the same place on the screen, given for depth 0
        with S.group(keep=True) as g: S.w10.rift(S,x0,y0,rr*1.75,side=1.)
        with S.group(keep=True) as h: S.w10.tear(S,x0,y0,rr,R,.85,5,g)
        S.layer(h,tint=(1-.30*d,1-.52*d,1-.42*d))
    S.fool.parts['robe']['img']='robe_darkshoes.png' if R>=CUT1 else 'robe.png'      # the last wide shot belongs to s12, too: its picture stays as it was, dark shoes in the dusk
    ftower(S,R,x,y,k_,3000,f,dict(flat=lerp(.05,.52,d),flatcol=(lerp(.46,.12,d),lerp(.60,.01,d),lerp(.78,.02,d))),add(dangle(R,1.3,1.5),q),fc,fp)
def sunrise(S,t):
    """he goes on pulling: the sun sinks beside him, along the line of his arm, to its place behind the roofs (0,-60)"""
    R=S.R_
    if R<CUT1: return
    x,y,w,e=sunpos(step(R)); k=dusk(t)
    S.shader(GLOW,dict(c=(x/540,-y/540),r=w/456*220/540,k=.85*k*lerp(.8,1.,e)),blend='add')
    S.sprite(P+'sun.png',x,y,w=w,rot=-70*(1-e),screen=True,emit=.10)
def sunpos(p): q=clamp((p-15.25)/.875); e=1-(1-q)**1.7; return -40*(1-e),-60-235*(1-e),lerp(330,456,e),e      # it goes on from where he has pulled it: it never stands high again
HG_=C+"h_ground.png"      # the crisp ground (bake_heart.py); the dusk after the close shot keeps the old one, it belongs to s12, too
def ground(S,t):
    d=dusk(t); ys=np.linspace(212,820,9); q=np.array([[S.project(x,y,gz(y)) for x in np.linspace(-1720,1720,9)] for y in ys]); tn=tuple(lerp(a,b,d) for a,b in((1.,.86),(1.,.24),(1.,.15))); xx=np.linspace(-1,1,9)[None]*1.8; yy=np.linspace(0,1,9)[:,None]
    S.mesh(HG_ if S.R_<CUT1 else P+"ground.png",q,screen=True,tint=tn,shade=1-d*(1-np.clip(.22+.95*np.exp(-(xx/1.0)**2),0,1)*(1-.45*yy)))
def HP(S,n): return (C+'h_'+n.replace('_day','')+'.png',2.) if S.R_<CUT1 else (P+n+'.png',1.)      # the set with firm edges, pen strokes and paper grain, twice the picture points (bake_heart.py); after 15.375 the old one, which s12 takes over
def plate(S,n,x0,y0,k,z,t,near,**fx): f,q=HP(S,n); S.sprite(f,x0,y0,scale=1/k/q,anchor=(0,0),z=z,**{**FX(t,near),**fx})
def middle(S,t): plate(S,'middle',-420,-260,1.6,900,t,.84,shadow=0); S.sprite(C+'rtower.png',95,122,h=222,anchor=(.5,1),z=900,**FX(t,.84,shadow=.25,shadow_blur=6,shadow_off=(4,4)))      # a turret where two pieces of the painted town meet
JX,JY,JW=-555,-200,250
def castle(S,t):
    plate(S,'castle',-1250,-560,1.6,270,t,.92,shadow=.25,shadow_blur=14); knights(S,t); S.sprite(HP(S,'jround')[0],JX,JY,w=JW,anchor=(0,0),z=260,**FX(t,.95,shadow=.35,shadow_blur=14,shadow_off=(7,8))); [S.sprite(im,x,y,w=84 if dusk(t)<=.93 else 92,rot=ro+so,anchor=an,z=259,edge=.85,**FX(t,.95,shadow=.5,shadow_blur=7,shadow_off=(4,6))) for im,x,y,ro,an,so in(((PORT,-476,16,-3,(.5,.5),0),(PORT,-376,20,4,(.5,.5),0)) if dusk(t)>.93 else ((PORTW[0],-490,0,-1,(.5,.5),0),(PORTV[1],-424,-50,15,(.06,.05),2.2*sin(step(t)*2.3)*(1-dusk(t)))))]; snail(S,t)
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
    S.eyetop=(-690,-232); S.M_snail=S.snail.draw(JX+21,y,212,t=t,pose=pose,face=face,flip=True,rot=-90,z=240,seed=1,**FX(t,.95,shadow=.4,shadow_blur=12,shadow_off=(6,7)))

def ease_(p,K): return keys(p,K,lambda u:u)
#          x    y   h    first pose, hand (part,px,py), arm keys by pose of a throw: take, show, wind up, wind up, let go, follow
CREW=[('vil_overseer',-394,-34,292,5.0,('foreL',318,62),[dict(armL=30,foreL=20),dict(armL=-38,foreL=-20),dict(armL=-132,foreL=-34,torso=-9,head=-6),dict(armL=-40,foreL=-8,torso=9,head=4),dict(armL=6,foreL=14,torso=13,head=8),dict(armL=24,foreL=22,torso=4)]),
      ('sol_green',-358,-20,282,5.25,('armR',165,560),[dict(armR=-10),dict(armR=-78),dict(armR=-176,torso=-8,head=-6),dict(armR=-104,torso=8,head=4),dict(armR=-48,torso=12,head=6),dict(armR=-14,torso=3)]),
      ('vil_yellow',-462,-34,292,4.875,('foreL',382,186),[dict(armL=40,foreL=30),dict(armL=-22,foreL=-42),dict(armL=-88,foreL=-66,torso=-10,head=-7),dict(armL=-42,foreL=-22,torso=9,head=4),dict(armL=6,foreL=8,torso=13,head=8),dict(armL=30,foreL=24,torso=4)]),
      ('sol_red',-510,-34,280,5.125,('foreL',74,288),[dict(armL=8,foreL=0),dict(armL=-40,foreL=-66),dict(armL=-112,foreL=-70,torso=-7,head=-5),dict(armL=-58,foreL=-66,torso=8,head=4),dict(armL=-20,foreL=-50,torso=11,head=6),dict(armL=4,foreL=-10,torso=3)])]
NTH=(2,2,2,3)     # how many handfuls each of them throws
HAT0=6.375      # pose at which the hats come off
HATS={0:('hat_grey',62,0),1:('hat_straw',104,0),2:('hat_mauve',64,0)}
def crew_pose(i,p):
    """(pose, thing in the hand: None | 'flower' | 'hat', number of the throw)"""
    n_,x,y,h,t0,hand,K=CREW[i]; h0=HAT0+.125*(i%2)
    if i in HATS and p>=h0-.125:
        j=int((p-h0)*8+1e-6) if p>=h0 else -1
        if j<0: return dict(K[2],torso=0,head=4),None,9       # the hand goes up to the hat
        if j==0: return dict(K[1],torso=-2),'hat',9
        if j==1: return K[2],'hat',9
        if j<=3: return K[j+1],None,9
        if j<9: return K[5],None,9
        return dict(K[5],torso=5,head=7),None,9
    a=p-t0
    n=.75*NTH[i]
    if a<0 or a>=n: return (dict(K[1],torso=2) if -.25<=a<0 else dict(K[5])),('flower' if -.25<=a<0 else None),0
    c=int(a/.75); j=int((a-c*.75)*8+1e-6); m=(2,3,4,5,0,1)[j]
    if m<2 and (c+1)*.75>=n: return K[5],None,c
    return K[m],('flower' if m in(1,2) else None),c+(1 if m in(0,1) else 0)
def crew_solve(S,i,p):
    n_,x,y,h,t0,hand,K=CREW[i]; P_=getattr(S,n_); q,_,_=crew_pose(i,p); M=P_.solve(x,y,h,pose=q,flip=True,seed=20+i,t=p); return P_.point(M,*hand)
def release(S,i,c):
    """when and from where flower number c of person i leaves the hand"""
    t0=CREW[i][4]+.75*c+.125; return t0,crew_solve(S,i,t0)
def bunch(i,c): return [FLOW[(i*2+c+j*3)%len(FLOW)] for j in(0,1)]
def knights(S,t):
    p=step(t); z=262; S.held=[]
    for i in(1,3,0,2):
        n_,x,y,h,t0,hand,K=CREW[i]; P_=getattr(S,n_); turn=p>14.4+.125*i; q,has,c=crew_pose(i,p); idle=p<4.5 or p>8.25; hatoff=i in(0,2) and p>=HAT0+.125*(i%2)
        face='shock' if (p<4.875 or 7.1<p<8.6 or turn) else 'angry' if p<7.1 else 'scared'
        if turn: q=dict(head=-8,torso=-3)
        hi=('hips','legL','legR','shinL','shinR')+(('hat',) if hatoff else ())+(('spear',) if i==1 else ()); M=P_.draw(x-(6 if p>8.6 and i==1 else 0),y+2*sin(p*9+i)*(p<8.4)+(0 if p<8.6 else (20,34,18,22)[i] if p<14.4 else 12),h,t=t,pose=q if not idle else add(q if turn else {},vm.TREMBLE(P_,p) if p<4.875 else {}),face=face,flip=not turn,hide=hi,z=z,seed=20+i,**FX(t,.95,shadow=.25,shadow_blur=6,shadow_off=(3,4)))
        if has and not idle and p>=4.5: S.held.append((i,has,c,P_.point(M,*hand)))
def missiles(S,t):
    """flowers, then hats. Everything is seen in a hand first and leaves from that hand; three flowers stay on the snail"""
    p=step(t); r=np.random.RandomState(7); d=dusk(t); rows=[]; W=[]
    if p<4.5: return
    sh=dict(z=235,edge=.85,**FX(t,.95,shadow=.3,shadow_blur=6,shadow_off=(3,4)))
    for i,has,c,(hx,hy) in getattr(S,'held',[]):
        if has=='flower': b=bunch(i,c); rows+=[(b[0],hx-6,hy-12,-24,44),(b[1],hx+8,hy-10,22,40)]
        else: n_,w,_=HATS[i]; S.sprite(K+n_+'.png',hx-4,hy-6,w=w,rot=-24,**sh)
    for i in range(4):
        for c in range(NTH[i]):
            t0,(x0,y0)=release(S,i,c)
            for j,nm in enumerate(bunch(i,c)):
                tx,ty=-600+r.uniform(-85,20),r.uniform(-140,70); L=44-2*j; sp=r.uniform(-420,-160); fx=r.uniform(20,100); u=(p-t0)/.5
                if u<0: continue
                if u<1: x,y=lerp(x0,tx,u),lerp(y0-8*j,ty,u*u)-(72,92,56,40)[i]*sin(pi*u)
                else: v=p-t0-.5; x,y=tx-fx*min(v,.9),ty-90*v+560*v*v; gy=236+((i*7+c*3+j*5)*37%30); y=min(y,gy)
                rows.append((nm,x,y,(-24 if j==0 else 22)+sp*min(u,1.6),L))
    if rows:
        if p>5.4 and hasattr(S,'M_snail'):
            for i,(pt,a,b,an) in enumerate((('shell',180,60,-150),('neck',150,120,-120),('shell',420,120,-60))):
                if p>5.4+.25*i: q=S.snail.point(S.M_snail,pt,a,b); rows.append((FLOW[(i*2+1)%6],q[0],q[1],an+6*sin(p*4+i),46))
        leaves(S,rows,z=235,shadow=.3,off=(3,5),blur=5,glint=.2,tint=tuple(lerp(1,v,d) for v in(.10,.04,.06)))
    for i,(tx,ty) in((2,(-655,-60)),(0,(-690,60)),(1,(-690,-250))):
        t0=HAT0+.125*(i%2)+.25; h,w,_=HATS[i]; u=(p-t0)/.5
        if u<0 or (i==1 and p>=7.125): continue
        x0,y0=crew_solve(S,i,t0)
        if i==1: tx,ty=S.eyetop
        if u<1: x,y=lerp(x0,tx,u),lerp(y0,ty,u*u if i!=1 else u)-(74 if i==1 else 165 if i==2 else 60)*sin(pi*u); ro=-24+(460*u if i!=1 else 379*u)
        else: v=p-t0-.5; x,y=tx-60*min(v,.7),min(240+8*i,ty-80*v+560*v*v); ro=436+70*min(v,1)
        S.sprite(K+h+'.png',x,y,w=w,rot=ro,**sh)
    if p>=7.125: x,y=S.snail.point(S.M_snail,'eyeL',20,20); S.sprite(K+'hat_straw.png',x,y+3,w=104,rot=-5+4*sin(p*5),anchor=(.5,.74),z=235,edge=.85,**FX(t,.95,shadow=.35,shadow_blur=6,shadow_off=(3,4)))   # the straw hat stays on
# ------------------------------------------------ his city: the painter's portraits of him, his golden statue, a man in the red hat of Order
PORT='assets/cut/s06/port0.png'; PORTW=(C+'port_w1.png',C+'port_w2.png'); PORTV=(PORTW[0],C+'port_w3.png',PORTW[1],C+'port_w4.png'); STAT=C+'statue.png'      # a copy of assets/cut/s08/bk/col_0.png of 04:52 (his forearms are the new ones)
def portraits(S,t):
    q=step(t); back_=dict(flat=.22*(1-ramp(q,4.6,5.)*ramp(q,7.6,8.6)),flatcol=(.36,.33,.32)) if dusk(t)<=0 else {}      # behind the gag of the hats they step back
    for i,(x,y,w,ro) in enumerate(((-262,138,82,-3),(-166,134,82,2),(-60,138,82,-2),(36,146,82,11))): S.sprite(PORTV[i] if dusk(t)<=.93 else PORT,x,y,w=w,rot=ro,anchor=(.5,.5),z=890,edge=.85,**{**FX(t,.84,shadow=.45,shadow_blur=5,shadow_off=(3,5)),**back_})
SX,SY=96,334
def statue(S,t):
    """the golden colossus of s08, small; a snail climbs on it. In the wide shot it lies on its back"""
    p=step(t); z=gz(SY); R=S.R_; q=int(math.floor((step(R)-STF)*8+1e-6)); down=q>=3; f=FX(t,.95,shadow=.42,shadow_blur=10,shadow_off=(6,8))
    if down: X,Y,HS,ro=-6,322,250,{3:-94,4:-81}.get(q,-86)
    else: u=(.22,.5,.8)[q] if q>=0 else 0; X,Y,HS,ro=lerp(SX,-6,u),lerp(SY,322,u),lerp(236,250,u),-((0,3,-2,6)[q+4] if -4<=q<0 else 0)-(0 if q<0 else (15,36,64)[q])-2
    gl=0 if down else .22+.15*sin(p*1.7); back_=dict(contrast=.94,bright=.90) if R<3.2 else {}
    contact(S,X-(100 if down else 0),Y-(0 if down else 5),190 if down else 104,16,.55,z=z)
    S.sprite(STAT,X,Y+(6 if down else 0),h=HS,rot=ro,anchor=(.5,1),z=z,glint=gl,**{**f,**back_})
    if q in(3,4): dust(S,X-118,Y+66,q-3,z)
    if R<CUT0:      # the snail goes up his front, foot on the gold, pale so that one sees it at once; its weight brings him down, and it rides him to the ground
        c=min(7.2,(p-.5)*1.5); n=math.floor(c); u=n+smooth(c-n); pale=dict(flat=.16,flatcol=(1.,.98,.80),bright=1.42,tint=(1.10,1.04,.86)); sh_=dict(flat=.22,flatcol=(1.,.92,.86),bright=1.35,tint=(1.1,.92,.92)); pose=dm.snail_crawl(p,1.5); sx_,sy_,sr=SX-40-1.2*u,SY-20-18*u,81+(ro+2); fc_='happy'
        if q>=0: k=(.2,.6,1.,1.,1.)[min(4,q)]; a_=math.radians(ro); lx,ly=lerp(-48,30,k),-150; sx_,sy_=X+lx*cos(a_)-ly*sin(a_),Y+lx*sin(a_)+ly*cos(a_)-(20,46,30,0,8)[min(4,q)]*(q<5); sr=(60,34,8,0,0)[min(4,q)]; pose=dm.snail_hide(1. if q<5 else .5 if q<6 else 0.) if q<7 else {}; fc_='shock' if q<3 else 'blink' if q<6 else 'happy'
        S.snail.draw(sx_,sy_,54 if q<0 else 60,t=t,pose=pose,face=fc_,flip=False,rot=sr,z=z-2,seed=14,parts_fx=dict(foot=pale,neck=pale,head=pale,shell=sh_),**{**f,'shadow':.55})
STF=3.5      # the scene's own second at which he begins to fall; he hits the ground at 3.875
def dust(S,x,y,n,z):
    """little clouds of dust as a penman draws them: three curls with an ink line"""
    def f(c):
        for x0,r in((-92,17),(-58,24),(-20,18),(24,20),(62,25),(98,16)):
            c.drawCircle(x0,-r*.6,r,skia.Paint(AntiAlias=True,Color=0xFFE2D0A4)); c.drawCircle(x0,-r*.6,r,skia.Paint(AntiAlias=True,Color=0xFF4A3018,Style=skia.Paint.kStroke_Style,StrokeWidth=2.6)); q=skia.Path(); q.addArc(skia.Rect.MakeXYWH(x0-r*.5,-r*1.1,r,r),200,230); c.drawPath(q,skia.Paint(AntiAlias=True,Color=0xFF7A5630,Style=skia.Paint.kStroke_Style,StrokeWidth=2.))
    S.draw2d(f,key='dust',w=260,h=90,x=x,y=y,z=z-4,sx=.95+.2*n,sy=.55-.15*n)
PT=(-110,-10)
GX,GY,GH=-412,474,392
HATB=1.875      # the blast that takes his hat off
CROWD=[('vil_bluelady',-10,190,262,21,3.0,False),('vil_orange',92,184,252,22,3.25,False),('vil_rosegown',196,190,256,24,2.75,False)]      # name, x, y of the (hidden) feet, height, seed, when (gags' clock) each of them throws the hat away, looks left at first
CROWD_OUT=7.27      # the near tree of the fast pan passes before them; behind it they are gone
def crowd(S,t):
    """three women on the wall of the town, against the sky: the red hat, the ordered smile, all turned to his statue. When the man below laughs, they look round at him and throw their hats up, one after the other"""
    p=step(t); R=S.R_
    if R>=CROWD_OUT: return
    for i,(n_,x,y,h,sd,t0,fl) in enumerate(CROWD):
        P_=getattr(S,n_); a=p-t0-.5; f=FX(t,.84,shadow=.42,shadow_blur=10,shadow_off=(5,8)); side=P_.rig.get('side',{}); up=P_.rig.get('up',{}); j=int(round((p-HATB)*8)); hop=0; po={**side,'order_hat':(0,0,0,1.25,1.25)}; fc='order'; show=('order',)
        if a>=0: k=int(round(a*8)); k=k if a<1.7 else (0,0,0,0,3,3,3,3)[(k+3*i)%8]; po=dict(up); po['head']=(-8,4,-6,2)[k%4]; po['torso']=(-3,2,-2,3)[k%4]; fc='happy'; show=(); hop=(0,16,10,0)[k%4] if a<1.7 else 0      # later they only stand and watch
        elif j>=0: fc='shock' if j<5 else 'order' if a<-.375 else 'happy'; po['head']=(6 if j<4 else 3); fl=True      # what was that noise? They turn round to him
        if j>=0: fl=True
        P_.draw(x,y-hop,h,t=t,pose=po,face=fc,show=show,flip=fl,z=880,seed=sd,**f)
        if 0<=a<1.75: u=a+.10; S.sprite(C+'redhat.png',x+(-62,46,66)[i]*u,y-h-14-560*u+400*u*u,w=78,rot=(300,-240,260)[i]*u,z=870,edge=.85,**f)
    S.sprite(C+'wall_front.png',-420,-260,scale=1/1.6,anchor=(0,0),z=900,**FX(t,.84,shadow=0))      # the wall they stand behind
def redhat(S,t):
    """in front of everybody, near to us: the man in the red hat, stiff, with the same neat smile. The horn blows the hat away; the wind goes through his hair, eyes shut; he laughs, mouth wide open, his whole body shaking. Nothing ever passes in front of him"""
    p=step(t)
    if p>=5.2: return
    P_=S.vgreen; j=int(round((p-HATB)*8)); y0_=0; side=P_.rig.get('side',{}); up=P_.rig.get('up',{}); x,y=GX,GY; fc='order'; po={**side,'order_hat':(0,0,0,1.3,1.3)}; show=('order',); hop=0; sq=1.; hair=None; y+=150*ramp(p,4.6,5.125)
    if j>=0:
        show=()
        if j<4: po={**side,'torso':(13,10,6,3)[j],'head':(14,17,9,4)[j],'armL':side.get('armL',0)+(34,28,16,8)[j],'armR':side.get('armR',0)-(34,30,18,8)[j]}; fc='shock'; hair=j; x+=(8,14,14,12)[j]      # what was that?
        elif j<9: w=(0,-3,-6,-4,-6)[j-4]; po={**side,'torso':(0,-4,-6,-6,-6)[j-4],'head':-10+w,'armL':side.get('armL',0)+20,'armR':side.get('armR',0)-20}; fc='blink'; hair=j; x+=12      # eyes shut, the wind in his hair
        else: a=j%4; b=a%2; po={**side,'torso':(-9,-5,6,1)[a],'head':(-17,-9,3,-7)[a],'armL':(46,38,30,40)[a],'foreL':(-104,-96,-88,-98)[a],'armR':(-40,-34,-22,-34)[a],'foreR':(96,90,78,92)[a]}; fc='laugh'; hop=(0,15,0,12)[a]; sq=(1.035,.975,.955,1.02)[a]; x+=12+(0,3,0,-3)[a]
    if 14<=j<23: q=P_.rig.get('point',{}); a=j%4; po.update({'armR':PT[0]+(0,-5,3,-3)[a],'foreR':PT[1]+(0,-4,3,-2)[a]}); po['head']=(-12,-5,1,-6)[a]; fallen=S.R_>=STF-.01; po['armR']+=38*fallen; po['head']+=10*fallen      # the hats fly: he points at them, the other hand on his belly
    z=gz(y); f=FX(t,1.,shadow=.42,shadow_blur=12,shadow_off=(6,9)); contact(S,x,y+2,120,18,.5,z=z)
    M=P_.solve(x,y-hop,GH,pose=po,squash=sq,seed=15,t=t)
    if hair is not None: S.sprite_m(C+f'hair_{hair%4}.png',M['head']@np.array([[.64,0,200-.64*140],[0,.64,60-.64*240],[0,0,1.]]),z=z,edge=.85,**f)      # the picture is made double size, head pixel (x,y) at (2x-260,2y+120); here a little larger, held at the crown of his head
    P_.draw(x,y-hop,GH,t=t,pose=po,face=fc,show=show,z=z,seed=15,squash=sq,**f)
    if 0<=j<12: u=(j+.6)/8; S.sprite(C+'redhat.png',GX+30+330*u,GY-GH-4-470*u+190*u*u,w=112,rot=25+430*u,z=z-20,edge=.85,**f)
# ------------------------------------------------ gag 1: the hunt goes home
SOLO=8.0      # pose at which the hunt goes over from the one place to the other, far below the picture
HK,HG=.74,318      # during the gag of the hats: the size of the hunting party and where its feet stand; later 1 and 402
def march(p,R=0.): return -490-150*(1-smoother(clamp((R-14.6)/.75))) if CUT1<=R else keys(p,[(0,-1290),(1.0,-1130),(2.6,-898),(3.2,-884),(5.5,-860)],lambda u:u) if p<SOLO else -490
BODY=('body','head','earL','earR','legR','legL','tail','eye','spear')
BLAST=(99.,99.5)       # (not used now: the horn rabbit turned round and blew at the first carrier)
def turnk(p,a):
    """paper figure turning round at time a: thin for one pose"""
    return .35 if a<=p<a+.125 else 1.
def hunt(S,t):
    """a pole with a hunter on it, carried home by two rabbits, a third behind them. During the gag of the hats they come up at the left, small, behind the horn, and mark time; later, in the wide shot, they stand nearer to us. The horn rabbit has run ahead"""
    p=step(t); R=S.R_; x=march(p,step(R)); solo=p<SOLO; mv=solo or CUT1<=R<15.35; k_,g=(HK,HG+150*ramp(p,4.7,5.3)) if solo else (1.,402); z=gz(g); h=262*k_; f=FX(t,1.,shadow=.42,shadow_blur=10,shadow_off=(5,8)); hz=dict(flat=.12,flatcol=(.52,.58,.66),contrast=.92) if solo else {}; f={**f,**hz}; fa={**f,'shadow':.2}; late=p>14.4
    if 10.5<R<CUT0: return      # they have carried him off; after the insert they come by once more
    def w(q,rate,amp=1.): return dm.beast_walk(p+q,rate,amp) if mv else dict(head=2*sin(p*2+q*9),earL=5*sin(p*3+q*5),root=(0,0,0))
    def low(q): r_=q.get('root',(0,0,0)); return {**q,'root':(r_[0],r_[1]*k_,r_[2]*k_)+tuple(r_[3:])}
    hit=1.875<=p<2.375; n=int(p*8+1e-6); py0=g-190*k_; bob=-7*k_*abs(sin(2*pi*p*1.25)) if mv else 0
    dip=((14,-6,16,4,12,-4,8,0)[int((p-1.875)*8+1e-6)]*k_ if hit else 0); py=py0+bob; sw=4.*sin(2*pi*(p-.18)*1.25) if mv else 1.4*sin(p*2); sw+=(9*sin(p*19) if hit else 0); roll=dip*.32+.8*sin(p*5)
    xs=x-385*k_
    for dx,w_ in((-385,90),(-205,95),(228,95),(392,90),(10,250)):
        if not(solo and dx==392): contact(S,x+dx*k_,g-((13 if solo else 6)*k_ if dx!=-385 else 11*k_) if dx!=10 else g+2,w_*k_,16*k_,.5 if dx!=10 else .22,z=z)
    S.rabbit_spear.draw(xs,g+1,h*.93,t=t,pose=low(add(w(.3,1.0,.9),dict(head=7,earL=-26,earR=-20,spear=6))),face=pick(p,[(0,'angry'),(14.4,'shock')]),z=z,seed=5,**f)
    # carriers: in front a proud one with upright ears, behind a tired one with one ear down. The front one is the one who shares the joke with us
    e=8*sin(p*31); fw=pick(p,[(0,'smug'),(1.875,'shock'),(2.125,'front'),(2.5,'front_blink'),(2.625,'front'),(2.75,'front_happy'),(3.125,'happy'),(4.0,'front_happy'),(4.375,'front_blink'),(4.5,'front_happy'),(4.75,'smug'),(14.4,'shock')])
    pa=add(w(.0,1.5,1.25),dict(head=-6 if not fw.startswith('front') else 0,earL=52 if not fw.startswith('front') else 0,earR=44 if not fw.startswith('front') else 0))
    if 1.875<=p<2.125: pa=dict(root=(-9 if n%2 else -5,0,0),head=-15+(4 if n%2 else 0),earL=-20+e,earR=-14-e,legL=20*(1 if n%4<2 else -1),legR=-18*(1 if n%4<2 else -1),armR=3)
    if 3.125<=p<4.0: pa=add(w(.0,1.5,1.25),dict(head=-15,earL=60,earR=52))      # he looks up at the laughing man
    fr=pick(p,[(0,'calm'),(9,'front'),(10,'calm'),(14.375,'front_shock'),(14.75,'calm')])
    pb=add(w(.4,1.25,.8),dict(head=5 if fr=='calm' else 0,earL=0 if fr!='calm' else 30,earR=0 if fr!='calm' else -34))
    cr=((S.rabbit_spear,228*k_,low(pa),fw,6,h*1.04),(S.rabbit,-205*k_,low(pb),fr,3,h*.98))
    for P_,dx,po,fc,sd,hh_ in cr: P_.draw(x+dx,g,hh_,t=t,pose=po,face=fc,hide=('spear',),z=z,seed=sd,**f)
    # the hunter hangs by hands and feet, his seat the lowest point; the feet come out of the hem of his coat
    k=sin(p*13)*(1 if 1.8<p<2.8 or 3.6<p<4.4 else .15); A=HUNT; pose={**{n_:v for n_,v in A['pose'].items()}}; pose=add(pose,dict(armL=3*k,armR=3*k,legL=-3*k,legR=3*k,head=7*sin(p*3.1)+5*k,torso=2*k))
    hf=pick(p,[(0,'scared'),(1.875,'shock'),(2.75,'scared'),(3.625,'sad'),(3.75,'blink'),(3.875,'sad'),(4.25,'scared'),(14.4,'shock')]); q=S.vil_pointer; M=q.draw(x+A['x']*k_,py+A['y']*k_+dip*.4,A['h']*k_,t=t,pose=pose,face=hf,rot=A['rot']+sw*.6,z=z,seed=8,**f)
    S.sprite(C+'pole.png',x+8*k_,py+dip*.3,w=580*k_,rot=roll,z=z,**{**FX(t,1.,shadow=.4,shadow_blur=8,shadow_off=(4,8)),**hz})
    for pt,pr in A['ties']: a=q.point(M,pt,*pr); S.sprite(C+'rope.png',a[0],py+dip*.3+(a[0]-x-8*k_)*math.tan(math.radians(roll)),h=44*k_,rot=roll,z=z,**f)
    for P_,dx,po,fc,sd,hh_ in cr: P_.draw(x+dx,g,hh_,t=t,pose=po,face=fc,hide=BODY,z=z,seed=sd,**fa)
    if not solo:
        b=(n%4)<2; po=add(w(.2,1.6,1.2),dm.play(p,'rabbit_horn') if not late else dict(horn=62,head=-8,armR=16)); po['root']=(po.get('root',(0,0,0))[0],0,0,1.08,1.); S.rabbit_horn.draw(x+392,g+4,h*.92,t=t,pose=po,face='happy' if not late else 'shock',z=z,seed=4,**f)
HARE=(-674,472,300)      # where the horn rabbit stands while he blows, his size
def horn(S,t,front=False):
    """the horn: small and fat, blows with the whole body. He runs ahead of the hunt, plants himself before the man in the red hat, fills his cheeks, blows into his face; then he lets the horn sink and laughs with him"""
    p=step(t)
    if p>=5.5 or front!=(HATB<=p<HATB+.5): return      # while he blows, the horn is before the man's face
    x,g,h=HARE; j=int(round((p-HATB)*8)); y_=0
    if j<-3: u=clamp((p-1.0)/.5); x-=210*(1-u); po=add(dm.beast_walk(p,2.,1.3),dict(horn=20,head=4)); y_=26*abs(sin(u*2*pi)); fc='smug'
    elif j<0: i=j+3; po=dict(root=((-9,-15,-18)[i],0,0,(1.02,.97,.94)[i],(1.,1.04,1.07)[i]),head=(-6,-12,-15)[i],horn=(6,2,0)[i],earL=(10,24,34)[i],earR=(8,18,26)[i],armR=(-4,-10,-12)[i]); fc='angry'
    elif j<4: i=j; po=dict(root=((13,11,12,7)[i],0,0,1.07,1.),head=(-14,-13,-14,-9)[i],horn=((-10,0,0,1.18,1.30),(-9,0,0,1.10,1.18),(-10,0,0,1.15,1.26),(-6,0,0,1.04,1.06))[i],earL=(-34,-24,-32,-10)[i],earR=(-26,-18,-26,-8)[i],armR=(-12,-10,-12,-6)[i],legL=8,legR=-6); fc='blink'; y_=(10,4,8,0)[i]
    elif j<9: i=j-4; po=dict(root=(-3,0,0),head=(-4,-8,-10,-10,-12)[i],horn=(20,44,58,56,58)[i],earL=(0,14,20,16,20)[i],earR=(0,10,16,12,16)[i],armR=(4,14,20,18,20)[i]); fc='us' if i in(2,3) else 'happy'; x+=(2,8,14,18,20)[i]      # he looks what he has done
    else: a=(j+1)%4; po=dict(root=((-6,3,5,-1)[a],0,0,1.,(1.03,.98,.96,1.01)[a]),head=(-16,-6,2,-9)[a],horn=(58,50,46,54)[a],earL=(26,-8,-16,12)[a],earR=(20,-6,-12,10)[a],armR=(20,14,12,18)[a],legL=(0,10,0,-6)[a],legR=(0,-8,0,6)[a]); fc='happy'; y_=(0,14,0,11)[a]; x+=20      # and laughs with him, in time with him
    e_=44 if not 0<=j<4 else 62; po['earL']=po.get('earL',0)+e_; po['earR']=po.get('earR',0)+e_-8
    po['armR']=po.get('armR',0)-(30 if j<4 else 6)
    g+=150*ramp(p,4.6,5.125); z=gz(g); f=FX(t,1.,shadow=.42,shadow_blur=12,shadow_off=(6,9)); contact(S,x,g+2,104,17,.5,z=z)
    M=S.rabbit_horn.draw(x,g-y_,h,t=t,pose=po,face=fc,z=z,seed=4,**f)
    if 0<=j<3: blast(S,*HORN(S,M),z,j)
HUNT=dict(x=152,y=-12,h=345,rot=-128,pose=dict(torso=58,head=-14,armL=84,armR=-150,foreR=-4,legL=-6,shinL=-4,legR=4,shinR=0),ties=(('foreR',(60,190)),('shinR',(70,190))))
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
    ex,ey,eh=532,g-14,372; im=pick(p,[(0,'easel_back'),(8.875,'easel_A'),(10.0,'easel_back'),(11.125,'easel_B')]); sx=flipx(p,(8.75,9.875,11.0)); work=10.125<=p<11.0; sh=3*sin(p*40) if work else 0
    [contact(S,ex+a_,ey+b_,w_,11,.5,z=z) for a_,b_,w_ in(((-74*sx,-3,52),(2,-19,40),(78*sx,-3,52)) if dusk(t)<=0 else ((-72*sx,0,60),(2,-16,46),(80*sx,0,60)))]; work and sitter(S,t,p,g,z,f)      # while he paints he is behind the panel
    if sx<1: S.sprite(C+im+'.png',ex,ey,h=eh,anchor=(.5,1),z=z,crop=(0,.622,1,1),**f); S.sprite(C+im+'.png',ex,ey,h=eh,sx=sx,anchor=(.5,1),z=z,crop=(0,0,1,.624),**f)      # only the panel turns
    else: S.sprite(C+im+'.png',ex+sh,ey,h=eh,anchor=(.5,1),rot=sh*.4,z=z,**f)
    painter(S,t,p,g,z,f); work or sitter(S,t,p,g,z,f)
    if 9.75<=p<10.125: tug(S,p,z,f)
    if p>=10.25:      # the painter gets some of it
        for j,(a,b,r_,c) in enumerate(((385,430,17,(.80,.14,.08)),(432,285,14,(.10,.28,.62)),(494,405,12,(.93,.72,.20)))):
            if p>=10.25+.25*j: q=S.painter.point(S.M_p,'head',a,b); k=1-.9*dusk(t); S.points([q],[[r_*1.5,r_*1.5]],(c[0]*k,c[1]*k,c[2]*k,1),rot=70*j,img=C+'splat.png',z=z)
    a=p-11.375
    if 0<=a<.5: k=[.40,.60,.52,.36][int(a*8)]; S.draw2d(goldstar,key='goldstar2',w=130,h=130,x=ex+40,y=ey-318,z=z-5,rot=[0,14,4,18][int(a*8)],sx=k,sy=k,edge=.6)      # a star of gold leaf with an ink line, as in a painted sky
    if 10.1<=p<11.25:      # drops of paint fly from his brush, over the edge of the panel, to her: each one keeps its own way
        r=np.random.RandomState(21); COL=[(.60,.13,.09),(.13,.23,.43),(.76,.56,.19),(.82,.77,.66),(.16,.33,.22)]
        for i in range(34):
            t0=10.12+.022*i+r.uniform(0,.03); hit=i%3==0; x0,y0=ex+(r.uniform(-140,-118) if i%2 or hit else r.uniform(-90,100)),ey-(r.uniform(250,340) if i%2 or hit else r.uniform(352,372)); T=r.uniform(.42,.6); x1,y1=(270+r.uniform(-14,30),g-r.uniform(205,265)) if hit else (ex+r.uniform(-250,170),g-r.uniform(-4,60)); hgt=r.uniform(60,130); w_=r.uniform(11,21); c=COL[r.randint(5)]; u=(p-t0)/T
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
    joy=11.375<=p<12.9; hop=0
    if joy: n=int(round((p-11.375)*8)); hop=(0,12,18,8,0,0,12,18,8,0,0,0,0)[min(n,12)]; pose=dict(torso=(2,-3,-5,-3,2,3,-3,-5,-3,2,3,3,3)[min(n,12)],head=(-10,-12,-10,-6,8,12,-8,-10,-6,8,13,13,13)[min(n,12)],foreR=(-30,-52,-60,-52,-40,-36,-52,-60,-52,-44,-40,-40,-40)[min(n,12)],pot=6*sin(p*14))
    contact(S,x+4,g,200,20,z=z); S.M_p=M=S.painter.draw(x,g-2-hop,H,t=t,pose=pose,seed=3,z=z,flip=turn,**f)
    if 11.375<=p<14.4: S.sprite_m('assets/cut/s06/smile_painter_rig.png',M['head']@np.diag([1/3,1/3,1.]),z=z,**FX(t,1.))      # the smile she had to wear in s06; now it is her own
    if p<9.75: a=S.painter.point(M,'foreR',318,42); S.draw2d(brush,key='brush',w=110,h=20,x=a[0]+4,y=a[1]-2,z=z,rot=-28+14*st if act else -62,**{**f,'shadow':.2})
def sitter(S,t,p,g,z,f):
    x=806; H=410; lean=ramp(p,8.875,9.1)*.35+ramp(p,9.9,10.1)*.75-ramp(p,11.,11.25)*1.1; face=pick(p,[(0,'vain'),(8.375,'waiting'),(9.125,'shock'),(9.625,'insulted'),(11.125,'pleased'),(12.75,'vain'),(14.5,'shock'),(15.1,'waiting')])
    pose=hh.preen(p)
    if 8.375<=p<8.875: pose=dict(head=8,torso=2,armL=6,foreL=-8,armR=-6,foreR=10)
    if 8.875<=p<9.125: pose=dict(head=10,torso=-2,armL=2,foreL=-4,armR=-6,foreR=6)
    if 9.125<=p<9.625: pose=dict(head=-4,torso=3,armL=34,foreL=-46,armR=-46,foreR=-60,legL=5,legR=-5)
    if 9.625<=p<10: q=sin((p-9.625)*50); pose=dict(head=-9+3*q,torso=3,armL=16,foreL=-26,armR=-10,foreR=10+4*q)
    if 9.75<=p<10.125: i=int((p-9.75)*8+1e-6); lean=(2.2,2.6,1.7)[i]; face=('insulted','insulted','insulted')[i]; pose=dict(head=(-6,-4,-10)[i],torso=(-6,-8,4)[i],armL=(70,74,60)[i],foreL=(22,16,20)[i],armR=-24,foreR=6,legR=-8)
    if 10.125<=p<11: q=sin(p*41); c=sin(p*29); pose=dict(head=7+3*c,torso=-6,armL=50+13*q,foreL=26+22*c,armR=-20-8*c,foreR=-10,legL=3*q)
    if 11.<=p<12.75: pose=dict(head=-8+2*sin(p*5),torso=2,armL=26 if p<11.75 else 12,foreL=36 if p<11.75 else -6,armR=-10,foreR=16)
    if p>14.5: pose=dict(head=-9,torso=-2,armL=10,foreL=0,armR=-6,foreR=8)
    contact(S,x,g+4,420,26,.34,z=z); [contact(S,x+a_,g+b_,44,10,.55,z=z) for a_,b_ in((-52,5),(50,2))] if dusk(t)<=0 else contact(S,x,g+4,140,16,.5,z=z); hop=-20*sin(pi*clamp((p-9.125)/.25)) if 9.125<=p<9.4 else 0
    S.sprite(K+'tub.png',x,g+H*.012,w=H*.29,anchor=(.5,1),z=z,**f); M=S.sitter.draw(x-42*lean,g+hop,H,t=t,pose=pose,face=face,z=z,seed=11,rot=-7*lean,**f); S.M_s=M
    if 10.125<=p<14.5: a=S.sitter.point(M,'foreL',100,330 if p<11 else 262); S.draw2d(brush,key='brush',w=110,h=20,x=a[0]-(14 if p<11 else 0),y=a[1],z=z,rot=(-160+30*sin(p*41)) if p<11 else -112,**{**f,'shadow':.2})
    elif p>=14.5: q=clamp((p-14.5)/.3); S.draw2d(brush,key='brush',w=110,h=20,x=664-10*q,y=282+(g+6-282)*q*q,z=z,rot=-112-60*q,**{**f,'shadow':.2})      # the sun: he lets it fall
# ------------------------------------------------ gag 4: the windows
ZT,ZM,ZC=330,900,260
EYES=[(405,-174,40,0,ZT,12.375),(455,-174,40,0,ZT,12.375),(296,-48,44,0,ZT,12.5),(372,-54,44,0,ZT,12.5),(213,22,32,0,ZM,12.625),(251,20,32,0,ZM,12.625),(-72,12,44,0,ZM,12.75),(-138,12,44,0,ZM,12.75),(-352,-80,40,0,ZC,12.875),(-422,-78,52,0,ZC,12.875),(-495,-80,46,0,ZC,13.),(-861,-452,54,0,ZC,13.25),
 (880,-128,42,0,ZT,12.625),(611,-236,44,0,ZT,12.75),(702,-248,50,0,ZT,12.875),(761,-250,50,0,ZT,12.875),(814,-250,40,0,ZT,13.),(721,-80,50,0,ZT,13.25),(776,-80,50,0,ZT,13.25)]      # the last two are the ones of the insert; they sit where the scan had two round plaques
SHUT=[2,2,3,3,4,4,5,5,4,4,4,0, 0,3,1,1,1,2,2]
WAVE0=11.875      # the order; from here the eyes shut, the nearest to him first      # at the end they shut in six groups, from the edges towards the Fool's tower
def eyes(S,t):
    """by day they close in small groups (11.2 to 12.0), at dusk they open once more and close again, group by group; every eye has a half shut stage"""
    p=step(t); R=S.R_; q=step(R); fx_,fy_,_=keys(t,FOC); d=dusk(t)
    for i,(x,y,w,ro,z,t0) in enumerate(EYES):
        a=q-(WAVE0+.125*int(clamp((math.hypot(x+196,y+300)-150)/150,0,5))) if R>=9 else -9.; f=FX(t,.95); e1=15.42+(i*7%18)*.019; e2=15.94+.078*SHUT[i]; again=e1<=R<e2+.085
        if i in(12,17,18) and R>=9: a=-9. if R<CUT0 else 9.      # the house of the insert keeps its two eyes open until he commands it to look
        k=1. if a<-.13 else .46 if a<0 else 0.
        if 11.<R<CUT0 and a<0: f=dict(f,bright=1.+.45*clamp((R-11.)/.6))      # in the shadow of the order the open eyes stay bright
        if again: f=dict(emit=.55*d,bright=1-.1*d,tint=(1,lerp(1,.62,d),lerp(1,.30,d))); k=.46 if R<e1+.07 or R>=e2 else 1.
        if i in(4,5) and R<CROWD_OUT: continue      # the women stand before this house
        S.points([[x,y]],[[w*1.25,w*.95]],(.05,.02,.03,.8*(1-d)),z=z)
        if k>0:
            tx,ty=(-180,300) if again else (-206,-420) if 11.<=R<CUT0 else (fx_,fy_); dx,dy=tx-x,ty-y; n=math.hypot(dx,dy)+1e-6; m=min(1,n/260); lx,ly=dx/n*m,dy/n*m
            wd=1.14 if (9.1<p<9.6 or -.4<a<-.13 or 11.75<=q<CUT0) else 1.
            if (p*8+i*13)%37<1 and not again and a<-.5 and not 11.<R<CUT0: S.sprite(C+'eye_shut.png',x,y,w=w,rot=ro,z=z,**f); continue
            S.sprite(C+'eye_white.png',x,y+w*.05*(k<1),w=w*wd,rot=ro,sy=k,z=z,**f); S.sprite(C+'eye_pup.png',x+lx*w*.13,y+ly*w*.055+w*.05*(k<1),w=w*wd,rot=ro,sy=k,z=z,glint=.5,**f); S.sprite(C+'eye_lid.png',x,y-w*.02*(wd>1)+w*.06*(k<1),w=w*wd,rot=ro,sy=.7 if k<1 else 1.,z=z,**f)
        else: n=0<=a<.125; S.sprite(C+'eye_shut.png',x,y,w=w*(1.28 if n else 1.),rot=ro,sy=.8 if n else 1.,z=z,**f)
# ------------------------------------------------ the Marotte
HOPS=[(2.625,-1010),(3.125,-950),(3.625,-912),(4.125,-878),(4.625,-840)]            # behind the hunt, on the clock of the gags
WIDE=[(10.25,-540,508),(10.625,-390,508),(11.0,-240,508),(11.375,-80,508),(11.75,62,508),(14.875,62,508),(15.25,-12,488),(15.625,-76,468),(16.0,-132,449),(16.375,-180,432),(99,-180,432)]   # in the wide shot, on the scene's own clock: she comes, stops, sees him, and sets off to the left, to the foot of his tower
HW=430      # near to us in the wide shot: her face must be read
def marotte(S,t):
    """The Marotte hops after the hunt. In the wide shot the violet light flares: she stops dead; her eyes go to it, then her whole head; she looks up at him, a beat, she knows him, a jump for joy. After the insert she sees that he is sad and hops off to him, to the left, before anything else moves. She keeps some of her red in the dark"""
    p=step(t); R=S.R_; q=step(R); H=300
    if p<2.625: return
    j=0; sq=1.; wide=q>=10.25; p_=q if wide else p; L=WIDE if wide else [(a,b,556) for a,b in HOPS]+[(5.1,-750,556),(99,-750,556)]; x,g=L[-1][1:]
    for (a,xa,ya),(b,xb,yb) in zip(L,L[1:]):
        if a<=p_<b: u=min(1,(p_-a)/.3) if b<99 else 1; mv=xb!=xa; x=lerp(xa,xb,smooth(u)) if mv else xa; g=lerp(ya,yb,smooth(u)) if mv else ya; j=sin(pi*u) if mv else 0; sq=.86 if (mv and 1<=(p_-a)/.3<1.5) or (not mv and p_-a<.12) else 1.; break
    H=lerp(HW,HW*.80,clamp((508-g)/76)) if wide else 300; z=gz(g); lean=9*(j-.3) if j else 0; face='worry'; ear=0; up=0; po={}; sw=None
    if wide and q>=11.75:
        look=lambda k,a:(dict(head=(a,0,0),eyes=(0,-58*k,-52*k),brows=(0,-52*k,-60*k),mouth=(0,-34*k,-30*k)))      # the head turned: the features go up and to the left
        i=int((q-11.75)*8+1e-6)
        if q<CUT0: lean=(0,0,9,13,13,12,-3,-5)[min(7,i)]; up=(0,0,0,0,0,0,34,0)[min(7,i)]; sq=(.80,1.,1.03,1.,1.,1.,1.06,.9)[min(7,i)]; ear=(30,30,24,8,8,4,-20,14)[min(7,i)]; po=look((0,0,1,1,1,1,1,1)[min(7,i)],(0,0,-24,-30,-30,-29,-17,-16)[min(7,i)]); face=('shock','shock','shock','wonder','wonder','wonder','delight','delight')[min(7,i)]; sw={'eyes':'left'} if i==1 else {'eyes':'up'} if 3<=i<6 else None
        elif q<14.875: lean=8; po=look(1,-26); face='sad'; sw={'eyes':'up'}; ear=14; sq=.93
        else: lean=-13+7*j; po=look(1,-6-10*j); face='delight' if q<15.6 else 'happy'; sw=None
        if q>=16.3: lean=9; po=look(1,-26); face='wonder'; sw={'eyes':'up'}; j=0; sq=1. if q>=16.375 else .88
        if q<14.875: j=0
    elif j: lean+=0
    k=H/300.; f=FX(t,1.,shadow=.42,shadow_blur=9,shadow_off=(5,8)); d=dusk(t); f.update(flat=d*.36,flatcol=(.16,.02,.03),tint=(1.,1-.45*d,1-.50*d)); contact(S,x,g+2,80*k*(1-.4*j),16*k,.5,z=z)
    S.mar.draw(x,g-(66*j+up)*(k if not wide else 1.15),H,t=t,squash=sq,face=face,swap=sw,pose=padd(dict(root=(lean,0,0),head=lean*.5,crest=-14*j+6-ear*.5,earL=16*j-5-ear*.4,earR=-16*j+5+ear*.4,thread=12*sin(p*7)),po),z=z,seed=9,**f)
# ------------------------------------------------ the insert: he wants to be seen
HEADK=1.0      # one pixel of his body is one pixel of the picture
LID=(1.,1.,1.,1.,.82,.56,.30)      # the lids of the last house, pose by pose; then they are shut
# since 24 Dec, 10:10: the poses are played in this order (the number is the pose, one eighth of a second each); the command is two poses shorter, so that the sun can be held, wide awake with shock, for three
HIM=(1,3,2,4,6,7,8,9,10,11,12,13,14,15,16,16,16,17,18,19,20); LNN=(0,0,4,5,6)+HIM[5:]      # him; the lids of the last house
def insert(S,R):
    """12.75-14.75. Head and shoulders of the Fool, crown on. LOOK AT ME: the open hand, the mouth wide. The last house with open eyes looks at him, and slowly, slowly shuts them. His mouth closes, he waits, his face falls; he shuts his eyes; and when he opens them they are gold, and the Compass is up."""
    u=R-CUT0; p=step(R); v=step(u); nq=int(v*8+1e-6); n=HIM[min(nq,len(HIM)-1)]; ln=LNN[min(nq,len(LNN)-1)]; cpu=getattr(S,'cpu',0); gold=n>=12; dk=DK[max(0,min(8,n-12))]; pu=smooth(clamp(u/2.)); S.camera(10*pu,-14*pu,60*pu,1.+.05*pu); S.post.update(vig=.36,vcol=(.34,.26,.34),bloom=.42,paper=.45,sat=1.05,contrast=1.02)
    S.sprite(P+'sky_day.png',120,-110,w=2700,z=2600)
    if dk>0: S.sprite(P+'sky_dusk.png',120,-110,w=2700,z=2600,opacity=min(1,dk*1.35))
    S.nq=nq
    if n<16: litsun(S,n,p)
    if not cpu:
        if S.w10 is None: S.w10=_mod('s11_w10','scenes/s10/world.py')
        with S.group(keep=True) as g: S.w10.rift(S,-960,-470,470,side=1.)
        S.w10.tear(S,-960,-470,270,R,.85,5,g)
    S.sprite('assets/plates/s02/far3.png',60,170,w=2500,anchor=(.5,0),z=1800,flat=.22+.60*dk,flatcol=tuple(lerp(a,b,min(1,1.6*dk)) for a,b in((.62,.62),(.76,.20),(.88,.14)))); mx,my,mk=250,720,.98; S.sprite(C+'h_middle.png',mx,my,scale=mk/2,anchor=(.5,1),z=700,flat=.14+.30*dk,flatcol=tuple(lerp(a,b,min(1,1.6*dk)) for a,b in((.50,.30),(.62,.08),(.76,.09))))
    for ex,ey in((557,435),(451,435)): S.sprite(C+'eye_shut.png',mx+(ex-752)*mk,my+(ey-992)*mk,w=70*mk,z=700,flat=.14,flatcol=(.50,.62,.76))      # the red house has obeyed nobody: it sleeps already
    # the last house
    hx,hy,hk=205,-330,1.5; f=dict(shadow=.4,shadow_blur=22,shadow_off=(10,12)); S.sprite(C+'pcity.png',hx,hy,scale=hk,anchor=(0,0),tint=(1.-.26*dk,.97-.37*dk,.92-.36*dk),sat=1.2,contrast=1.1,z=60,**f)
    for i,(ex,ey,w) in enumerate(((237,249,132),(331,249,132),(513,164,74))):
        X,Y=hx+ex*hk,hy+ey*hk; m=ln+(2 if i==2 else 0); k=LID[m] if m<len(LID) else 0.; new=m==len(LID); S.points([[X,Y]],[[w*1.25,w*.95]],(.05,.02,.03,.8),z=60)
        if k>0:
            wd=1.1 if nq in(1,2) and k==1 else 1.; dy=w*.09*(1-k); S.sprite(C+'eye_white.png',X,Y+dy,w=w*wd,sy=k,z=60); S.sprite(C+'eye_pup.png',X-.95*w*.15,Y+.05*w*.07+dy,w=w*wd,sy=k,z=60,glint=.5); S.sprite(C+'eye_lid.png',X,Y+dy,w=w*wd,sy=max(.6,k),z=60)
        else: S.sprite(C+'eye_shut.png',X,Y+4*(not new),w=w*(1.2 if new else 1.05),sy=.85 if new else 1.,z=60)
    S.sprite(C+'bushB.png',330,720,w=430,anchor=(.5,1),z=30,tint=(.72,.78,.70),shadow=.3); S.sprite(C+'bushA.png',900,740,w=520,anchor=(.5,1),z=30,tint=(.72,.78,.70),shadow=.3)
    # him
    if n>=13: grab(S,R,p,n,dk); return
    sw=None; hc=lambda a:(a,0,0,1.,1.); up=dict(armR=-22,foreR=-128,h_compass=hc(-24)); low=dict(armR=-18,foreR=-96,h_compass=hc(-30)); down=dict(armR=-16,foreR=-24,h_compass=hc(-10))
    if n<4: ps=dict(up,root=((0,0,0),(2,14,-10),(0,4,-2),(1,8,-4))[n],torso=(4,-3,-1,-2)[n],head=(6,-9,-6,-8)[n],crest=(10,-16,-8,-10)[n],armL=(10,26,23,21)[n],foreLo=(96,134,132,133)[n]); fc='angry'; sw={'mouth':('flat','o','o','o')[n],'eyes':'wide'}      # LOOK AT ME
    elif n<7: i=n-4; ps=dict(up if i<1 else low,torso=(-2,0,1)[i],head=(-5,-3,0)[i],crest=(-2,4,8)[i],armL=(20,18,15)[i],foreLo=(122,106,82)[i]); fc=('shock','worry','worry')[i]; sw={'eyes':'left','mouth':('o','flat','flat')[i]}      # they are shutting. Really?
    elif n<9: i=n-7; ps=dict(low if i<1 else down,torso=(2,4)[i],head=(4,7)[i],crest=(14,20)[i],armL=(11,8)[i],foreLo=(48,20)[i]); fc='sad'; sw={'eyes':'wide'} if i==0 else {'eyes':'left'}
    elif n<11: i=n-9; ps=dict(down,torso=(5,6)[i],head=(12,14)[i],crest=(26,28)[i],armL=8,foreLo=10); fc='sad'; sw={'eyes':'down'}      # his face falls
    elif n<12: ps=dict(down,torso=6,head=14,crest=28,armL=8,foreLo=10); fc='sad'; sw={'eyes':'closed'}
    else: i=n-12; ps=dict(low if i<1 else up,torso=(1,-3,-4,-4)[i],head=(3,-5,-7,-7)[i],crest=(6,-10,-12,-12)[i],armL=6,foreLo=6); fc='power'; sw={'mouth':'flat' if i<2 else 'smirk'}      # gold
    ll=dict(shadow=.42,shadow_blur=16,shadow_off=(10,14),rim=.3)
    ps=add(dangle(R,1.0,1.5),{k_:v_ for k_,v_ in ps.items() if not isinstance(v_,tuple)},{k_:v_ for k_,v_ in ps.items() if isinstance(v_,tuple)})
    H=3130*HEADK; cz=S.fool.parts['h_compass']; z0=cz['z']; cz['z']=7.2      # the Compass behind the robe, so that its arc does not lie on his chest
    S.fool.draw(FGX,FGY,H,t=p,z=0,flip=True,seed=2,pose=ps,face=fc,swap=sw,show=('robe','crown','compass','openL'),sleeves='behind',parts_fx=dict(crown=dict(glint=.5),eyes=dict(emit=1.0) if gold else {}),**ll); cz['z']=z0
# the evening is his work: 14.375-15.375. He changes the Compass over to the other hand, below the picture; it comes up, open, round the sun; shuts; and pulls it down
SUNX,SUNY,SUNR=188.,-372.,88.; PULL=15.875; LEG=2664.
DK=(0,0,0,0,.16,.26,.54,.80,1.)
#        14.25 .375  .5   .625  .75  .875  15.0 15.125 15.25
SUND=(0,   0,   0,   0,    0,  -14,  200,  500,  880)      # how far the sun has been pulled down
TIPD=(0,   0,  520, -44, -24,  -38,  176,  476,  856)      # the points of the Compass
HALF=(0,   0,  15., 14.,  5.1, 4.9,  4.9,  4.9,  4.9)      # half the angle between its legs
def unproj(S,sx,sy,z=0):
    o=S.project(0,0,z); a=S.project(1,0,z); b=S.project(0,1,z); k=a[0]-o[0]; q=b[1]-o[1]; return (sx-o[0])/k,(sy-o[1])/q
def litsun(S,n,p,red=0.):
    """the sun he made in scene 5, small; when the Compass shuts on it the rays go out and the face falls asleep"""
    i=max(0,n-12); d=SUND[min(8,i)]; x,y=SUNX+d*.02,SUNY+d; held=i>=4; f=dict(screen=True,z=0); fl=dict(flat=.72*red,flatcol=(.86,.12,.04)) if n>=12 else dict(flat=.18,flatcol=(.45,.55,.75))
    if not held: q=int(p*4)%2; S.sprite('assets/cut/s05/sun2_rays.png',x,y,scale=SUNR/660*.94,rot=11.25*q,**dict(flat=.30*(n<12),flatcol=(.45,.55,.75)),shadow=.25,shadow_blur=6,shadow_off=(3,6),**f)
    S.sprite('assets/cut/s05/'+('sun2_asleep.png' if i>=5 else '../s11/h_sunshock.png' if i==4 else 'sun2_awake.png' if n>=12 else 'sun2q_awake.png'),x+((0,-3,3)[S.nq%3] if i==4 else 0),y,w=2*SUNR,sx=((.84,.92,.89)[(S.nq-14)%3] if i==4 else (.90,.93)[i%2]) if held else 1.,sy=((1.10,1.03,1.06)[(S.nq-14)%3] if i==4 else 1.05) if held else 1.,edge=.85,shadow=.3,shadow_blur=8,shadow_off=(4,8),emit=.12,**{**f,**fl})
def compass_up(S,hx,hy,ax,half,L,z,screen,**fx):
    """the Compass, hinge at (hx,hy), pointing along ax (degrees, 0 = up, clockwise), half the angle between the legs"""
    from kit.puppet import mat
    k=L/LEG; d='assets/cut/fool/compass/'; A=mat(hx,hy,180+ax+18.7-half,-k,k,871,52); B=mat(hx,hy,180+ax-19.+half,-k,k,78,-52); J=mat(hx,hy,ax,k,k,144,129)
    for f,M in(('legA',A),('legB',B),('joint',J)): S.sprite_m(d+f+'.png',M,z=z,screen=screen,**fx)
def aim(P,x,y,H,ps,t,tx,ty,g,flip=True,**k):
    """the two angles of his left arm that bring the fist to (tx,ty)"""
    a,b=g; pv=P.parts['handL']['pivot']
    def e(a,b): M=P.solve(x,y,H,{**ps,'armL':a,'foreL':b},flip,t=t,seed=2); q=P.point(M,'handL',*pv); return np.array([q[0]-tx,q[1]-ty])/H
    for _ in range(14):
        f=e(a,b); J=np.stack([(e(a+.5,b)-f)/.5,(e(a,b+.5)-f)/.5],1); d=np.linalg.solve(J.T@J+1e-9*np.eye(2),-J.T@f); a+=float(np.clip(d[0],-25,25)); b+=float(np.clip(d[1],-25,25))
    return a,b
def pull(S,x,y,H,p,z,ps,face,sw,fist,sun,fx,gold=False,comp=None,guess=(-20,-60),hand=None,arm=None,eye=0.,slv='front'):
    """he holds the Compass in his left fist. fist: where; comp(M): draws the Compass between sleeve and fingers. Far away (fist None) the arm simply points at the sun"""
    P_=S.fool
    if fist is None:
        M=P_.solve(x,y,H,ps,True,t=p,seed=2); a=P_.point(M,'armL',*P_.parts['armL']['pivot']); dx,dy=sun[0]-a[0],sun[1]-a[1]; l=math.hypot(dx,dy); r_=.150*H; fist=(a[0]+dx/l*r_,a[1]+dy/l*r_); an=math.degrees(math.atan2(dx,-dy)); comp=lambda M,q:compass_up(S,q[0]-dx/l*.02*H,q[1]-dy/l*.02*H,an,14.,.36*H,z,False,**fx)
    a,b=arm or aim(P_,x,y,H,ps,p,*fist,guess); ps={**ps,'armL':a,'foreL':b}
    M=P_.draw(x,y,H,t=p,z=z,flip=True,seed=2,pose=ps,face=face,swap=sw,show=('robe','crown'),hide=('handL','tasA') if hand is not None else ('handL',),sleeves=slv,parts_fx=dict(crown=dict(glint=.5),eyes=dict(emit=1.0+eye) if gold else {}),**fx)
    q=P_.point(M,'handL',*P_.parts['handL']['pivot']); comp(M,q); h=M['handL']
    if hand is not None: from kit.puppet import mat; k=math.sqrt(abs(np.linalg.det(h[:2,:2]))); h=mat(q[0],q[1],hand,-k,k,*P_.parts['handL']['pivot'])      # the wrist towards the sleeve, the fingers across the shaft
    S.sprite_m(os.path.join(P_.dir,P_.parts['handL']['img']),h,z=z,**{'edge':getattr(S,'edge',0.),**fx}); return M
EVE='''uniform vec2 c; uniform float d;
vec4 image(vec2 p){ float l=length((p-c)*vec2(.8,1.)); float n=.12*(fbm(p*2.)-.5); float a=smoothstep(1.9,.10,l+n); vec3 m=mix(vec3(.50,.20,.26),vec3(1.16,.64,.40),a); return vec4(mix(vec3(1.),m,d),1.); }'''
def grab(S,R,p,n,dk):
    i=n-12; ll=dict(shadow=.42,shadow_blur=16,shadow_off=(10,14),rim=.3); H=3130*HEADK; hc=lambda a:(a,0,0,1.,1.); dg=dangle(R,1.0,1.5)
    if i==1:      # he looks up at the sun; the Compass goes down
        ps=add(dg,dict(torso=-3,head=-8,crest=-10,armR=-14,foreR=-10,armL=6,foreLo=6),dict(h_compass=hc(-6))); cz=S.fool.parts['h_compass']; z0=cz['z']; cz['z']=7.2
        S.fool.draw(FGX,FGY,H,t=p,z=0,flip=True,seed=2,pose=ps,face='power',swap={'mouth':'smirk'},show=('robe','crown','compass','openL'),sleeves='behind',parts_fx=dict(crown=dict(glint=.5),eyes=dict(emit=1.0)),**ll); cz['z']=z0; return
    L=770.; tx,ty=SUNX+SUND[i]*.02,SUNY+TIPD[i]; ax=6.; h=HALF[i]; l=L*cos(math.radians(h)); hx,hy=tx-l*sin(math.radians(ax)),ty+l*cos(math.radians(ax)); fx_,fy_=hx+46*sin(math.radians(ax)),hy-46*cos(math.radians(ax))
    ps=add(dg,dict(torso=(-2,1,1,3,-4,-7,-3)[i-2],head=(-5,1,0,4,-6,-10,-4)[i-2],crest=(-8,-4,2,-12,16,20,4)[i-2],armR=-10,foreR=-6),dict(root=(0,0,(0,-6,-4,-12,10,22,14)[i-2])))
    sw={'mouth':('smirk','smirk','flat','flat','mad','mad','grin')[i-2]}
    def comp(M,q):
        if i>=4: litsun(S,n,p,dk)
        compass_up(S,hx,hy,ax,h,L,0,True,edge=.85,**{**ll,'shadow_blur':10,'shadow_off':(7,10)})
    pull(S,FGX,FGY,H,p,0,ps,'power',sw,unproj(S,fx_,fy_),None,ll,gold=True,comp=comp,guess=(27,140),hand=180+ax-8,arm={2:(18,55),7:(20,70),8:(14,30)}.get(i),eye=1.1*dk,slv='behind')      # the fist is below the picture there
    if dk>0:
        c=(tx/540,-(SUNY+SUND[i])/540); S.shader(EVE,dict(c=(c[0],max(c[1],-.45)),d=dk),blend='mul'); S.shader(GLOW,dict(c=c,r=SUNR/540*1.3,k=.55*dk),blend='add')
FGX,FGY=-300,2650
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
    if 7.9<t<8.75: S.sprite('assets/plates/s02/fg_tree.png',40,640,h=1500,anchor=(.148,1),z=-480,sharp=1.4,flat=.22,flatcol=(.10,.085,.06),bright=1.9)      # the pan passes behind a near tree
    u=ramp(t,11.9,13.2)
    if u>0: S.sprite('assets/plates/s02/near_branch.png',1015+520*(1-u)+4*sin(t*.7),-734-130*(1-u),w=640,anchor=(.05,0),flip=True,rot=-3+1.1*sin(t*.9),screen=True,sharp=1.6,flat=.40+.55*d,flatcol=(.03,.025,.035))
VSH=1400.      # the contract with s10: the spiral centre slides left in a straight line, x=-VSH*t, and never stops
def shell(S,R):
    if VSH*R<3300: dm.shell_fill(S,3600,x=-VSH*R,screen=True,edge=.85,shadow=.55 if R>.01 else 0,shadow_blur=40,shadow_off=(34,20))
def draw(S,t):
    S.R_=R=t; _RR[0]=R
    if CUT0<=R<CUT1: insert(S,R); return
    t=TT(R); S.T_=t; x,y,zm=cam(t); S.camera(x,y,0,zm); v=ramp(R,.05,1.2); d=dusk(t); e=warm(R); S.post.update(vig=lerp(.34,.15,e)*v,vcol=(lerp(.34,.46,e),lerp(.26,.32,e),lerp(.34,.20,e)),bloom=.42,paper=.45,sat=1.05,contrast=1.02)
    _PN[:]=[t,_step(TT(_step(R)))] if R>=CUT1 else [None,None]
    back(S,t); birds(S,t); middle(S,t); crowd(S,t); portraits(S,t); castle(S,t); town(S,t); eyes(S,t); ground(S,t); statue(S,t); missiles(S,t); sitting(S,t); hunt(S,t); horn(S,t); redhat(S,t); horn(S,t,True); near(S,t); marotte(S,t)
    spot(S,t); shell(S,R)
