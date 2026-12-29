"""s30 shot 5a, THE RIVER OF DEVILS: one unbroken flight, 13.5 s. See the table PLACES below.
    import sys; sys.path.insert(0,'scenes/s30/flight'); import flight
    flight.setup(S)              # once, loads assets/plates/s30/cards_*.npy (about 1.7 GB of pictures)
    flight.draw(S,t)             # t 0..13.5, any order; draws the whole picture and sets S.post
    c=flight.cam(t)              # dict s,u,y,X,Z,yaw,pitch of the camera; flight.bank(t) its roll; flight.statue(t) -> (s,u,y) of his golden statue
    flight.put(L,name,s,u,h,...) # a paper card at way s, sideways u, h men high (L: a list of cards)
Way s and sideways u: s counts along the line of the flight, u to the right of it, y up, all in heights of a man."""
import os,sys,json,math,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE]
from kit import *
from kit.tear import tear,flames
import kit.engine as KE
import w3d; from w3d import World,FOC,SKYF
O='assets/plates/s30/'; DUR=13.5
# ---- the places: name, from second, to second, from way s, to way s
PLACES=[('him and the hole',0.,1.5,0,17),('May, the river (s21)',1.5,4.0,17,49),('July, the hay (s22)',4.0,6.25,49,77),('winter, the wood (s24)',6.25,8.5,77,95.5),('the good valley, folded (s02)',8.5,10.5,95.5,124),('hell, the hollow giant, his tower',10.5,13.5,124,156)]
B=[-99,17,49,77,95.5,124,999,999]
MOUTH=157.; GIANT=158.
# ---- smooth curves through points
from scipy.interpolate import PchipInterpolator as _P
def curve(*k): a=np.array(k,float); f=_P(a[:,0],a[:,1]); lo,hi=a[0,0],a[-1,0]; return lambda t:float(f(min(max(LATE(t),lo),hi)))
_L=_P([0.,.25,.5,.75,1.,1.25,1.5,1.75],[0.,.10,.22,.42,.73,1.09,1.43,1.75])
def LATE(t): return float(_L(t)) if 0<t<1.75 else t      # the lens stays with him for a third of a second longer, then it whips after the statue; from 1.75 on everything is on time
CS=curve((0,1.15),(.25,1.55),(.7,6.6),(1.5,18),(2.75,35),(4.0,50),(5.1,65),(6.25,78.5),(7.3,87),(8.5,97),(9.6,109.6),(10.4,125),(11.05,133.6),(11.45,135.2),(11.95,132.2),(13.5,130.2))
CU=curve((0,0),(1.5,0),(2.4,.6),(3.4,-.6),(4.4,-.2),(5.2,1.1),(6.2,.2),(7.2,-.6),(8.6,0),(9.6,.8),(10.4,-1.5),(11.05,-7.),(11.75,-12.8),(13.5,-13.9))
CY=curve((0,4.3),(.7,4.6),(1.5,4.3),(2.25,4.4),(3.0,1.7),(3.6,1.25),(4.2,2.0),(4.9,1.15),(5.7,1.2),(6.1,2.7),(6.7,1.6),(8.0,1.7),(8.8,3.0),(9.7,2.6),(10.4,4.4),(11.15,5.2),(12.0,5.6),(13.5,5.9))
CP=curve((0,1),(1.2,0),(1.6,-9),(2.3,-13),(3.0,-3),(3.8,0),(4.6,-5),(5.6,-4),(6.1,-8),(6.8,1),(8.1,2),(8.9,-6),(9.8,-1),(10.6,-3),(12.,-2),(13.5,-1))
YAWX=curve((0,-180),(.45,-178),(.7,-152),(.9,-104),(1.1,-46),(1.35,-12),(1.75,0),(13.5,0))      # he sees his statue go past on the right and turns after it
LOOKG=curve((0,0),(10.1,0),(11.1,1),(13.5,1))      # 1: the eye turns to the giant
# ---- the line of the flight
DS=.25; S0=-160.; _s=np.arange(S0,330,DS)
def _turn(s):
    """how sharply the line bends (degrees a unit), + = to the right"""
    k=lambda a,b,v:v*np.clip((s-a)/6,0,1)*np.clip((b-s)/6,0,1); return k(20,50,1.9)+k(50,82,-2.6)+k(80,104,2.4)+k(104,130,-1.7)
