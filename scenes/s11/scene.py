"""s11 THE TOWN BESIEGED, version 2 (24 December, 13:00). The tear over the town and what comes out of it; the horn; the snail; the painter; and HE, who stops the hole with the sun, and so makes the night.
Three clocks: N the scene's own second (all times in NOTES.md); TT(N) the clock on which the snail and the painter were first timed; R the second of version 1, used after the last cut, so that the last frame is the old one (it belongs to s12, too).
Version 1: scenes/s11/v1/scene.py."""
import os,sys,math; H_=os.path.dirname(os.path.abspath(__file__)); R_=os.path.dirname(os.path.dirname(H_)); sys.path[:0]=[H_,os.path.join(R_,'scenes','t_drolleries'),R_]
from kit import *
from kit.page import leaves
from kit.hands import fists
from kit.tear import tear
from kit.acting import beats
import numpy as np, skia, moves as dm
DUR=20.5; P='assets/plates/s11/'; C='assets/cut/s11/'; K='assets/cut/cast/'; sin,cos,pi=math.sin,math.cos,math.pi
import importlib.util as _u
def _mod(n,f): s=_u.spec_from_file_location(n,os.path.join(R_,f)); m=_u.module_from_spec(s); s.loader.exec_module(m); return m
vm=_mod('s11_vil','scenes/t_villagers/moves.py'); hh=_mod('s11_hh','scenes/t_heavenhell/moves.py')
N0,N1=11.5,19.125      # his close shot: from .. to; then the last wide picture
CUT0,CUT1=12.75,15.375      # the same two cuts on the clock of version 1 (R)
#       new second -> clock of the gags. The pairs a ten thousandth apart are jumps
TN=[(0,.5),(4.125,4.4),(4.625,4.5),(7.2499,7.124),(7.25,8.25),(7.5,8.5),(7.625,8.75),(8.,9.125),(8.7499,9.5),(8.75,9.625),(8.9999,9.74),(9.,9.75),(9.375,10.125),(10.1249,10.95),(10.125,11.),(10.5,11.375),(11.5,12.)]
TW=[(0,.5),(5.5,6.),(6.25,7.),(6.625,7.375),(6.6251,7.625),(10.5,11.5),(11.75,12.9)]
T2=[(14.75,13.3),(15.125,13.7),(16.5,16.75),(17.5,19.1)]
RN=[(N1,15.375),(19.875,15.875),(20.,16.),(30.,26.)]      # new second -> second of version 1, after the last cut: from 20.0 on simply four seconds less
_RR=[0.]
def late(): return _RR[0]>=CUT1
def TT(R): return keys(R,T2,lambda u:u)
_step=step; _PN=[None,None]
def step(t): return _PN[1] if _PN[0]==t else _step(t)      # after the insert the clock of the gags runs fast; the paper people still change only 8 times a second
def setup(S):
    for n in('snail','rabbit','rabbit_horn','rabbit_spear','sitter','sol_red','sol_green','vil_yellow','vil_pointer','vil_overseer','vil_bluelady','vil_orange','vil_rosegown'): setattr(S,n,Puppet(S,K+n))
    S.snail.parts['shell']['img']='../../s10/shell_small.png'; [S.snail.parts[n].update(img=f'../../s10/snail_{n}.png') for n in('foot','neck','head')]; dm.SHELL='assets/cut/s10/shell_big.png'      # the same animal as in s10
    S.vgreen=Puppet(S,K+'vil_green'); S.painter=Puppet(S,K+'painter_rig'); S.mar=Puppet(S,'assets/cut/fool/marotte_short'); S.fool=fists(S,Puppet(S,'assets/cut/fool/motley'))
    for f in('sky_day','sky_dusk','ground','town','castle','jround','middle','sun'): S.tex(P+f+'.png')
    for f in('ground','castle','middle','town','jround','sky'): S.tex(C+'h_'+f+'.png')
    S.w10=_mod('s11_w10','scenes/s11/tear_old.py'); [S.tex('assets/cut/s05/'+f+'.png') for f in('sun2_rays','sun2_awake','sun2_asleep')]
    for n in FALL+(PEEK,OUTER): setattr(S,'d_'+n,Puppet(S,K+n))
    for q in(S.vgreen,S.vil_bluelady,S.vil_orange,S.vil_rosegown): q.parts['order_hat']['img']='../../s11/redhat.png'      # one clear red
    S.vgreen.parts['head']['faces']['laugh']='../../s11/laugh_green.png'; [S.tex(C+f) for f in('redhat.png','laugh_green.png','h_sunshock.png','hair_0.png','hair_1.png','hair_2.png','hair_3.png')]
    S.tex(TWR); S.tex(C+'rtower.png'); S.tex(dm.SHELL); S.tex(PORT); S.tex(STAT); S.tex(K+'hat_of_order.png')
    for f in('easel_back','easel_A','easel_B','pcity','bushA','bushB','splat','eye_white','eye_pup','eye_shut','eye_lid'): S.tex(C+f+'.png')
FLOW=['orangeflower','bell5','redflower','bell4','orangeflower','bell9']
# ------------------------------------------------ light and camera
def dusk(t): return ramp(t,13.7,15.7) if _RR[0]<CUT1 else max(ramp(t,13.7,15.7),lerp(.90,1.,smooth(clamp((_RR[0]-CUT1)/.62))))      # after the insert the sky is orange already
def gz(y): return lerp(300,-150,clamp((y-215)/330,-.3,1.4))       # the ground is a plane: how deep a foot at height y stands
CAMN=[(0,(-150,-92,1.)),(2.,(-150,-92,1.)),(2.625,(-352,108,1.40)),(4.125,(-352,100,1.42)),(4.7,(-560,-150,1.92)),(7.,(-574,-158,2.)),(7.6,(570,154,1.66)),(11.5,(576,158,1.74))]      # on the scene's own clock; it stands still while a face changes. After his close shot it does not move at all
FOCN=[(0,(60,-60,1000)),(2.,(60,-60,1000)),(2.625,(-440,210,420)),(4.125,(-400,190,430)),(4.7,(-560,-80,330)),(7.,(-590,-90,300)),(7.6,(590,195,430)),(20,(590,195,430))]   # where the light falls
LITN=[(0,0),(1.9,.1),(2.625,.72),(20,.8)]
def FX(t,near=1.,**k):
    """near 0..1: how black it goes when the sun stands behind it"""
    d=dusk(t); return dict(flat=d*(.55+.40*near),flatcol=(.24-.17*near,.065-.035*near,.10-.045*near),**k)
