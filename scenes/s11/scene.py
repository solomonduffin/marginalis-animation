"""s11 THE TOWN BESIEGED. One painted set, four gags read left to right, then a red sun.
All positions are given as seen in the last, wide frame (camera 0,0, zoom 1).
Two clocks: t is the scene's own second; TT(t) is the older, longer clock on which the gags were first timed. The shell, the insert with the Fool and the Marotte in the wide shot use t, everything else TT(t)."""
import os,sys,math; H_=os.path.dirname(os.path.abspath(__file__)); R_=os.path.dirname(os.path.dirname(H_)); sys.path[:0]=[H_,os.path.join(R_,'scenes','t_drolleries'),R_]
from kit import *
from kit.page import leaves
import numpy as np, skia, moves as dm
DUR=16.5; P='assets/plates/s11/'; C='assets/cut/s11/'; K='assets/cut/cast/'; sin,cos,pi=math.sin,math.cos,math.pi
import importlib.util as _u
def _mod(n,f): s=_u.spec_from_file_location(n,os.path.join(R_,f)); m=_u.module_from_spec(s); s.loader.exec_module(m); return m
vm=_mod('s11_vil','scenes/t_villagers/moves.py'); hh=_mod('s11_hh','scenes/t_heavenhell/moves.py')
CUT0,CUT1=13.0,15.0      # the insert: the Fool on his tower
TW=[(0,.5),(5.5,6.),(6.25,7.),(10.75,11.5),(13.0,14.),(14.875,14.375),(16.5,16.75)]
def TT(t):
    if t<CUT1 and t>=CUT0: return 14.
    return keys(t,TW,lambda u:u) if t<CUT0 else lerp(14.375,16.75,(t-CUT1)/(16.5-CUT1))
def setup(S):
    for n in('snail','rabbit','rabbit_horn','rabbit_spear','sitter','sol_red','sol_green','vil_yellow','vil_pointer','vil_overseer'): setattr(S,n,Puppet(S,K+n))
    S.snail.parts['shell']['img']='../../s10/shell_small.png'; [S.snail.parts[n].update(img=f'../../s10/snail_{n}.png') for n in('foot','neck','head')]; dm.SHELL='assets/cut/s10/shell_big.png'      # the same animal as in s10
    S.vgreen=Puppet(S,K+'vil_green'); S.painter=Puppet(S,K+'painter_rig'); S.mar=Puppet(S,'assets/cut/fool/marotte_short'); S.fool=Puppet(S,'assets/cut/fool/motley')
    for f in('sky_day','sky_dusk','ground','town','castle','jround','middle','sun'): S.tex(P+f+'.png')
    S.w10=None
    S.tex(TWR); S.tex(C+'rtower.png'); S.tex(dm.SHELL); S.tex(PORT); S.tex(STAT); S.tex(K+'hat_of_order.png')
    for f in('easel_back','easel_A','easel_B','pcity','bushA','bushB','splat','eye_white','eye_pup','eye_shut','eye_lid'): S.tex(C+f+'.png')
FLOW=['orangeflower','bell5','redflower','bell4','orangeflower','bell9']
# ------------------------------------------------ light and camera
def dusk(t): return ramp(t,13.7,15.7)
def gz(y): return lerp(300,-150,clamp((y-215)/330,-.3,1.4))       # the ground is a plane: how deep a foot at height y stands
CAM=[(0,(-700,150,1.50)),(1.2,(-700,150,1.50)),(3.0,(-662,163,1.64)),(4.4,(-625,163,1.66)),(5.15,(-545,-140,1.88)),(7.5,(-574,-158,2.04)),(7.95,(-574,-158,2.06)),(8.6,(570,154,1.66)),(12.0,(580,163,1.90)),(12.8,(0,0,1.)),(13.0,(0,0,1.)),(14.,(-92,4,1.12)),(14.375,(-80,4,1.105)),(16.75,(0,0,1.)),(17,(0,0,1.))]
def cam(t): return keys(t,CAM,smoother)
FOC=[(0,(-800,260,430)),(1.4,(-800,215,430)),(4.4,(-560,215,430)),(5.0,(-560,-80,330)),(7.9,(-590,-90,300)),(8.5,(590,195,430)),(11.7,(590,195,430)),(12.4,(40,-60,900)),(12.9,(40,-60,900)),(13.3,(60,370,330)),(14.4,(40,330,330)),(15,(0,-60,1500)),(17,(0,-60,1500))]   # where the light falls
LIT=[(0,0),(.5,0),(1.6,1),(11.9,1),(12.6,.25),(12.8,.3),(13.3,.85),(14.4,.75),(14.9,0),(17,0)]
def FX(t,near=1.,**k):
    """near 0..1: how black it goes when the sun stands behind it"""
    d=dusk(t); return dict(flat=d*(.55+.40*near),flatcol=(.24-.17*near,.065-.035*near,.10-.045*near),**k)