_h=np.radians(np.cumsum(_turn(_s))*DS); _h-=np.interp(0,_s,_h); _x=np.cumsum(np.sin(_h))*DS; _z=np.cumsum(np.cos(_h))*DS; _x-=np.interp(0,_s,_x); _z-=np.interp(0,_s,_z)
def head(s): return np.interp(s,_s,_h)
def at(s,u):
    """way, sideways -> X,Z"""
    h=head(s); return np.interp(s,_s,_x)+np.cos(h)*u,np.interp(s,_s,_z)-np.sin(h)*u
_NEAR=0.
def su(X,Z):
    """X,Z -> way, sideways (nearest piece of the line within sight of the camera)"""
    m=(_s>_NEAR-(150 if _NEAR<24 else 14))&(_s<_NEAR+190); x,z,sv,h=_x[m][::2],_z[m][::2],_s[m][::2],_h[m][::2]; d=(X[...,None]-x)**2+(Z[...,None]-z)**2; i=d.argmin(-1); dx,dz=X-x[i],Z-z[i]; along=dx*np.sin(h[i])+dz*np.cos(h[i]); u=dx*np.cos(h[i])-dz*np.sin(h[i]); ds=along/np.clip(1-np.gradient(h,sv)[i]*u,.35,3.); a=ds*np.gradient(h,sv)[i]; return sv[i]+np.clip(ds,-.6,.6),u      # ds: the line bends, without this the banks get stairs
sm=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
tri=lambda x:np.abs(((x)%2)-1)*2-1
def height(s,u):
    a=np.abs(u); n=np.sin(s*.31+u*.17)*.5+np.sin(s*.13-u*.37+1.)*.5+.3*np.sin(u*.9+s*.5)
    c=1.2*np.sin(s*.21); h1=-.35+.40*sm(2.9,3.8,np.abs(u-c))+sm(8,26,a)*(2.6+1.4*n)
    h2=.12*n+sm(9,30,a)*(2.2+1.6*n); h3=.22*n+sm(4,16,a)*(1.5+1.0*n)
    wall=sm(2.8,13,a); h4=wall*(np.where(u<0,14.,11.)*(1+.22*tri(s*.23)))+.55*tri(u*.42+s*.13)*sm(2,6,a)+.10*n; h5=.35*n+sm(12,40,a)*(1.5+2.*n)*(u>-40)+.6*tri(u*.21+s*.08)*sm(6,14,a)
    h0=.3*n+sm(5,18,a)*(1.5+1.5*n); w=[1-sm(B[1]-3,B[1]+3,s)]; 
    for i in(1,2,3,4): w.append(sm(B[i]-3,B[i]+3,s)*(1-sm(B[i+1]-3,B[i+1]+3,s)))
    w.append(sm(B[5]-3,B[5]+3,s)); return h0*w[0]+h1*w[1]+h2*w[2]+h3*w[3]+h4*w[4]+h5*w[5]
def ground(X,Z): s,u=su(X,Z); return height(s,u),s,u
# ---- camera and statue
def pose_n(t):      # s29: poses before second 0: -7 .. 0
    return int(math.floor(t*8+1e-6)) if t<0 else 0
def sweep(n):       # s29: how far to the right of his place he still is (his own heights)
    return {-7:.62,-6:.62,-5:.46,-4:.17,-3:.03,-2:-.02}.get(n,.62 if n<-7 else 0.)
def cam(t):      # s29: before 0 the blast throws us back from close by
    s,u,y=CS(t)-(.44*(min(-t,.9)/.83)**1.5 if t<0 else 0.),CU(t),CY(t); X,Z=at(s,u); a=math.degrees(head(s+5.)); gx,gz=at(GIANT-2,-9.); g=math.degrees(math.atan2(gx-X,gz-Z)); k=LOOKG(t); yaw=a*(1-k)+g*k+YAWX(t)
    return dict(s=s,u=u,y=y+max(0,float(height(np.array(s),np.array(u)))*.6),X=float(X),Z=float(Z),yaw=yaw,pitch=CP(t)-(5.5*math.sin(math.pi*min(1.,-t/.66)) if t<0 else 0.))      # s29: it looks down to the thieves of the statue for a moment