SPOT='''uniform vec2 c; uniform float r; uniform float k; uniform float d; uniform vec2 c2; uniform float r2; uniform float w2; uniform float e;
vec4 image(vec2 p){ vec2 q=(p-c)/vec2(1.25,1.); float n=.10*(fbm(p*2.2)-.5); float a=smoothstep(r*1.35,r*.45,length(q)+n); a=max(a,w2*smoothstep(r2*1.35,r2*.45,length(p-c2)+n)); vec3 lo=mix(vec3(1),mix(vec3(.50,.53,.70),vec3(.86,.78,.68),e),k), hi=mix(vec3(1),vec3(1.10,1.05,.96),k); vec3 m=mix(lo,hi,a); m=mix(m,vec3(1.),d); return vec4(m,1.); }'''
GLOW='''uniform vec2 c; uniform float r; uniform float k;
vec4 image(vec2 p){ float d=length(p-c)/r; float g=exp(-pow(max(d-.82,0.)*1.05,1.)*1.5); vec3 col=mix(vec3(.62,.05,.03),vec3(1.0,.42,.12),exp(-max(d-1.,0.)*2.2)); return vec4(col*g*k,0.); }'''
def warm(N): return 1-smoother(clamp((N-2.)/.6)) if N<4 else smoother(clamp((N-4.3)/.5))*(1-smoother(clamp((N-7.1)/.45)))      # 1 in the wide pictures: the edge is a light warm brown, not the strong blue grey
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
    if late(): redsun(S)
    S.sprite('assets/plates/s02/far3.png',-60,-30,w=2900,anchor=(.5,0),z=4200,flat=.10+.82*d,flatcol=(lerp(.70,.30,d),lerp(.80,.07,d),lerp(.88,.10,d)))
    if late(): babel(S,t)
    elif S.N<4.875: flood(S,S.N)
TWR=C+'tower_plain.png'      # the tower of s09, its floor without numbers and letters (bake_last.py)
def ftower(S,p,x,y,k,z,fx,ffx,pose,face,flip,hf=1.30,**fk):
    """the one tower of the film (s09): floor centre at pixel (567,267) of 1134x2148; his feet near (450,300)"""
    q=k*660/1134; S.sprite(TWR,x,y,h=2148*q,anchor=(.5,267/2148),z=z,**fx); X,Y=x-60*q,y+46*q
    return S.fool.draw(X,Y,480*k*hf,t=p,z=z,flip=flip,seed=2,pose=pose,face=face,show=('robe','crown','compass','openL'),sleeves='front',**{**ffx,**fk})
# the first picture: the tear over the town, he small beside it on his tower, and they fall out of it, one after the other
XA,YA,RA=78,-424,110.; TOWA=(352,-306,.32)
FALL=('laundry','worrier','whome','sulker'); PEEK='stocking'; OUTER='worrier'
FH=dict(sulker=232,whome=238,laundry=236,worrier=226)      # how tall each is when he is down at the roofs
def fallpos(i,p):
    """number i leaves the tear at .9-.85*i and is down behind the roofs 2.4 s later; he turns over slowly. The last one leaves at .9, so that nobody falls while the horn is blown"""
    u=(p-(.875-.85*i))/2.4; return u,XA-8-(26 if i%2 else 62)*u,YA+30+470*u**1.25,lerp(.50,1.,min(1,u*1.5)),(1 if i%2 else -1)*(16+170*u)
def flood(S,N):
    p=step(N); hz=dict(flat=.07,flatcol=(.46,.60,.78))
    def one(i):
        u,x,y,k,ro=fallpos(i,p); n=FALL[i]; h=FH[n]*k; P_=getattr(S,'d_'+n); a=math.radians(ro)      # turned round his middle, not round his feet
        w=9*sin(p*5+i); P_.draw(x-sin(a)*h*.5*1.,y+cos(a)*h*.5,h,t=p,rot=ro,pose=dict(armL=-30+w,armR=30-w,legL=10+w,legR=-10-w,tail=2*w,head=-6),z=2990,seed=30+i,shadow=.35,shadow_blur=8,shadow_off=(4,8),**hz)
    I=[i for i in range(4) if 0<=fallpos(i,p)[0]<=1]; o=460*smoother(clamp((N-4.1)/.55))      # o: out of the picture to the right before the snail comes
    u_=smoother(clamp((N-2.)/.625)); tear(S,XA+o,YA-230*u_,RA,N,z=3000,amb=(1.,.97,.93),between=lambda:[one(i) for i in I if fallpos(i,p)[0]<.16])
    for i in reversed(I):
        if fallpos(i,p)[0]>=.16: one(i)
    x,y,k=TOWA; x+=o+350*u_; f=dict(flat=.10,flatcol=(.46,.60,.78)); ftower(S,p,x,y,k,3000,f,dict(flat=.05,flatcol=(.46,.60,.78)),add(dangle(N,.6,1.5),dict(root=(5,0,0),torso=4,head=-4,crest=10,armL=62,foreLo=58,armR=-14,foreR=-16,h_compass=(12,0,0,1.2,1.2))),'worry',False)