SPOT='''uniform vec2 c; uniform float r; uniform float k; uniform float d; uniform vec2 c2; uniform float r2;
vec4 image(vec2 p){ vec2 q=(p-c)/vec2(1.25,1.); float n=.10*(fbm(p*2.2)-.5); float a=smoothstep(r*1.35,r*.45,length(q)+n); a=max(a,smoothstep(r2*1.35,r2*.45,length(p-c2)+n)); vec3 lo=mix(vec3(1),vec3(.50,.53,.70),k), hi=mix(vec3(1),vec3(1.10,1.05,.96),k); vec3 m=mix(lo,hi,a); m=mix(m,vec3(1.),d); return vec4(m,1.); }'''
GLOW='''uniform vec2 c; uniform float r; uniform float k;
vec4 image(vec2 p){ float d=length(p-c)/r; float g=exp(-pow(max(d-.82,0.)*1.05,1.)*1.5); vec3 col=mix(vec3(.62,.05,.03),vec3(1.0,.42,.12),exp(-max(d-1.,0.)*2.2)); return vec4(col*g*k,0.); }'''
def spot(S,t):
    x,y,r=keys(t,FOC); px,py=S.project(x,y,150); qx,qy=S.project(FX_,FY_-70,3000); r2=250*ramp(t,12.9,13.4)*(1-ramp(t,14.4,14.9))+.01; k=keys(t,LIT); S.shader(SPOT,dict(c=(px/540,-py/540),r=r*S.cam[3]/540,c2=(qx/540,-qy/540),r2=r2*S.cam[3]/540,k=k,d=dusk(t)),blend='mul')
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

FX_,FY_,FK=-226,-286,.275      # middle of the red wheel on top of the Fool's round tower, and its scale (FK*660 = width of its crown)
TWR='assets/cut/s09/tower.png'
def ftower(S,p,x,y,k,z,fx,ffx,pose,face,flip,hf=1.12,**fk):
    """the one tower of the film (s09): floor centre at pixel (567,267) of 1134x2148; his feet near (450,300)"""
    q=k*660/1134; S.sprite(TWR,x,y,h=2148*q,anchor=(.5,267/2148),z=z,**fx); X,Y=x-60*q,y+46*q
    if z<100: S.points([[X+14*q,Y-6*q],[X+6*q,Y-4*q]],[[330*q,44*q],[190*q,26*q]],[(.10,.03,.02,.45),(.08,.02,.02,.55)],z=z)
    return S.fool.draw(X,Y,480*k*hf,t=p,z=z,flip=flip,seed=2,pose=pose,face=face,show=('robe','crown','compass','openL'),sleeves='front',**{**ffx,**fk})
def far_pose(R):
    """R: the scene's own second. He waves the Compass at the town; after the insert he has turned away"""
    if R<CUT1: q=(R*1.1)%1; w=18*sin(2*pi*q); return dict(root=(3*sin(2*pi*q),0,0),armR=-72+.4*w,foreR=-42+.4*w,h_compass=-69-.8*w,armL=104,foreLo=24+1.6*w,head=-6),'delight',True
    return dict(torso=7,head=15,crest=20,armR=-12,foreR=-10,h_compass=15,armL=9,foreLo=4),'sad',False