def bank(t):
    if t<0: return -8.*(min(-t,.83)/.83)**1.3+(2.2*math.exp(t*0-(t+.83)*4.)*math.sin((t+.83)*34) if t>-.83 else 0)*min(1,-t*4)
    d=.12; r=(cam(t+d)['yaw']-cam(t-d)['yaw'])/(2*d); return float(np.clip(r*.16,-6,6))*float(sm(1.5,2.1,t))+3.5*math.sin(min(t,1.6)/1.6*math.pi)
GAP=curve((0,-4.2),(.3,-3.8),(.62,-2.7),(.92,.0),(1.2,4.2),(1.6,7.8),(2.6,8.2),(3.3,6.5),(3.95,7.6),(4.6,6.7),(5.4,7.6),(6.0,8.3),(6.9,6.7),(7.6,7.4),(8.2,6.2),(9.1,6.9),(9.7,8.0),(10.4,9.),(13.5,40))      # how far the statue is ahead; at .9 s it overtakes us
SU=curve((0,-1.95),(.5,-2.05),(.9,-1.9),(1.3,-1.1),(1.8,0),(10.55,0),(11.4,-3.3),(13.5,-3.3)); SY=curve((0,2.25),(.6,2.35),(1.,2.3),(1.6,.5),(2.0,.0),(2.8,0),(5.7,0),(6.1,.8),(6.6,0),(9.,.2),(10.,.8),(10.6,1.9),(10.95,2.7),(11.35,2.7),(11.5,1.9))
IN=11.5      # the giant swallows it
def statue(t):
    s=CS(t)+GAP(t) if t<10.4 else float(np.interp(t,[10.4,10.75,11.08,11.38,11.5,11.62],[CS(10.4)+GAP(10.4),146,MOUTH-3.6,MOUTH-2.4,MOUTH-1.,MOUTH+1.5])); bu=lambda a,w:math.exp(-((t-a)/w)**2); u=(.55*math.sin(t*1.1)+.55*bu(3.2,.35)-.75*bu(4.75,.35)+.6*bu(7.1,.4)-.5*bu(8.6,.35)+CU(t)*.75)*(1-float(sm(9.8,10.6,t)))+SU(t); y=float(height(np.array(s),np.array(u)))+.95+.10*math.sin(t*5)+SY(t)
    if t<0: y+=(.10,.30,.52,.62,.60,.42,.20,0.)[7+max(-7,pose_n(t))]*(1 if t<-.01 else 0)      # s29: the porters hoist it
    return s,u,y
# ---- cards
KEY=('pos','right','up','uv','col','ex','arr')
def put(L,name,s,u,h,y=0.,flip=False,rot=0.,yaw=None,tint=(1,1,1),a=1.,mode=0,seed=None,cold=0.,lean=0.,sx=1.,dy=0.,w=None):
    """h = height in men; y above the ground; yaw None = turns to the camera, a number = stands fast at this angle to the line; lean 0..1 follows the slope"""
    mode=6 if mode==0 and name[:2] in('t_','tu','fl','fg','w_','fe') else mode; L.append((name,s,u,h,y,flip,rot,yaw,tint,a,mode,rnd('sd',len(L)) if seed is None else seed,cold,lean,sx,dy,w))