FX_,FY_,FK=-226,-286,.275      # the last picture: middle of the red wheel on top of his round tower, and its scale
def babel(S,t):
    """the last picture, as in version 1: his tower, him, the tear beside him. While the red sun still sticks in it, it is dark"""
    R=S.R_; d=dusk(t); x,y,k_=FX_,FY_,FK; dk=min(1,d*2.2); f=dict(flat=lerp(.10,.92,min(1,d*1.5)),flatcol=(lerp(.46,.17,dk),lerp(.60,.04,dk),lerp(.78,.075,dk))); p=step(R)
    X,Y,rr=TX2,TY2,44; stuck=sunfall(S.N)[4]; k=(1-.5*d)*(.8+.12*sin(p*7.3))*(1-stuck); S.points([[X,Y]],[[360,360]],(.50,.26,.95,.40*k),z=3000,blend='add')
    sx,sy=S.project(X,Y,3000); x0,y0=sx/S.cam[3]+S.cam[0],sy/S.cam[3]+S.cam[1]      # the same place on the screen, given for depth 0
    with S.group(keep=True) as g:
        S.w10.rift(S,x0,y0,rr*1.75,side=1.)
        if stuck: S.points([[x0,y0]],[[400,400]],(.05,.01,.03,.8)); redsun(S)
    with S.group(keep=True) as h: S.w10.tear(S,x0,y0,rr,R,.85,5,g)
    S.layer(h,tint=(1-.30*d,1-.52*d,1-.42*d))
    if not stuck: redsun(S,True)
    S.fool.parts['robe']['img']='robe_darkshoes.png'      # the shoes in the dusk as they were
    ftower(S,R,x,y,k_,3000,f,dict(flat=lerp(.05,.52,d),flatcol=(lerp(.46,.12,d),lerp(.60,.01,d),lerp(.78,.02,d))),add(dangle(R,1.3,1.5),dict(torso=7,head=15,crest=20,armR=-12,foreR=-10,h_compass=(15,0,0,1.4,1.4),armL=9,foreLo=4)),'sad',False); S.fool.parts['robe']['img']='robe.png'
TX2,TY2=-338,-390
OUT=N1+.375      # the red sun drops out of the hole
def sunfall(N):
    """where the red sun is in the last picture: it sticks in the tear, drops out, grows and sinks behind the roofs to its old place (0,-60), w=456"""
    p=step(N); q=clamp((p-OUT+.125)/.625); e=smooth(q)*.5+.5*q; e=e if q<1 else 1.; ang=-70*(1-e)
    return lerp(TX2,0,e),lerp(TY2,-60,e**1.35)-46*sin(pi*e)*(1-e),lerp(112,456,e),ang,q<=0
def redsun(S,front=False):
    x,y,w,ro,stuck=sunfall(S.N); e=clamp((w-112)/344)
    if front and e>.5: return
    if not front: S.shader(GLOW,dict(c=(x/540,-y/540),r=w/456*220/540,k=.85*lerp(.35,1.,e)),blend='add')
    S.sprite(P+'sun.png',x,y,w=w,rot=ro,screen=True,emit=.10)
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
def climb(p): return min(p,6.25)*.9 if p<8.4 else 6.3+(min(p,13.9)-8.4)*.3
def snail(S,t):
    p=step(t); c=climb(p); n=math.floor(c); y=240-23*(n+smooth(c-n)); stop=6.25<=p<8.4 or p>13.9
    pose=dm.snail_crawl(c/.9,.9) if not stop else {}; k=.75*max(0,1-abs(p-6.25)/.2)
    look=ramp(p,4.5,5.)*(1-ramp(p,8.4,9.)); pose=padd(pose,dict(neck=-14*look,head=-14*look,eyeL=-26*look,eyeR=-22*look))
    if 6.375<=p<8.4: pose=padd(pose,dict(eyeL=keys(p,[(6.375,34),(6.5,-6),(6.625,12),(6.75,5)],lambda u:u)))
    if p>14.4: pose=padd(pose,dict(neck=-24,head=-22,eyeL=-34,eyeR=-30))
    pose=padd(pose,dm.snail_hide(k)) if k>0 else pose; face=pick(p,[(0,'calm'),(5.5,'happy'),(6.25,'blink'),(6.375,'us'),(8.5,'happy'),(14.4,'shock')])
    S.eyetop=(-690,-232); S.M_snail=S.snail.draw(JX+21,y,212,t=t,pose=pose,face=face,flip=True,rot=-90,z=240,seed=1,**FX(t,.95,shadow=.4,shadow_blur=12,shadow_off=(6,7)))

def ease_(p,K): return keys(p,K,lambda u:u)
#          x    y   h    first pose, hand (part,px,py), arm keys by pose of a throw: take, show, wind up, wind up, let go, follow
CREW=[('vil_overseer',-394,-34,292,5.0,('foreL',318,62),[dict(armL=30,foreL=20),dict(armL=-38,foreL=-20),dict(armL=-132,foreL=-34,torso=-9,head=-6),dict(armL=-40,foreL=-8,torso=9,head=4),dict(armL=6,foreL=14,torso=13,head=8),dict(armL=24,foreL=22,torso=4)]),
      ('sol_green',-358,-20,282,5.25,('armR',165,560),[dict(armR=-10),dict(armR=-78),dict(armR=-176,torso=-8,head=-6),dict(armR=-104,torso=8,head=4),dict(armR=-48,torso=12,head=6),dict(armR=-14,torso=3)]),
      ('vil_yellow',-462,-34,292,4.875,('foreL',382,186),[dict(armL=40,foreL=30),dict(armL=-22,foreL=-42),dict(armL=-88,foreL=-66,torso=-10,head=-7),dict(armL=-42,foreL=-22,torso=9,head=4),dict(armL=6,foreL=8,torso=13,head=8),dict(armL=30,foreL=24,torso=4)]),
      ('sol_red',-510,-34,280,5.125,('foreL',74,288),[dict(armL=8,foreL=0),dict(armL=-40,foreL=-66),dict(armL=-112,foreL=-70,torso=-7,head=-5),dict(armL=-58,foreL=-66,torso=8,head=4),dict(armL=-20,foreL=-50,torso=11,head=6),dict(armL=4,foreL=-10,torso=3)])]