def babel(S,t):
    """the Fool's tower, round, the red wheel on top, him with crown and Compass, and the tear still open beside him"""
    if t<8.25: return      # behind the tilt up the wall there is only sky
    d=dusk(t); x,y,k_=FX_,FY_,FK; hz=0.; w=1-ramp(t,11.6,12.3); fl=.16+.22*w+.40*hz; f=dict(flat=lerp(fl,.92,d),flatcol=(lerp(.46,.17,d),lerp(.60,.04,d),lerp(.78,.075,d))); R=S.R_; p=step(R); q,fc,fp=far_pose(p)
    fl_=prog(p,11.875,12.0)*(1-prog(p,12.6,13.0)); k=(1-.5*d)*(.8+.8*fl_+.12*sin(p*7.3)); X,Y=x-112,y-104; rr=44*(1+.14*fl_)
    S.points([[X,Y]],[[360+150*fl_,360+150*fl_]],(.50,.26,.95,.40*k),z=3000,blend='add')
    if not getattr(S,'cpu',0):
        if S.w10 is None: S.w10=_mod('s11_w10','scenes/s10/world.py')
        sx,sy=S.project(X,Y,3000); x0,y0=sx/S.cam[3]+S.cam[0],sy/S.cam[3]+S.cam[1]      # the same place on the screen, given for depth 0
        with S.group(keep=True) as g: S.w10.rift(S,x0,y0,rr*1.75,side=1.)
        with S.group(keep=True) as h: S.w10.tear(S,x0,y0,rr,R,.85,5,g)
        S.layer(h,tint=(1-.30*d,1-.52*d,1-.42*d))
    ftower(S,R,x,y,k_,3000,f,dict(flat=lerp(.05+.4*w,.52,d),flatcol=(lerp(.46,.12,d),lerp(.60,.01,d),lerp(.78,.02,d))),add(dangle(R,1.3,1.5),q),fc,fp)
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
def middle(S,t): plate(S,'middle',-420,-260,1.6,900,t,.84,shadow=0); S.sprite(C+'rtower.png',95,122,h=222,anchor=(.5,1),z=900,**FX(t,.84,shadow=.25,shadow_blur=6,shadow_off=(4,4)))      # a turret where two pieces of the painted town meet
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
        if has=='flower': b=bunch(i,c); rows+=[(b[0],hx-7,hy-12,-24,54),(b[1],hx+9,hy-10,22,50)]
        else: n_,w,_=HATS[i]; S.sprite(K+n_+'.png',hx-4,hy-6,w=w,rot=-24,**sh)
    for i in range(4):
        for c in range(NTH[i]):
            t0,(x0,y0)=release(S,i,c)
            for j,nm in enumerate(bunch(i,c)):
                tx,ty=-600+r.uniform(-85,20),r.uniform(-140,70); L=52-2*j; sp=r.uniform(-420,-160); fx=r.uniform(20,100); u=(p-t0)/.5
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
        if u<1: x,y=lerp(x0,tx,u),lerp(y0,ty,u*u if i!=1 else u)-(60 if i!=1 else 74)*sin(pi*u); ro=-24+(460*u if i!=1 else 379*u)
        else: v=p-t0-.5; x,y=tx-60*min(v,.7),min(240+8*i,ty-80*v+560*v*v); ro=436+70*min(v,1)
        S.sprite(K+h+'.png',x,y,w=w,rot=ro,**sh)
    if p>=7.125: x,y=S.snail.point(S.M_snail,'eyeL',20,20); S.sprite(K+'hat_straw.png',x,y+3,w=104,rot=-5+4*sin(p*5),anchor=(.5,.74),z=235,edge=.85,**FX(t,.95,shadow=.35,shadow_blur=6,shadow_off=(3,4)))   # the straw hat stays on
# ------------------------------------------------ his city: the painter's portraits of him, his golden statue, a man in the red hat of Order
PORT='assets/cut/s06/port0.png'; STAT='assets/cut/s08/bk/col_0.png'
def portraits(S,t):
    for i,(x,y,w,ro) in enumerate(((-268,152,50,-3),(-203,150,50,2),(-138,152,50,-2),(-73,158,50,11),(-14,150,50,-4))): S.sprite(PORT,x,y,w=w,rot=ro,anchor=(.5,.5),z=890,edge=.85,**FX(t,.84,shadow=.45,shadow_blur=5,shadow_off=(3,5)))
SX,SY=-164,322
def statue(S,t):
    """the golden colossus of s08, small; a snail climbs on it. In the wide shot it lies on its back"""
    p=step(t); z=gz(SY); down=t>=8.25; f=FX(t,.95,shadow=.42,shadow_blur=10,shadow_off=(6,8)); ro=-86 if down else -5+1.5*sin(p*2.1); X=SX+(40 if down else 0)
    contact(S,X-(100 if down else 0),SY,190 if down else 120,16,.45,z=z); S.sprite(STAT,X,SY+(6 if down else 0),h=250,rot=ro,anchor=(.5,1),z=z,glint=0 if down else .35+.25*sin(p*1.7),**f)
    if not down:
        c=p*.8; n=math.floor(c); u=n+smooth(c-n); S.snail.draw(SX-3,SY-52-15*u,60,t=t,pose=dm.snail_crawl(p,.8),face='happy',flip=False,rot=90,z=z-2,seed=14,**f)
GX,GY,GH=-352,384,268
HATB=1.875      # the blast that takes his hat off
def redhat(S,t):
    """he stands before the statue as they all did in s06, stiff, the same neat smile. The horn blows his red hat away; he feels the wind in his hair; he laughs"""
    p=step(t)
    if p>=5.2: return
    P_=S.vgreen; j=int(round((p-HATB)*8)); side=P_.rig.get('side',{}); up=P_.rig.get('up',{}); x,y=GX,GY; fc='order'; po=dict(side); show=('order',); hop=0
    if j>=0:
        show=(); q=clamp((p-2.125)/.375); x=lerp(GX+(6,16,20,20,20)[min(4,j)],-306,q); y=lerp(GY,316,q); hop=26*sin(pi*((q*2)%1)) if 0<q<1 else 0
        if j<2: po={**side,'torso':(15,12)[j],'head':(12,16)[j],'armL':side.get('armL',0)-22,'armR':side.get('armR',0)+20}; fc='shock'
        elif j<5: po={**side,'torso':-3,'head':-4}; fc='shock'
        elif j<9: w=(0,-3,-5,-4)[j-5]; po={**side,'torso':-6,'head':-14+w,'armL':lerp(side.get('armL',0),up.get('armL',0),.35),'armR':lerp(side.get('armR',0),up.get('armR',0),.35)}; fc='blink'      # eyes shut, the wind in his hair
        else: a=j%4; po={**{k:v+(7 if a<2 else -7) for k,v in up.items()},'torso':(-7,-4,3,-1)[a],'head':(-15,-9,-2,-8)[a]}; fc='happy'; hop=(0,16,9,0)[a]
    z=gz(y); k=lerp(1.,.95,clamp((GY-y)/54)); f=FX(t,1.,shadow=.42,shadow_blur=10,shadow_off=(5,8)); contact(S,x,y+2,80,14,.45,z=z)
    P_.draw(x,y-hop,GH*k,t=t,pose=po,face=fc,show=show,z=z,seed=15,**f)
    if 0<=j<12: u=(j+.6)/8; S.sprite(K+'hat_of_order.png',GX+30+330*u,GY-GH-6-430*u+190*u*u,w=74,rot=25+430*u,z=z-20,edge=.85,**f)
    if 0<=j<9 and j in(0,1,3,5,7): wind(S,*( (GX-24,GY-GH*.90) if j<2 else (x-2,y-GH*k-16-4*(j%4))),z-5)