class Cards:
    """a list of put() turned into arrays; the ones that turn to the camera get their direction in frame()"""
    def __init__(c,W,J,L):
        n=len(L); c.n=n; g=lambda i,d=None:np.array([l[i] for l in L],float); s,u,h=g(1),g(2),g(3); c.s=s; c.u=u; X,Z=at(s,u); H=height(s,u); c.run=np.array([l[0] in RUNNERS for l in L]); c.giant=np.flatnonzero(np.array([l[0]=='giant' for l in L])); a=[J[l[0]] for l in L]; asp=np.array([q['w']/q['h'] for q in a]); c.pos=np.stack([X,H+g(4),Z],1); w=np.array([l[16] if l[16] else 0. for l in L]); c.h=h; c.w=np.where(w>0,w,h*asp)*g(14)*np.where([l[5] for l in L],-1,1); c.rot=np.radians(g(6)); c.fix=np.array([l[7] is not None for l in L]); c.yaw=np.radians(np.array([l[7] or 0. for l in L]))+head(s)
        c.leg=np.flatnonzero(np.array([l[0]=='sq_antler_big' for l in L])); c.que=np.flatnonzero(np.array([l[11] is not None and l[11]==.5 for l in L])); c.look=np.array([-1. if q['face']=='left' else 1. for q in a]); c.uv=np.array([q['uv'] for q in a]); c.arr=np.array([q['arr'] for q in a]); c.col=np.concatenate([np.array([l[8] for l in L],float),g(9)[:,None]],1); c.ex=np.stack([np.array([q['layer'] for q in a],float),g(10),g(11),g(12)],1)
        e=.6; gs=(height(s,u+e)-height(s,u-e))/(2*e); c.tilt=np.arctan(gs)*g(13)
    def flee(c,t):
        """the people who stood: when we come near they run, with the current and away from the line"""
        i=np.flatnonzero(c.run); tp=np.interp(c.s[i]-9.,[CS(q) for q in TT],TT); v=np.clip(t-tp,0,2.2); s=c.s[i]+4.2*v; u=c.u[i]+np.sign(c.u[i])*.9*v; X,Z=at(s,u); k=int(t*8)+i; P=c.pos.copy(); P[i]=np.stack([X,height(s,u)+np.where(v>0,.13*(k%2),0.),Z],1); e=np.zeros(c.n); e[i]=np.where(v>0,np.radians(np.where(c.u[i]>0,9.,-9.)+7*(k%2)),0.); return P,e
    def frame(c,r0,f0,sel=None,extra=None,pos=None):
        r=np.where(c.fix[:,None],np.stack([np.cos(c.yaw),0*c.yaw,-np.sin(c.yaw)],1),np.array(r0)[None]); up=np.array([0,1.,0])[None]; ro=c.rot+(extra if extra is not None else 0)-c.tilt; co,si=np.cos(ro)[:,None],np.sin(ro)[:,None]; R=(r*co-up*si)*c.w[:,None]; U=(up*co+r*si)*c.h[:,None]
        return dict(pos=c.pos if pos is None else pos,right=R,up=U,uv=c.uv,col=c.col,ex=c.ex,arr=c.arr)
TT=np.linspace(0,13.5,136); RUNNERS={'red','second','raker','woman22','wred','wblue','swan','swan2','sq_saw_left','sq_saw_right','sheep1','sheep2','lamb1','pig','sheepg'}
def join(*D): return {k:np.concatenate([d[k] for d in D]) for k in KEY}
import places, jokes, legs, him, take
def setup(S):
    J=json.load(open(O+'cards_r.json')); S.J=J; g=np.load(O+'ground.npy'); arr=[np.load(O+f'cards_r{k}.npy',mmap_mode='c') for k in(0,1)]; ox=arr[1][J['sq_antler_big']['layer']]; legs.ink(ox); legs.bark(ox,arr[1][J['trunk0']['layer']]); legs.swap(J,arr[0])      # c: only in memory
    sk=S.tex('assets/plates/hell3/sky.jpg'); S.W=World(S,KE.LIB,arr,g,(sk,)); S.W.may=S.tex(O+'may.jpg'); L=[]; places.build(L,J); S.fix=Cards(S.W,J,L); S.fix.pos0=S.fix.pos.copy(); S.mar30=Puppet(S,'assets/cut/fool/marotte'); S.riv=places.River(J); places.fool_place(S); jokes.setup(S); take.setup(S); S.dot=J['flame0']
    print('cards that stand:',S.fix.n,'in the river:',S.riv.n)
STARS=np.array([(360*rnd('sa',i),9+48*rnd('sb',i)**.8,.30+.62*rnd('sc',i)**3,i%14,360*rnd('sd2',i)) for i in range(420)])
SKY=SKYF.replace('uniform float T;','')+'''uniform vec3 F,Rr,U; uniform float foc; vec4 image(vec2 p){ vec3 d=normalize(F*foc/540.+Rr*p.x+U*p.y); return vec4(skyat(d,0.),1.); }'''
def clean(S):
    """kit/tear.py builds mipmaps on layers that go back into the pool: whoever gets such a layer next and shrinks it even a little sees the hole of an earlier frame (the flicker of 14 to 16 s). After every frame all layers are plain again"""
    for f in S._pool+S._stack: f.color_attachments[0].filter=(9729,9729)