def nth(i): return (2,2,2,3)[i] if late() else 1     # how many handfuls each of them throws: one; in the last picture lies on the grass what they threw in version 1
HAT0=5.625      # pose at which the straw hat comes off
HATS_={0:('hat_grey',62,0),1:('hat_straw',104,0),2:('hat_mauve',64,0)}
def hatsof(): return HATS_ if late() else {1:HATS_[1]}
def crew_pose(i,p):
    """(pose, thing in the hand: None | 'flower' | 'hat', number of the throw)"""
    n_,x,y,h,t0,hand,K=CREW[i]; h0=HAT0+.125*(i%2)
    if i in hatsof() and p>=h0-.125:
        j=int((p-h0)*8+1e-6) if p>=h0 else -1
        if j<0: return dict(K[2],torso=0,head=4),None,9       # the hand goes up to the hat
        if j==0: return K[2],'hat',9
        if j==1: return K[2],'hat',9
        if j<=3: return K[j+1],None,9
        if j<9: return K[5],None,9
        return dict(K[5],torso=5,head=7),None,9
    a=p-t0
    n=.75*nth(i)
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
        face='shock' if turn or 6.375<=p<8.6 else 'angry' if p<6.375 else 'scared'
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
        else: n_,w,_=HATS_[i]; S.sprite(K+n_+'.png',hx-4,hy-6,w=w,rot=-24,**sh)
    for i in range(4):
        for c in range(nth(i)):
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
        t0=HAT0+.125*(i%2)+.25; h,w,_=HATS_[i]; u=(p-t0)/.5
        if u<0 or i not in hatsof() or (i==1 and p>=6.375): continue
        x0,y0=crew_solve(S,i,t0)
        if i==1: tx,ty=S.eyetop
        if u<1: x,y=lerp(x0,tx,u),lerp(y0,ty,u*u if i!=1 else u)-(74 if i==1 else 165 if i==2 else 60)*sin(pi*u); ro=-24+(460*u if i!=1 else 379*u)
        else: v=p-t0-.5; x,y=tx-60*min(v,.7),min(240+8*i,ty-80*v+560*v*v); ro=436+70*min(v,1)
        S.sprite(K+h+'.png',x,y,w=w,rot=ro,**sh)
    if p>=6.375: x,y=S.snail.point(S.M_snail,'eyeL',20,20); S.sprite(K+'hat_straw.png',x,y+3,w=104,rot=-5+4*sin(p*5),anchor=(.5,.74),z=235,edge=.85,**FX(t,.95,shadow=.35,shadow_blur=6,shadow_off=(3,4)))   # the straw hat stays on
# ------------------------------------------------ his city: the painter's portraits of him, his golden statue, a man in the red hat of Order
PORT='assets/cut/s06/port0.png'; PORTW=(C+'port_w1.png',C+'port_w2.png'); PORTV=(PORTW[0],C+'port_w3.png',PORTW[1],C+'port_w4.png'); STAT=C+'statue.png'      # a copy of assets/cut/s08/bk/col_0.png of 04:52 (his forearms are the new ones)
def portraits(S,t):
    q=step(t); back_=dict(flat=.12*(1-ramp(q,4.6,5.)*ramp(q,7.6,8.6)),flatcol=(.36,.33,.32)) if dusk(t)<=0 else {}      # behind the gag of the hats they step back
    for i,(x,y,w,ro) in enumerate(((-262,138,82,-3),(-166,134,82,2),(-60,138,82,-2),(36,146,82,11))): S.sprite(PORTV[i] if dusk(t)<=.93 else PORT,x,y,w=w,rot=ro,anchor=(.5,.5),z=890,edge=.85,**{**FX(t,.84,shadow=.45,shadow_blur=5,shadow_off=(3,5)),**back_})
SX,SY=96,334
def statue(S,t):
    """the golden colossus of s08, small; a snail climbs on it. In the wide shot it lies on its back"""
    if not late(): return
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
HB=2.75      # the blast that takes all the hats off
CROWD=[('vil_bluelady',-10,190,262,21,1),('vil_orange',92,184,252,22,2),('vil_rosegown',196,190,256,24,3)]      # name, x, y of the (hidden) feet, height, seed, how many poses after the blast her hat is off
def hatbird(S,x0,y0,q,w,i,z,**f):
    """a red hat, blown off, has two wings: it beats them, one pose up, one pose down, and flies away up into the sky. q = seconds since it left the head"""
    k=int(round(q*8)); a=(38,-20)[k%2] if k else 8; dx=(150,96,120,150)[i]; x=x0+dx*q; y=y0-70-(300,270,285,300)[i]*q+(0,16)[k%2]; ro=(-14,-8,-12,-16)[i]
    for sd in(0,1): S.sprite(C+'redhat.png',x,y,w=w,rot=ro+(a if sd==0 else -a),anchor=(.5,.62),crop=(0,0,.505,1) if sd==0 else (.495,0,1,1),z=z,edge=.85,**f)