def wind(S,x,y,z):
    def f(c):
        for wd,col in((6.4,0xFF2A1612),(3.2,0xFFF0E2BE)):
            g=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap,StrokeWidth=wd,Color=col)
            for yy,a,b in((-18,-34,30),(0,-46,18),(18,-30,34)): q=skia.Path(); q.moveTo(a,yy); q.cubicTo(a+22,yy-9,b-26,yy+9,b,yy-3); c.drawPath(q,g)
    S.draw2d(f,key='wind',w=140,h=80,x=x,y=y,z=z)
# ------------------------------------------------ gag 1: the hunt goes home
def march(p): return keys(p,[(0,-1160),(4.6,-560),(5.4,-500),(5.75,-490)],lambda u:u)
BODY=('body','head','earL','earR','legR','legL','tail','eye','spear')
BLAST=(99.,99.5)       # (not used now: the horn rabbit turned round and blew at the first carrier)
def turnk(p,a):
    """paper figure turning round at time a: thin for one pose"""
    return .35 if a<=p<a+.125 else 1.
def hunt(S,t):
    """four rabbits, four tempers. The horn turns round and blows into the first carrier's face; he loses his step and the pole shakes; the one behind looks at us; the last one discovers the Marotte"""
    p=step(t); x=march(p); mv=p<5.75; g=402; z=gz(g); h=262; f=FX(t,1.,shadow=.42,shadow_blur=10,shadow_off=(5,8)); fa={**f,'shadow':.2}; late=p>14.4
    def w(q,rate,amp=1.): return dm.beast_walk(p+q,rate,amp) if mv else dict(head=2*sin(p*2+q*9),earL=5*sin(p*3+q*5),root=(0,0,0))
    bl=BLAST[0]<=p<BLAST[1]; hit=1.875<=p<2.375; n=int(p*8+1e-6); py0=g-190; bob=-7*abs(sin(2*pi*p*1.25)) if mv else 0
    dip=((14,-6,16,4,12,-4,8,0)[int((p-1.875)*8+1e-6)] if hit else 0); py=py0+bob; sw=4.*sin(2*pi*(p-.18)*1.25) if mv else 1.4*sin(p*2); sw+=(9*sin(p*19) if hit else 0); roll=dip*.32+.8*sin(p*5)
    # the last one, with the spear: gloomy, ears down; a stick with a face hops past him; he stops dead, ears up, looks at it, then at us
    xs=x-385-(march(p)-march(3.625) if 3.625<=p<4.625 else (march(4.625)-march(3.625))*(1-prog(p,4.625,5.75)) if 4.625<=p<5.75 else 0)      # he stands still, then trots to catch up
    for dx,w_ in((-385,90),(-205,95),(228,95),(392,90),(10,250)): contact(S,x+dx if dx!=-385 else xs,g-(6 if dx!=-385 else 11) if dx!=10 else g+2,w_,16,.5 if dx!=10 else .22,z=z)
    lk=3.625<=p<4.625; m=int((p-3.625)*8+1e-6); q=add(w(.3,1.0,.9),dict(head=7,earL=-26,earR=-20,spear=6)) if not lk else dict(root=((-7,-9,-6,-6,-4,-2,-2,0)[m],0,(-14,-6,0,0,0,0,0,0)[m]),head=(-10,-4,10,13,12,2,0,3)[m],earL=(40,56,52,54,50,48,30,0)[m],earR=(34,50,46,50,44,42,24,0)[m],spear=(-10,-8,-4,-4,-2,0,2,4)[m],legL=5,legR=-6)
    S.rabbit_spear.draw(xs,g+1,h*.93,t=t,pose=q,face=pick(p,[(0,'angry'),(3.625,'shock'),(4.0,'front_shock'),(4.375,'front_blink'),(4.5,'front_shock'),(4.625,'angry'),(14.4,'shock')]),z=z,seed=5,**f)
    # carriers: in front a proud one with upright ears, behind a tired one with one ear down
    e=8*sin(p*31); pa=add(w(.0,1.5,1.25),dict(head=-6,earL=52,earR=44)) if not hit else dict(root=(-9 if n%2 else -5,0,0),head=-15+(4 if n%2 else 0),earL=-20+e,earR=-14-e,legL=20*(1 if n%4<2 else -1),legR=-18*(1 if n%4<2 else -1),armR=3)
    if 2.875<=p<3.875: pa=add(w(.0,1.5,1.25),dict(head=-15,earL=60,earR=52))      # he looks up at the laughing man
    fr=pick(p,[(0,'calm'),(2.125,'front'),(2.5,'front_blink'),(2.625,'front'),(2.75,'front_happy'),(3.125,'calm'),(9,'front'),(10,'calm'),(14.375,'front_shock'),(14.75,'calm')]); fw=pick(p,[(0,'smug'),(1.875,'shock'),(2.25,'blink'),(2.375,'shock'),(2.75,'blink'),(2.875,'happy'),(3.875,'smug'),(14.4,'shock')])
    pb=add(w(.4,1.25,.8),dict(head=5 if fr=='calm' else 0,earL=0 if fr!='calm' else 30,earR=0 if fr!='calm' else -34))
    cr=((S.rabbit_spear,228,pa,fw,6,h*1.04),(S.rabbit,-205,pb,fr,3,h*.98))
    for P_,dx,po,fc,sd,hh_ in cr: P_.draw(x+dx,g,hh_,t=t,pose=po,face=fc,hide=('spear',),z=z,seed=sd,**f)
    # the hunter hangs by hands and feet, his seat the lowest point; the feet come out of the hem of his coat
    k=sin(p*13)*(1 if 1.8<p<2.8 or 3.6<p<4.4 else .15); A=HUNT; pose={**{n_:v for n_,v in A['pose'].items()}}; pose=add(pose,dict(armL=3*k,armR=3*k,legL=-3*k,legR=3*k,head=7*sin(p*3.1)+5*k,torso=2*k))
    hf=pick(p,[(0,'scared'),(1.875,'shock'),(2.75,'scared'),(3.625,'sad'),(3.75,'blink'),(3.875,'sad'),(4.25,'scared'),(14.4,'shock')]); q=S.vil_pointer; M=q.draw(x+A['x'],py+A['y']+dip*.4,A['h'],t=t,pose=pose,face=hf,rot=A['rot']+sw*.6,z=z,seed=8,**f)
    S.sprite(C+'pole.png',x+8,py+dip*.3,w=580,rot=roll,z=z,**FX(t,1.,shadow=.4,shadow_blur=8,shadow_off=(4,8)))
    for pt,pr in A['ties']: a=q.point(M,pt,*pr); S.sprite(C+'rope.png',a[0],py+dip*.3+(a[0]-x-8)*math.tan(math.radians(roll)),h=44,rot=roll,z=z,**f)
    for P_,dx,po,fc,sd,hh_ in cr: P_.draw(x+dx,g,hh_,t=t,pose=po,face=fc,hide=BODY,z=z,seed=sd,**fa)
    # the horn: small and fat, blows with the whole body
    b=(n%4)<2; po=add(w(.2,1.6,1.2),dm.play(p,'rabbit_horn') if not late else dict(horn=62,head=-8,armR=16)); po['root']=(po.get('root',(0,0,0))[0]+(-7 if bl and b else 3 if bl else 0),0,po.get('root',(0,0,0))[2] if mv else 0,turnk(p,BLAST[0])*turnk(p,BLAST[1])*1.08,1.04 if bl and b else 1.)
    if HATB-.375<=p<HATB: po=add(po,dict(horn=-9,head=-7)); po['root']=(-8,0,0,.96,1.05)
    if HATB<=p<HATB+.375: po=add(po,dict(earL=26,earR=20,horn=5)); po['root']=(6,0,0,1.12,1.02); po['horn']=(5,0,0,1.08,1.20)
    if bl: po=add(po,dict(earL=26 if b else -10,earR=20 if b else -12,horn=0)); po['horn']=(0,0,0,1.06,1.16) if b else (0,0,0,1.,1.)
    hx,hy=x+(392 if not bl else 408),g+4; S.rabbit_horn.draw(hx,hy,h*.92,t=t,pose=po,face='happy' if not late else 'shock',flip=bl,z=z,seed=4,**f)
    if bl and b and 2.75<=p: blast(S,hx-150,hy-248,z)