def draw(S,t):
    global _NEAR
    W=S.W; c=cam(t); _NEAR=c['s'] if t<10.3 else CS(10.3); shake=(0,0); p=step(t); qk=float(sm(11.5,11.75,t))*(1-.4*float(sm(12.9,13.4,t))); W.look((c['X']+.035*qk*math.sin(p*61),c['y']+.045*qk*math.cos(p*73),c['Z']),c['yaw'],c['pitch'],bank(t)); T=t
    # one dark sky; over the winter wood it goes blue
    bl=float(sm(6.0,6.9,t)*(1-sm(8.2,9.,t))); mix=lambda a,b:tuple(float(x*(1-bl)+y*bl) for x,y in zip(a,b)); he=float(sm(9.9,10.9,t)); hx=lambda a,b:tuple(float(x*(1-he)+y*he) for x,y in zip(a,b)); sky=dict(skyc=hx(mix((1.,.86,.80),(.80,.88,1.)),(.40,.50,.78)),skyb=max(bl*.86,he*.80),skyg=1.-.9*bl-.15*he); S.camera(0,0,0)
    S.shader(SKY,dict(skyt=W.sky[0],F=tuple(W.F),Rr=tuple(W.R),U=tuple(W.U),foc=float(W.foc),**sky))
    if he>.02:      # hell has the black sky with the gold stars that 5b goes on with
        a=np.radians(STARS[:,0]); b=np.radians(STARS[:,1]); D=np.stack([np.sin(a)*np.cos(b),np.sin(b),np.cos(a)*np.cos(b)],1); x,y,z=W.project(W.C+D*300.); ok=(z>1)&(np.abs(x)<1100)&(np.abs(y)<700); r=math.radians(W.roll)
        for n in range(14):
            i=np.flatnonzero(ok&(STARS[:,3]==n)); k=STARS[i,2:3]
            if len(i): S.points(np.stack([x[i],y[i]],1),STARS[i,2]*62,np.concatenate([np.repeat(np.array([[1.35,1.12,.78]]),len(i),0),np.full((len(i),1),.95*he)],1),rot=STARS[i,4],img=f'assets/cut/s10/star{n:02d}.png')
    ss,su_,sy=statue(t); X,Z=at(ss,su_); inn=float(sm(11.45,11.6,t)); st=(float(X),sy+.9,float(Z)); un=dict(stat=st,boat=places.boatxz(t),wade=float(sm(17.,18.,ss)*(1-sm(48.,49.,ss))),road=he,statk=(.8+.7*float(sm(10.5,11.,t)))*(1.-inn),B=B,fogd=mix((52.+50.*float(sm(9.6,10.8,t)),),(21.,))[0],hole=places.hole(t),amb=hx(mix((.80,.72,.72),(.52,.59,.76)),(.74,.66,.72)),low=mix((.42,.15,.03),(.10,.10,.12)),hotk=.25+.30*he,wide=0.,mayk=1.,**sky)
    S.fix.col[S.fix.leg,3]=1.; z_=max(0.,6.4-W.look_d(S.fix.pos0[S.fix.leg[0]])); S.fix.pos[S.fix.leg]=S.fix.pos0[S.fix.leg]+np.array([0,.62*z_**1.45,0]); S.fix.rot[S.fix.leg]=-.05*z_      # the ox giant takes a step over us: his feet go up over the lens before they fill the picture
    gu=0. if t<11.5 else pick(p,[(11.375,0.),(11.5,-.10),(11.625,-.13),(11.75,.05),(11.875,-.02),(12.,0.)]); S.fix.h[S.fix.giant]=11.5*(1+gu)      # he gulps
    if t>10.:      # R19: every head in the queue turns after the golden statue
        q=S.fix; i=q.que; side=(q.pos[i]-np.array([X,0,Z]))@W.r0; q.w[i]=np.abs(q.w[i])*np.where(side>0,-1,1)*q.look[i]
    fp,fe=S.fix.flee(p); D=[S.fix.frame(W.r0,W.f0,extra=places.sway(S.fix,p)+fe,pos=fp),S.riv.frame(W,t,p,c),places.litter(S,W,t,p,(ss,su_,sy),inn),places.movers(S,W,t,p,c),S.riv.launch(W,t,p),places.sparks(S,W,t,c)]
    W.frame(T,ground,take.alone(S,W,t,join(*D)),mid=places.actors(S,W,t,p,c),un=un); clean(S)
    S.post.update(vig=.45,vcol=mix((.16,.06,.06),(.10,.12,.24)),bloom=.55,paper=.35,sat=1.06,contrast=1.07,expo=1.12)