def crowd(S,N):
    """three women on the wall of the town, against the sky: the red hat, the ordered smile. The blast takes their hats too; they stare at him who blew; then they laugh"""
    if N>=7.2: return
    p=step(N); j=int(round((p-HB)*8))
    for i,(n_,x,y,h,sd,d) in enumerate(CROWD):
        P_=getattr(S,n_); f=FX(0,.84,shadow=.42,shadow_blur=10,shadow_off=(5,8)); side=P_.rig.get('side',{}); up=P_.rig.get('up',{}); hop=0; po={**side,'order_hat':(0,0,0,1.25,1.25)}; fc='order'; show=('order',)
        if j>=d: show=(); fc='shock'; po=dict(side,head=7,torso=3)
        if j>=7: k=(j//2)%2; po=dict(up,head=(-7,3)[k],torso=(-2,2)[k]); fc='happy'; hop=(0,8)[k] if N<4.8 else 0
        P_.draw(x,y-hop,h,t=p,pose=po,face=fc,show=show,flip=True,z=880,seed=sd,**f)
    S.sprite(C+'wall_front.png',-420,-260,scale=1/1.6,anchor=(0,0),z=900,**FX(0,.84,shadow=0))      # the wall they stand behind
def hats(S,N):
    p=step(N); f=FX(0,1.,shadow=.35,shadow_blur=10,shadow_off=(6,10))
    for i,(x,y,w,d) in enumerate([(GX+14,GY-GH+24,122,0)]+[(x,y-h+14,84,d) for n_,x,y,h,sd,d in CROWD]):
        q=p-HB-.125*d
        if 0<=q<2.6: hatbird(S,x,y,q,w,i,-20 if i==0 else 860,**f)
def redhat(S,N):
    """in front of everybody, near to us: the man in the red hat, stiff, with the same neat smile. The horn blows the hat away: hair on end, eyes wide, for six poses; then he laughs, hands on his belly"""
    p=step(N)
    if N>=4.875: return
    P_=S.vgreen; j=int(round((p-HB)*8)); side=P_.rig.get('side',{}); x,y=GX,GY; fc='order'; po={**side,'order_hat':(0,0,0,1.3,1.3)}; show=('order',); hop=0; sq=1.; hair=None
    if j>=0:
        show=()
        if j<6: i=min(2,j); po={**side,'torso':(13,10,8)[i],'head':(14,16,12)[i],'armL':side.get('armL',0)+(34,28,24)[i],'armR':side.get('armR',0)-(34,30,26)[i]}; fc='shock'; hair=j; x+=(8,14,14)[i]      # what was that?
        else: a=((j-6)//2)%2; po={**side,'torso':(-8,3)[a],'head':(-16,-2)[a],'armL':(46,34)[a],'foreL':(-104,-92)[a],'armR':(-40,-26)[a],'foreR':(96,82)[a]}; fc='laugh'; hop=(8,0)[a]; sq=(1.03,.965)[a]; x+=12
    z=gz(y); f=FX(0,1.,shadow=.42,shadow_blur=12,shadow_off=(6,9)); contact(S,x,y+2,120,18,.5,z=z); M=P_.solve(x,y-hop,GH,pose=po,squash=sq,seed=15,t=p)
    if hair is not None: S.sprite_m(C+f'hair_{hair%4}.png',M['head']@np.array([[.64,0,200-.64*140],[0,.64,60-.64*240],[0,0,1.]]),z=z,edge=.85,**f)      # the picture is made double size, head pixel (x,y) at (2x-260,2y+120); here a little larger, held at the crown of his head
    P_.draw(x,y-hop,GH,t=p,pose=po,face=fc,show=show,z=z,seed=15,squash=sq,**f)
# ------------------------------------------------ gag 1: the hunt goes home
SOLO=8.0      # pose at which the hunt goes over from the one place to the other, far below the picture
HK,HG=.74,318      # during the gag of the hats: the size of the hunting party and where its feet stand; later 1 and 402
def march(p,R=0.): return -490 if CUT1<=R else keys(p,[(0,-1290),(1.0,-1130),(2.6,-898),(3.2,-884),(5.5,-860)],lambda u:u) if p<SOLO else -490
BODY=('body','head','earL','earR','legR','legL','tail','eye','spear')
BLAST=(99.,99.5)       # (not used now: the horn rabbit turned round and blew at the first carrier)
def turnk(p,a):
    """paper figure turning round at time a: thin for one pose"""
    return .35 if a<=p<a+.125 else 1.
def hunt(S,t):
    """a pole with a hunter on it, carried home by two rabbits, a third behind them. During the gag of the hats they come up at the left, small, behind the horn, and mark time; later, in the wide shot, they stand nearer to us. The horn rabbit has run ahead"""
    p=step(t); R=S.R_; x=march(p,step(R)); solo=p<SOLO; mv=False; k_,g=(HK,HG+150*ramp(p,4.7,5.3)) if solo else (1.,402); z=gz(g); h=262*k_; f=FX(t,1.,shadow=.42,shadow_blur=10,shadow_off=(5,8)); hz=dict(flat=.12,flatcol=(.52,.58,.66),contrast=.92) if solo else {}; f={**f,**hz}; fa={**f,'shadow':.2}; lt_=p>14.4
    if not late(): return      # out of all the other pictures: they competed with the horn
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
        b=(n%4)<2; po=add(w(.2,1.6,1.2),dm.play(p,'rabbit_horn') if not lt_ else dict(horn=62,head=-8,armR=16)); po['root']=(po.get('root',(0,0,0))[0],0,0,1.08,1.); S.rabbit_horn.draw(x+392,g+4,h*.92,t=t,pose=po,face='happy' if not lt_ else 'shock',z=z,seed=4,**f)
HARE=(-674,472,300)      # where the horn rabbit stands while he blows, his size
def horn(S,N,front=False):
    """the horn: small and fat, blows with the whole body. He plants himself before the man in the red hat, fills his cheeks, blows into his face; then he lets the horn sink and is pleased with himself"""
    p=step(N); j=int(round((p-HB)*8))
    if N>=4.875 or front!=(0<=j<6): return      # while he blows, the horn is before the man's face
    x,g,h=HARE; y_=0
    if j<-3: po=dict(root=(-4,0,0),horn=20,head=4); fc='smug'      # he is there already, and up to something
    elif j<0: i=j+3; po=dict(root=((-9,-15,-18)[i],0,0,(1.02,.97,.94)[i],(1.,1.04,1.07)[i]),head=(-6,-12,-15)[i],horn=(6,2,0)[i],earL=(10,24,34)[i],earR=(8,18,26)[i],armR=(-4,-10,-12)[i]); fc='angry'
    elif j<6: i=(0,1,0,1,2,3)[j]; po=dict(root=((13,11,12,7)[i],0,0,1.07,1.),head=(-14,-13,-14,-9)[i],horn=((-10,0,0,1.18,1.30),(-9,0,0,1.10,1.18),(-10,0,0,1.10,1.18),(-6,0,0,1.04,1.06))[i],earL=(-34,-24,-32,-10)[i],earR=(-26,-18,-26,-8)[i],armR=(-12,-10,-12,-6)[i],legL=8,legR=-6); fc='blink'; y_=(10,4,8,0)[i]
    else: i=min(2,j-6); a=(j//2)%2 if j>=9 else 0; po=dict(root=(-3-3*a,0,0),head=(-4,-8,-10)[i]-5*a,horn=(20,44,56)[i],earL=(0,14,18)[i]+8*a,earR=(0,10,14)[i]+6*a,armR=(4,14,18)[i]); fc='happy'; x+=(4,12,18)[i]
    e_=44 if not 0<=j<6 else 62; po['earL']=po.get('earL',0)+e_; po['earR']=po.get('earR',0)+e_-8
    po['armR']=po.get('armR',0)-(30 if j<6 else 6)
    z=gz(g); f=FX(0,1.,shadow=.42,shadow_blur=12,shadow_off=(6,9)); contact(S,x,g+2,104,17,.5,z=z)
    M=S.rabbit_horn.draw(x,g-y_,h,t=p,pose=po,face=fc,z=z,seed=4,**f)
    if 0<=j<4: blast(S,*HORN(S,M),z,j%2)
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
def eyes(S,t):
    """by day they close in small groups (11.2 to 12.0), at dusk they open once more and close again, group by group; every eye has a half shut stage"""
    p=step(t); R=S.R_; q=step(R); fx_,fy_,_=keys(S.N,FOCN); d=dusk(t)
    for i,(x,y,w,ro,z,t0) in enumerate(EYES):
        f=FX(t,.95); e2=15.94+.078*SHUT[i]; again=late() and R<e2+.085; k=0. if late() else 1.      # in the last picture they still glow, and go out one group after the other
        if again: f=dict(emit=.55*d,bright=1-.1*d,tint=(1,lerp(1,.62,d),lerp(1,.30,d))); k=.46 if R>=e2 else 1.
        if i in(4,5) and S.N<7.2: continue      # the women stand before this house
        S.points([[x,y]],[[w*1.25,w*.95]],(.05,.02,.03,.8*(1-d)),z=z)
        if k>0:
            tx,ty=(0,-60) if again else (XA,YA+60) if S.N<HB else (fx_,fy_); dx,dy=tx-x,ty-y; n=math.hypot(dx,dy)+1e-6; m=min(1,n/260); lx,ly=dx/n*m,dy/n*m; wd=1.
            if (p*8+i*13)%61<1 and not late() and S.N>3: S.sprite(C+'eye_shut.png',x,y,w=w,rot=ro,z=z,**f); continue
            S.sprite(C+'eye_white.png',x,y+w*.05*(k<1),w=w*wd,rot=ro,sy=k,z=z,**f); S.sprite(C+'eye_pup.png',x+lx*w*.13,y+ly*w*.055+w*.05*(k<1),w=w*wd,rot=ro,sy=k,z=z,glint=.5,**f); S.sprite(C+'eye_lid.png',x,y-w*.02*(wd>1)+w*.06*(k<1),w=w*wd,rot=ro,sy=.7 if k<1 else 1.,z=z,**f)
        else: S.sprite(C+'eye_shut.png',x,y,w=w,rot=ro,z=z,**f)
# ------------------------------------------------ the Marotte
HOPS=[(2.625,-1010),(3.125,-950),(3.625,-912),(4.125,-878),(4.625,-840)]            # behind the hunt, on the clock of the gags
WIDE=[(10.25,-540,508),(10.625,-390,508),(11.0,-240,508),(11.375,-80,508),(11.75,62,508),(14.875,62,508),(15.25,-12,488),(15.625,-76,468),(16.0,-132,449),(16.375,-180,432),(99,-180,432)]   # in the wide shot, on the scene's own clock: she comes, stops, sees him, and sets off to the left, to the foot of his tower
HW=430      # near to us in the wide shot: her face must be read
def marotte(S,t):
    """The Marotte hops after the hunt. In the wide shot the violet light flares: she stops dead; her eyes go to it, then her whole head; she looks up at him, a beat, she knows him, a jump for joy. After the insert she sees that he is sad and hops off to him, to the left, before anything else moves. She keeps some of her red in the dark"""
    p=step(t); R=S.R_; q=max(step(R),16.375); H=300
    if not late(): return      # she stands at the foot of his tower and looks up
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
# ------------------------------------------------ HE, close: he stops the hole with the sun
#   11.50 worry, he looks at the hole; a devil falls out of it, another climbs up in it
#   12.75 worry, he looks up at the sun: round, just as big
#   13.75 concentrate: the Compass comes up, 14.25 shuts on the sun; 14.75-15.9 he swings it down across the sky; 16.0-16.125 in; the light behind stops
#   16.75 happy; 17.5 the sun turns red from its edge; 17.875 shock; the sky goes red, the last eyes in the town shut
LEG=2664.
TX,TY,TR=-556,34,168.      # the tear
SX0,SY0,SR=-208,-316,166.      # the sun, just as big
FX0,FY0,FS=(-20,392),(-94,372),660.      # his fist when he pushes the sun into the tear; when he takes it from the sky; from the fist to the middle of the sun
HX,HY,HH=452,2262,2620      # him
def _ang(a,b): return math.degrees(math.atan2(b[0]-a[0],a[1]-b[1]))
def way(n):
    """pose n of the close shot -> (middle of the sun, fist, angle of the Compass 0 = up, half the angle between its legs, what the sun does)"""
    A0,A1=_ang(FY0,(SX0,SY0)),_ang(FX0,(TX,TY)); half=10.6
    if n<22: dy={18:760,19:330,20:60}.get(n,24); return (SX0,SY0),(FY0[0],FY0[1]+dy),A0,(17 if n>=20 else 8),'free'
    if n<26: return (SX0,SY0),FY0,A0,half,'held'
    if n<37:      # the swing: ten poses, slow at both ends, a swing of a clock's hand round his fist
        u=(.03,.10,.21,.34,.48,.62,.75,.86,.94,.985,1.)[n-26]; F=(lerp(FY0[0],FX0[0],u),lerp(FY0[1],FX0[1],u)); a=lerp(A0,A1,u); r=lerp(math.hypot(SX0-FY0[0],SY0-FY0[1]),math.hypot(TX-FX0[0],TY-FX0[1]),u)-26*(n>=35); q=math.radians(a); return (F[0]+r*sin(q),F[1]-r*cos(q)),F,a,half,'held'
    if n<41: return (TX,TY),(FX0[0]-(10 if n<39 else 4),FX0[1]-(6 if n<39 else 2)),A1,half,'in'
    k=n-41; return (TX,TY),(FX0[0]+(70,150,240)[min(k,2)],FX0[1]+(110,420,900)[min(k,2)]),A1+(8,20,30)[min(k,2)],(15,10,8)[min(k,2)],'in'
RED=(48,57)      # poses in which the sun turns red, from its edge to its middle
def red(u): return clamp((u*8-RED[0])/(RED[1]-RED[0]))
def eve(u): return .86*smooth(clamp((u*8-50)/8.))
RIM='''uniform vec2 c; uniform float r; uniform float a; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.)-c; float l=length(q)/r+.07*(fbm(p*7.)-.5)*step(.001,a)*step(a,.999); float k=smoothstep(a-.10,a+.05,l); return vec4(k); }'''
def sunface(S,x,y,n,st,u,**fx):
    """the sun he made in scene 5. Free: rays, awake. Between the points: wide eyes. In the hole it turns red from the edge"""
    f=dict(z=0,edge=.85,**fx)
    if st=='free': S.sprite('assets/cut/s05/sun2_rays.png',x,y,scale=SR/660*.80,rot=11.25*((n//4)%2),z=0,shadow=.25,shadow_blur=6,shadow_off=(3,6))
    im='../s11/h_sunshock.png' if st!='free' else 'sun2_awake.png'; sh=dict(shadow=.35,shadow_blur=12,shadow_off=(7,12)) if st!='in' else {}
    sx,sy=(.965,1.03) if st=='held' else (1.,1.); r=red(u); w=2*SR*(1.02 if st=='in' else 1.)
    S.sprite('assets/cut/s05/'+im,x,y,w=w,sx=sx,sy=sy,emit=.10,**{**sh,**f})
    if r>0:
        with S.group(keep=True) as m: S.shader(RIM,dict(c=(x,y),r=SR*1.02,a=1.08*(1-r)))
        with S.group(keep=True) as g: S.sprite(P+'sun.png',x,y,w=w*456/440*1.01,z=0,emit=.10)
        S.layer(g,mask=m['tex'])
HIM=[dict(t=N0,pose=dict(root=(2,0,0),torso=3,head=-1,crest=6),face='worry',swap={'eyes':'left'}),
     dict(t=N0+1.25,pose=dict(root=(1,0,0),torso=1,head=11,crest=16),face='worry',swap={'eyes':'up'}),
     dict(t=N0+2.25,pose=dict(root=(0,0,0),torso=-2,head=5,crest=4),face='concentrate',swap={'eyes':'up'}),
     dict(t=N0+3.25,pose=dict(root=(-4,0,0),torso=-6,head=-4,crest=-10),face='concentrate',swap={'eyes':'left'},mv=10,ant=False),
     dict(t=N0+5.25,pose=dict(root=(1,0,0),torso=1,head=6,crest=14),face='happy',swap={}),
     dict(t=N0+6.375,pose=dict(root=(4,14,0),torso=4,head=7,crest=30),face='shock',swap={},mv=2)]
WIN=[(557,435,70),(451,435,70),(1013,451,50),(1074,448,50)]      # the eyes in the houses below: place on the plate, width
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
EVE='''uniform vec2 c; uniform float d;
vec4 image(vec2 p){ float l=length((p-c)*vec2(.8,1.)); float n=.12*(fbm(p*2.)-.5); float a=smoothstep(1.9,.10,l+n); vec3 m=mix(vec3(.50,.20,.26),vec3(1.16,.64,.40),a); return vec4(mix(vec3(1.),m,d),1.); }'''
def close(S,N):
    u=N-N0; p=step(N); n=int(math.floor(step(u)*8+1e-6)); d=eve(step(u)); r=red(step(u)); S.camera(0,0,0,1.); S.post.update(vig=.34,vcol=(.34,.26,.34),bloom=.42,paper=.45,sat=1.05,contrast=1.02)
    (sx,sy),F,ax,half,st=way(n)
    S.sprite(P+'sky_day.png',0,-110,w=2700,z=2600)
    if d>0: S.sprite(P+'sky_dusk.png',0,-110,w=2700,z=2600,opacity=min(1,d*1.35))
    fc=lambda a,b:tuple(lerp(q,w,min(1,1.6*d)) for q,w in zip(a,b))
    S.sprite('assets/plates/s02/far3.png',-60,210,w=2500,anchor=(.5,0),z=1800,flat=.22+.60*d,flatcol=fc((.62,.76,.88),(.62,.20,.14)))
    mx,my,mk=-300,900,.98; S.sprite(C+'h_middle.png',mx,my,scale=mk/2,anchor=(.5,1),z=700,flat=.10+.62*d,flatcol=fc((.50,.62,.76),(.16,.03,.07)))
    S.sprite(C+'rtower.png',mx+72*mk,my-381*mk,h=355*mk,anchor=(.5,1),z=700,flat=.10+.62*d,flatcol=fc((.50,.62,.76),(.16,.03,.07)))
    for ex,ey,w in WIN:      # they look at the hole; when the sky turns red they glow. They go out in the last picture
        X,Y=mx+(ex-752)*mk,my+(ey-992)*mk; g=dict(z=700,flat=.08*(1-d),flatcol=(.50,.62,.76),emit=.75*d); o=1.; tx,ty=TX-X,TY-Y; m=math.hypot(tx,ty)+1e-6; m=min(1,m/200)/m
        S.points([[X,Y]],[[w*1.25,w*.95]],(.05,.02,.03,.8*(1-d)),z=700)
        if o>0: S.sprite(C+'eye_white.png',X,Y+w*.05*(o<1),w=w,sy=o,**g); S.sprite(C+'eye_pup.png',X+tx*m*w*.13,Y+ty*m*w*.055+w*.05*(o<1),w=w,sy=o,glint=.5,**g); S.sprite(C+'eye_lid.png',X,Y+w*.06*(o<1),w=w,sy=.7 if o<1 else 1.,**g)
        else: S.sprite(C+'eye_shut.png',X,Y,w=w,**g)
    b=tuple(lerp(q,w,d) for q,w in zip((.72,.78,.70),(.16,.05,.07))); S.sprite(C+'bushB.png',-925,640,w=420,anchor=(.5,1),z=30,tint=b,shadow=.3); S.sprite(C+'bushA.png',930,700,w=460,anchor=(.5,1),z=30,tint=b,shadow=.3)
    if st=='free': sunface(S,sx,sy,n,st,u)
    # the hole: what climbs up in it, and later the sun
    glow=lambda q:1.-smooth(clamp((q-N0-37/8.)/.25)); Pk=getattr(S,'d_'+PEEK); up=(1.,1.,1.,1.,.82,.55,.30,.12,0.,0.,0.)[min(n,10)]
    def inside():
        if n<38: q=n in(24,25,26,27); Pk.draw(TX+16,TY+500+360*up,620,t=p,pose=dict(head=(-10,6)[(n//7)%2] if n<22 else 10,torso=2),z=0,seed=41,flip=False,tint=(1.05,.98,1.08),bright=1.25,shadow=.3)
        if st=='in':
            S.points([[TX,TY]],[[TR*3.4,TR*3.4]],(.04,.01,.05,.9*(1-glow(N)))); sunface(S,sx,sy,n,st,u)
    tear(S,TX,TY,TR,N,glow=glow,between=inside,amb=tuple(lerp(a,b,d) for a,b in((1.,1.),(.985,.80),(.95,.72))))
    if n<13:      # one who is out already falls past the roofs
        q=n/12.; h=300; ro=-10-150*q; a=math.radians(ro); x,y=TX+50+120*q,TY+110+660*q**1.6; w=8*sin(p*5); S.d_worrier.draw(x-sin(a)*h*.5,y+cos(a)*h*.5,h,t=p,rot=ro,pose=dict(wingL=-24+w,wingR=20-w,head=-8,armL=w),z=0,seed=42,shadow=.4,shadow_blur=12,shadow_off=(8,12))
    if d>0: S.shader(EVE,dict(c=(TX/540,-TY/540),d=d),blend='mul')
    a=beats(N,HIM,soft=.35); ll=dict(tint=(1.,1-.36*d,1-.46*d),shadow=.42,shadow_blur=16,shadow_off=(10,14),rim=.3); jaw=dict(a['pose'])
    parts=dict(crown=dict(glint=.5)); P_=S.fool; near_=19<=n<43
    show=('robe','crown'); ps=add(jaw,dict(armR=14,foreR=12))
    if not near_:      # the hands are below the picture; in the shock the open hand flies up
        i=n-51; ps=add(ps,dict(armL=8,foreLo=6) if i<0 else dict(armL=(20,34,30)[min(i,2)],foreLo=(96,128,122)[min(i,2)]))
        P_.draw(HX,HY,HH,t=p,z=0,flip=False,seed=2,pose=ps,face=a['face'],swap=a['swap'],show=show+('openL',),sleeves='behind',parts_fx=parts,**ll)
    else:
        q=math.radians(ax); hx,hy=F[0]-46*sin(q),F[1]+46*cos(q); g=(27,140)
        al,bl=aim(P_,HX,HY,HH,ps,p,F[0],F[1],g,flip=False) if n<43 else (14,40); ps={**ps,'armL':al,'foreL':bl}
        M=P_.draw(HX,HY,HH,t=p,z=0,flip=False,seed=2,pose=ps,face=a['face'],swap=a['swap'],show=show,hide=('handL',),sleeves='behind',parts_fx=parts,**ll)
        if st=='held': sunface(S,sx,sy,n,st,u)
        D=FS+46; compass_up(S,hx,hy,ax,half,D+52,0,True,edge=.85,**{**ll,'shadow_blur':10,'shadow_off':(7,10)})
        from kit.puppet import mat; m=M['handL']; k=math.sqrt(abs(np.linalg.det(m[:2,:2]))); S.sprite_m(os.path.join(P_.dir,P_.parts['handL']['img']),mat(F[0],F[1],180+ax+8,k,k,*P_.parts['handL']['pivot']),z=0,**{'edge':getattr(S,'edge',0.),**ll})      # the wrist towards the sleeve, the fingers across the shaft
    if r>0: S.shader(GLOW,dict(c=(TX/540,-TY/540),r=SR/540*1.2,k=.55*max(d,.4*r)),blend='add')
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
    if 7.<S.N<7.7: S.sprite('assets/plates/s02/fg_tree.png',40,640,h=1500,anchor=(.148,1),z=-480,sharp=1.4,flat=.22,flatcol=(.10,.085,.06),bright=1.9)      # the pan passes behind a near tree
    u=1. if late() else 0.
    if u>0: S.sprite('assets/plates/s02/near_branch.png',1015+520*(1-u)+4*sin(t*.7),-734-130*(1-u),w=640,anchor=(.05,0),flip=True,rot=-3+1.1*sin(t*.9),screen=True,sharp=1.6,flat=.40+.55*d,flatcol=(.03,.025,.035))
VSH=1400.      # the contract with s10: the spiral centre slides left in a straight line, x=-VSH*t, and never stops
def shell(S,R):
    if VSH*R<3300: dm.shell_fill(S,3600,x=-VSH*R,screen=True,edge=.85,shadow=.55 if R>.01 else 0,shadow_blur=40,shadow_off=(34,20))
def draw(S,t):
    S.N=N=t; shot=1 if N<N0 else 2 if N<N1 else 3; tt=lambda v:keys(v,TN,lambda u:u)
    if shot==2: _RR[0]=S.R_=14.; _PN[:]=[None,None]; close(S,N); return
    if shot==1: t=tt(N); R=float(np.interp(t,[b for a,b in TW],[a for a,b in TW])); _PN[:]=[t,_step(tt(_step(N)))]
    else: R=keys(N,RN,lambda u:u); t=TT(R); _PN[:]=[t,_step(TT(_step(keys(_step(N),RN,lambda u:u))))]
    _RR[0]=S.R_=R; S.T_=t
    if shot==1:
        x,y,zm=keys(N,CAMN,smoother); e=warm(N); v=ramp(N,.05,1.2); S.camera(x,y,0,zm); S.post.update(vig=lerp(.34,.15,e)*v,vcol=(lerp(.34,.46,e),lerp(.26,.32,e),lerp(.34,.20,e)),bloom=.42,paper=.45,sat=1.05,contrast=1.02)
    else: S.camera(0,0,0,1.); S.post.update(vig=.34,vcol=(.34,.26,.34),bloom=.42,paper=.45,sat=1.05,contrast=1.02)
    back(S,t); birds(S,t); middle(S,t)
    if 7.2<N<8: S.sprite(C+'bushB.png',-425,250,h=430,anchor=(.5,1),z=890,flat=.10,flatcol=(.50,.60,.70))      # a tree before the left end of the painted wall: it shows only in the fast pan
    if shot==1: crowd(S,N)
    portraits(S,t); castle(S,t); town(S,t); eyes(S,t); ground(S,t); statue(S,t); missiles(S,t); sitting(S,t); hunt(S,t)
    if shot==1: horn(S,N); redhat(S,N); horn(S,N,True); hats(S,N)
    near(S,t); marotte(S,t); spot(S,N); shell(S,N)