HUNT=dict(x=152,y=-12,h=345,rot=-128,pose=dict(torso=58,head=-14,armL=84,armR=-150,foreR=-4,legL=-6,shinL=-4,legR=4,shinR=0),ties=(('foreR',(60,190)),('shinR',(70,190))))
def blast(S,x,y,z):
    """three short ink strokes in front of the horn, as a penman would draw a noise"""
    def f(c):
        for wd,col in((8.,0xFF2A1612),(4.2,0xFFF0E2BE)):
            g=skia.Paint(AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap,StrokeWidth=wd,Color=col)
            for a in(-34,0,34): r=math.radians(180+a); c.drawLine(44+16*cos(r),16*sin(r),44+(46 if a else 56)*cos(r),(46 if a else 56)*sin(r),g)
    S.draw2d(f,key='blast',w=140,h=120,x=x,y=y,z=z)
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
    joy=11.375<=p<12.9; hop=0
    if joy: n=int(round((p-11.375)*8)); hop=(0,12,18,8,0,0,12,18,8,0,0,0,0)[min(n,12)]; pose=dict(torso=(2,-3,-5,-3,2,3,-3,-5,-3,2,3,3,3)[min(n,12)],head=(-10,-12,-10,-6,8,12,-8,-10,-6,8,13,13,13)[min(n,12)],foreR=(-30,-52,-60,-52,-40,-36,-52,-60,-52,-44,-40,-40,-40)[min(n,12)],pot=6*sin(p*14))
    contact(S,x+4,g,200,20,z=z); S.M_p=M=S.painter.draw(x,g-2-hop,H,t=t,pose=pose,seed=3,z=z,flip=turn,**f)
    if 11.375<=p<14.4: S.sprite_m('assets/cut/s06/smile_painter_rig.png',M['head']@np.diag([1/3,1/3,1.]),z=z,**FX(t,1.))      # the smile she had to wear in s06; now it is her own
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
EYES=[(405,-174,40,0,ZT,12.375),(455,-174,40,0,ZT,12.375),(296,-48,44,0,ZT,12.5),(372,-54,44,0,ZT,12.5),(213,22,32,0,ZM,12.625),(251,20,32,0,ZM,12.625),(-72,12,44,0,ZM,12.75),(-138,12,44,0,ZM,12.75),(-352,-80,40,0,ZC,12.875),(-422,-78,52,0,ZC,12.875),(-495,-80,46,0,ZC,13.),(-861,-452,54,0,ZC,13.25),
 (880,-128,42,0,ZT,12.625),(611,-236,44,0,ZT,12.75),(702,-248,50,0,ZT,12.875),(761,-250,50,0,ZT,12.875),(814,-250,40,0,ZT,13.),(751,-146,58,0,ZT,13.25)]
def eyes(S,t):
    p=step(t); fx_,fy_,_=keys(t,FOC); d=dusk(t)
    for i,(x,y,w,ro,z,t0) in enumerate(EYES):
        a=p-t0; again=14.875+(i*7%18)*.035<=p<16.375; f=FX(t,.95); 
        if again: f=dict(emit=.55*d,bright=1-.1*d,tint=(1,lerp(1,.62,d),lerp(1,.30,d)))
        S.points([[x,y]],[[w*1.25,w*.95]],(.05,.02,.03,.8*(1-d)),z=z)
        if a<0 or again:
            tx,ty=(0,-60) if again else (fx_,fy_); dx,dy=tx-x,ty-y; n=math.hypot(dx,dy)+1e-6; m=min(1,n/260); lx,ly=dx/n*m,dy/n*m
            wd=1.14 if (9.1<p<9.6 or -.25<a<0 or 14.8<p<15.6) else 1.
            if (p*8+i*13)%37<1 and not again: S.sprite(C+'eye_shut.png',x,y,w=w,rot=ro,z=z,**f); continue
            S.sprite(C+'eye_white.png',x,y,w=w*wd,rot=ro,z=z,**f); S.sprite(C+'eye_pup.png',x+lx*w*.13,y+ly*w*.055,w=w*wd,rot=ro,z=z,glint=.5,**f); S.sprite(C+'eye_lid.png',x,y-w*.02*(wd>1),w=w*wd,rot=ro,z=z,**f)
        else: n=0<=a<.125; S.sprite(C+'eye_shut.png',x,y,w=w*(1.28 if n else 1.),rot=ro,sy=.8 if n else 1.,z=z,**f)
# ------------------------------------------------ the Marotte
HOPS=[(2.625,-1290),(3.125,-1190),(3.625,-1095),(4.125,-1000),(4.625,-900)]            # behind the hunt, on the clock of the gags
WIDE=[(10.375,-540,508),(10.75,-390,508),(11.125,-240,508),(11.5,-80,508),(11.875,62,508),(15.25,62,508),(15.625,54,440),(16.0,44,378),(16.375,34,324),(99,34,324)]   # in the wide shot, on the scene's own clock: she comes, stands, and sets off into the picture towards the tower
def marotte(S,t):
    """The Marotte hops after the hunt. In the wide shot the violet light flares; she stops, turns, sees him on his tower; after the insert she sets off towards him, the only one who does not turn to the sun and keeps some of her red in the dark"""
    p=step(t); R=S.R_; q=step(R); H=300
    if p<2.625: return
    j=0; sq=1.; wide=q>=10.375; g=508; p_=q if wide else p; L=WIDE if wide else [(a,b,508) for a,b in HOPS]+[(5.1,-800,508),(99,-800,508)]; x,g=L[-1][1:]
    for (a,xa,ya),(b,xb,yb) in zip(L,L[1:]):
        if a<=p_<b: u=min(1,(p_-a)/.3) if b<99 else 1; mv=xb!=xa; x=lerp(xa,xb,smooth(u)) if mv else xa; g=lerp(ya,yb,smooth(u)) if mv else ya; j=sin(pi*u) if mv else 0; sq=.86 if (mv and 1<=(p_-a)/.3<1.5) or (not mv and p_-a<.12) else 1.; break
    H*=lerp(1,.60,clamp((508-g)/186)); z=gz(g); lean=9*(j-.3) if j else 0; flip=False; face='worry'; ear=0; up=0; th=1.
    if wide and q>=11.875:      # away from the hunt: what was that light?
        face=pick(q,[(11.,'worry'),(12.,'us'),(12.125,'blink'),(12.25,'shock'),(12.375,'wonder'),(CUT1,'sad'),(15.125,'happy'),(15.25,'delight')]); flip=q>=12.25; th=.45 if 12.125<=q<12.25 else 1.
        if 12.25<=q<CUT0: ear=26; lean=(4,-7,-15,-17,-17,-16,-17)[min(6,int((q-12.25)*8+1e-6))]; up=(10,0,0,0,0,0,0)[min(6,int((q-12.25)*8+1e-6))]
        elif CUT1<=q<15.25: i=int((q-CUT1)*8+1e-6); lean=(-14,8,-10)[min(2,i)]; up=(0,0,16)[min(2,i)]; ear=(10,-14,24)[min(2,i)]; sq=(1.,.88,1.04)[min(2,i)]
        elif q>=15.25: lean+=5
    k=H/300.; f=FX(t,1.,shadow=.42,shadow_blur=9,shadow_off=(5,8)); d=dusk(t); f.update(flat=d*.42,flatcol=(.16,.02,.03),tint=(1.,1-.50*d,1-.55*d)); contact(S,x,g+2,80*k*(1-.4*j),16*k,.5,z=z); S.mar.draw(x,g-(66*j+up)*k,H,t=t,squash=sq,face=face,flip=flip,pose=dict(root=(lean,0,0,th,1),head=lean*.7,crest=-14*j+6-ear*.5,earL=16*j-5-ear*.4,earR=-16*j+5+ear*.4,thread=12*sin(p*7)),z=z,seed=9,**f)
# ------------------------------------------------ the insert: he wants to be seen
W_=(-72,-42,-69,104)      # the Compass held up high: upper arm, forearm, Compass, the other arm
def insert(S,R):
    """13.0-15.0. The Fool on his tower, crown on, Compass up: look at me! The last house with open eyes looks at him, and shuts them. He waits; he shakes the Compass; his face drops."""
    u=R-CUT0; p=step(R); v=step(u); c_=smoother(clamp((u-.85)/1.1)); S.camera(8*smooth(u/1.6)-74*c_,-38*c_,0,1.+.03*smooth(u/1.6)+.12*c_); S.post.update(vig=.36,vcol=(.34,.26,.34),bloom=.42,paper=.45,sat=1.05,contrast=1.02); cpu=getattr(S,'cpu',0); tx,ty,k=-236,262,.92
    S.sprite(P+'sky_day.png',120,-110,w=2700,z=2600)
    if not cpu:
        if S.w10 is None: S.w10=_mod('s11_w10','scenes/s10/world.py')
        with S.group(keep=True) as g: S.w10.rift(S,-830,-350,520,side=1.)
        S.w10.tear(S,-830,-350,300,R,.85,5,g)
    S.sprite('assets/plates/s02/far3.png',60,130,w=2500,anchor=(.5,0),z=1800,flat=.22,flatcol=(.62,.76,.88)); S.sprite(P+'middle.png',420,640,w=1300,anchor=(.5,1),z=900,flat=.22,flatcol=(.50,.62,.76))
    S.sprite(C+'bushB.png',-70,335,w=190,anchor=(.5,1),z=900,flat=.25,flatcol=(.50,.62,.76))
    # the house
    hx,hy,hk=225,-300,1.42; f=dict(shadow=.4,shadow_blur=22,shadow_off=(10,12)); S.sprite(C+'pcity.png',hx,hy,scale=hk,anchor=(0,0),tint=(1.0,.97,.92),sat=1.2,contrast=1.1,z=60,**f)
    for i,(ex,ey,w,ts) in enumerate(((234,252,126,.5),(330,252,126,.625))):
        X,Y=hx+ex*hk,hy+ey*hk; S.points([[X,Y]],[[w*1.25,w*.95]],(.05,.02,.03,.85),z=60)
        if v<ts:
            wd=1.1 if v>=ts-.25 else 1.; S.sprite(C+'eye_white.png',X,Y,w=w*wd,z=60); lx,ly=(-.9,.05) if v<.25 else (-.55,-.6); S.sprite(C+'eye_pup.png',X+lx*w*.15,Y+ly*w*.07,w=w*wd,z=60,glint=.5); S.sprite(C+'eye_lid.png',X,Y+(w*.07 if v>=ts-.125 else 0),w=w*wd,z=60)
        else: n=v<ts+.125; S.sprite(C+'eye_shut.png',X,Y,w=w*(1.26 if n else 1.),sy=.8 if n else 1.,z=60)
    S.sprite(C+'bushB.png',290,680,w=420,anchor=(.5,1),z=30,tint=(.72,.78,.70),shadow=.3); S.sprite(C+'bushA.png',900,740,w=520,anchor=(.5,1),z=30,tint=(.72,.78,.70),shadow=.3)
    # him
    n=int(v*8+1e-6); sw=None
    if n<4: ps=dict(root=(0,0,0) if n!=1 else (3,8,-8),torso=(4,-5,-4,-4)[n],head=(4,-9,-7,-7)[n],crest=(8,-14,-8,-8)[n],armR=-72,foreR=-42,h_compass=-69,armL=(40,84,80,80)[n],foreLo=(78,6,10,9)[n]); fc='smug' if n<1 else 'angry'; sw=None if n<1 else {'mouth':'o','eyes':'wide'}      # look at me!
    elif n<8: ps=dict(torso=-4+(n-4),head=(-7,-3,0,4)[n-4],crest=(0,4,10,16)[n-4],armR=-72+3*(n-4),foreR=-42,h_compass=-69,armL=(80,78,66,48)[n-4],foreLo=(9,10,16,24)[n-4]); fc=('blank','shock','blink','worry')[n-4]; fc='shock' if n==4 else fc      # nothing happens
    elif n<13: q=1 if n%2 else -1; ps=dict(root=(3*q,-5*(n%2),0,1,1.02 if n%2 else .98),torso=-5+2*q,head=(0,0,-4+3*q,-1,1),crest=16*q,armR=-52+13*q,foreR=-62-16*q,h_compass=-66+34*q,armL=14,foreLo=8); fc='concentrate'; sw={'brows':'angry'}      # is it broken? he turns his head to it and shakes it hard
    else: a=(.5,.95,1.05)[min(n-13,2)]; ps=dict(root=(2*a,0,0),torso=5*a,head=13*a,crest=24*a,armR=lerp(-60,-14,a),foreR=lerp(-58,-12,a),h_compass=lerp(W_[2],15,a),armL=lerp(14,9,a),foreLo=lerp(8,4,a)); fc='sad'; sw={'eyes':'down'} if n>13 else None
    ll=dict(shadow=.4,shadow_blur=11,shadow_off=(6,10),rim=.35)
    ftower(S,R,tx,ty,k,0,dict(shadow=.42,shadow_blur=20,shadow_off=(14,18)),ll,add(dangle(R,1.2 if n<4 or 8<=n<13 else .4,1.5),ps),fc,True,hf=1.16,parts_fx=dict(crown=dict(glint=.5)),swap=sw)
    S.sprite('assets/plates/s02/near_branch.png',1000+4*sin(R*.7),-726,w=560,anchor=(.05,0),flip=True,rot=-3,screen=True,sharp=1.6,flat=.40,flatcol=(.03,.025,.035))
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
VSH=1400.      # the contract with s10: the spiral centre slides left in a straight line, x=-VSH*t, and never stops
def shell(S,R):
    if VSH*R<3300: dm.shell_fill(S,3600,x=-VSH*R,screen=True,edge=.85,shadow=.55 if R>.01 else 0,shadow_blur=40,shadow_off=(34,20))
def draw(S,t):
    S.R_=R=t
    if CUT0<=R<CUT1: insert(S,R); return
    t=TT(R); S.T_=t; x,y,zm=cam(t); S.camera(x,y,0,zm); v=ramp(R,.05,1.2); d=dusk(t); S.post.update(vig=.34*v,vcol=(.34,.26,.34),bloom=.42,paper=.45,sat=1.05,contrast=1.02)
    back(S,t); birds(S,t); middle(S,t); portraits(S,t); castle(S,t); town(S,t); eyes(S,t); ground(S,t); statue(S,t); redhat(S,t); missiles(S,t)
    far=wide_far(R)
    if far: marotte(S,t)
    sitting(S,t); hunt(S,t); near(S,t)
    if not far: marotte(S,t)
    spot(S,t); shell(S,R)
def wide_far(R): return R>=15.75      # she is behind the others now
