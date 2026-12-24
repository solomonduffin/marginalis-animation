"""s14 The builders of the impossible. See NOTES.md."""
from kit import *
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, math, atlas as A
from ink3d import *; from gods import *
from paper import paper,psetup,pcam,tower_at,TOUCH,UP
from clock import tau,near,lens,fly,CUT0,CUT1
import close,palm
from kit import tear as TR
import clock
DUR=clock.DUR
B=1500.                                                    # focal length in 1080p pixels when the camera is at rest
def hx(*h): return [tuple(int(x[i:i+2],16)/255 for i in(0,2,4)) for x in h]
PAL=[hx('1a1420','5a2a22','b8562a','eca04a','ffe2a0'),hx('0d1a22','173f47','2f7a78','e0a24e','ffe6ab'),hx('220f14','6a1f18','b23a1c','ee7f30','ffd27c'),hx('2a1512','7a3d1a','cf8a2c','f7c654','fff0bc'),hx('0c0d14','1c2028','3a3436','8a5a38','d89a54')]+[hx('1c1622','5e3428','c48650','efc27c','fff0cc')]+[hx('4a2c20','96683e','d2a56c','e6c48e','eed09c'),hx('4a1e08','9a5a14','cf8a1a','eeae22','f4bd34'),hx('2a0a08','6a180e','98261a','b02f1c','b8341e')]+[hx('fff0c0','fff0c0','fff4d0','fff0c0','fff0c0'),hx(*['0c0810']*5),hx(*['5a3322']*5),hx(*['e6d3a4']*5)]
CPAL=[hx('ffe9b4','f9bd62','dd7a30','4a2a20'),hx('f6a94c','d9672a','9c3420','43201a'),hx('9fc0a8','4c8f8a','1f5558','32291f'),hx('ffeec4','ffd48a','ee9e48','5a3426')]
PALW=[*PAL]; PALW[1]=hx('0d1a22','173f47','2f7a78','6fa394','ffe6ab')                 # the wide views: lit blue-green stone stays blue-green, so that the giant is the same one as in the near shots
BROWN=(.150,.072,.048)                                     # the ink of this print: dark brown, not black
FADE=dict(paper=.55,sat=.95,contrast=.97,lift=(.045,.030,.017))        # old paper: the same grain as the painted scenes, colours a little faded
SKY=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sky.glsl')).read()
sm=lambda t,a,b:(lambda u:u*u*u*(u*(u*6-15)+10))(min(1.,max(0.,(t-a)/(b-a))))        # the slow ease of heavy things
def ks(t,K):
    """smooth keys: [(time,value),..] eased with a heavy S between neighbours"""
    if t<=K[0][0]: return np.asarray(K[0][1],float)
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b: return np.asarray(x,float)+(np.asarray(y,float)-np.asarray(x,float))*sm(t,a,b)
    return np.asarray(K[-1][1],float)
CL=['a','b','c','d','f','g','h','p2','p3']
def cloudbank():
    """rows of clouds, far to near: x,y,z, width, layer, flip, tone, id, shade; plus drift speed"""
    r=np.random.default_rng(14); out=[];dr=[]
    for z,y,w,n,span,tone,v in [(520,-150,190,15,1100,3,.6),(380,-104,130,15,820,3,-.5),(270,-73,92,15,600,0,.45),(190,-53,66,15,430,0,-.4),(135,-40,46,15,310,1,.35),(100,-31,33,15,230,0,-.3),(74,-25.5,25,14,170,2,.25),(52,-19.5,18,14,122,0,-.2),(36,-14.6,12.5,13,86,1,.15),(25,-10.9,8.6,13,60,0,-.1)]:
        for i in range(n):
            k=int(r.integers(0,7)); s=w*(.75+.6*r.random()); out.append((((i+.5)/n-.5)*span+r.normal()*span/n*.35,y+r.normal()*w*.07+abs((i+.5)/n-.5)*w*.55,z+r.random()*z*.05,s,k,1 if r.random()<.5 else -1,tone if r.random()<.8 else (tone+1)%4,r.random(),r.normal()*.06)); dr.append(v*(z/60)**.6*(.7+.6*r.random()))
    # banks high in the sky, long and flat
    for x,y,z,w,k,f,tone in [(-150,92,430,120,2,1,2),(-95,70,470,90,3,1,1),(170,98,440,130,4,-1,2),(235,60,480,110,2,-1,1),(-260,40,450,120,5,1,1),(90,120,500,100,3,1,2)]: out.append((x,y,z,w,k,f,tone,r.random(),0)); dr.append(.8)
    return np.array(out,'f4'),np.array(dr,'f4')
def smile(at):
    """three stones at each corner of the mouth, one higher than the other"""
    m=Model(at,9); m.push(np.eye(4),47)
    for e in(-1,1):
        for x,y,w in((.335,.500,.115),(.425,.560,.110),(.495,.640,.090)): m.box(e*x,y,-.70,w,.105,.26,tex=None,mat=RUST); m.box(e*x,y-.035,-.69,w*1.04,.036,.25,tex=None,mat=BLACK)
    m.pop(); return m
def setup(S):
    psetup(S); palm.setup(S)
    at=A.atlas(); I=Ink(S,at,sm=4096); d=S.d=dict(I=I); d['cl'],d['dr']=cloudbank(); I.clouds([f'assets/cut/s14/cl_{n}.png' for n in CL]); U=I.upload
    d['lift']=U(god(at,'tower',2,mat=BONE,mat2=RUST)); d['look']=U(god(at,'fan',1,mat=TEAL,mat2=RUST)); d['seat']=U(god(at,'wheel',4,mat=RUST,mat2=TEAL,arms=4)); d['horn']=U(god(at,'horns',3,mat=TEAL,mat2=STONE))
    d['smile']=U(smile(at)); d['blk']=[U(block(at,6,4,5,s)) for s in(3,8)]; d['hang']=[U(hang(at,3,20,s)) for s in(4,9,15)]; d['ball']=U(ball(at)); d['walk']=[U(walkers(at,300,s)) for s in(5,11,17)]; close.models(S,at,U); d['beam']=[U(beam(at,1000,5.,3,n=100,mat=STONE,mat2=RUST)),U(beam(at,1000,5.,6,n=100,mat=TEAL,mat2=STONE))]

def camera(t):
    rt=t; t=tau(t); lean=float(ks(t,[(8.7,0.),(11.,1.),(14.9,1.),(17.,0.)])); b=clock.back(clock.FILM[0]) if rt<CUT1 else 1.; foc=B*(1.+.5*(1-sm(1.,.7,4.8))*(1-b)+(.05 if rt<CUT1 else .22)*lean); z=17.*(1-sm(1.,.5,5.2))*(1-b)-.10*t; x=y=0.          # the first picture is exactly the old one
    if rt<CUT1: return Window((x,y,z),foc,*lens(rt))          # version 3: gods and paper grow together
    return Window((x,y,z),foc,1.,0.,0.)
class Window(Cam):
    """a lens looked at through a window: zoom k, centre (cx,cy) in paper units"""
    def __init__(s,eye,foc,k,cx,cy): Cam.__init__(s,eye,foc=foc*k); s.k,s.cx,s.cy=k,cx,cy; s.base=foc
    def vp(s,n=2.,f=4000.): P=Cam.vp(s,n,f); O=np.eye(4); O[0,3]=-s.cx*s.k/960; O[1,3]=s.cy*s.k/540; return O@P
    def proj(s,p): x,y,q=Cam.proj(s,p); return x-s.cx*s.k,y-s.cy*s.k,q
    def unproj(s,x,y,z): return Cam.unproj(s,x+s.cx*s.k,y+s.cy*s.k,z)
SHUT=1/48.                                                 # half-open shutter for the giants: they are smooth, and a page this dense would flicker without it
def speed(a,b):
    """how far the picture moves between two moments, in pixels: every joint, and a point beyond it"""
    m=0.
    for (k,A),(_,C) in zip(a['W'],b['W']):
        if any(k is w for w in a['walk']): continue
        for o in((0,0,0,1.),(0,5.,0,1.),(3.,0,0,1.)):
            P=(A@np.array(o))[:,:3]-a['cam'].eye; Q=(C@np.array(o))[:,:3]-b['cam'].eye; ok=(P[:,2]>4)&(Q[:,2]>4)
            if not ok.any(): continue
            u=P[ok,:2]/P[ok,2:]*a['cam'].foc; v=Q[ok,:2]/Q[ok,2:]*b['cam'].foc; ok=(np.abs(u)<(1150,700)).all(1)
            if ok.any(): m=max(m,float(np.linalg.norm(u[ok]-v[ok],axis=1).max()))
    return m
def draw(S,s):
    clock.FILM[0]=s
    if clock.W0-1e-6<=s<clock.W1-1e-6: palm.draw(S,s,SKY,PAL,CPAL)
    else: draw_old(S,clock.old(s))
def draw_old(S,t):
    d=S.d; I=d['I']; cam=camera(t); foc=cam.foc; ecl=eclipse(t)
    S.shader(SKY,dict(T=t,sr=200*foc/B/540,ecl=ecl,warm=float(ks(tau(t),[(1.,1.),(4.,0.)])),calm=0.,off=(-cam.cx*cam.k/540,cam.cy*cam.k/540)))
    op=1. if t<CUT1 else gone(t); tr=1. if t<CUT1 else 1-ss(t,19.0,20.4)
    if tr>.999: S.camera(0,0,0,1.); TR.small(S,*HOLE,t,amb=(.86,.70,.58))
    elif tr>0:
        S.camera(0,0,0,1.)
        with S.group(opacity=tr): TR.small(S,*HOLE,t,amb=(.80,.74,.72))
    side=(lambda u:min(u,CUT0-1e-4)) if t<CUT0 else (lambda u:max(u,CUT1))                        # the shutter never looks across a cut
    sh_=SHUT*(.45 if t>16.4 else 1.)                                                  # when it leaves, the giant is nearly as sharp as the paper in front of it
    n=min(10,1+int(speed(world(S,side(t-sh_/2)),world(S,side(t+sh_/2)))/2.2)); d['n']=n; I.nocast={id(x) for x in d['beam']}
    for k in range(n): g=world(S,side(t+((k+.5)/n-.5)*sh_)); I.draw(g['cam'],g['W'],PALW,cpal=CPAL,acc=(k,n),**g['kw'])
    if ecl>0:          # it rises BEHIND the near clouds, the dust and the meadow, like any moon
        moon(S,t,ecl); g=world(S,t); kw=dict(g['kw']); c=kw['cl']; kw['cl']=c[(c[:,2]<60)&(np.abs(c[:,7]-.44)>1e-3)]; I.draw(g['cam'],[],PALW,cpal=CPAL,**kw)
    h_=lambda:houses(S,I,t,ecl); op=1. if t<CUT1 else 1-ss(t,19.2,20.35)          # its greens stay strong in the grey, so it goes a little earlier
    if op>.999: paper(S,t,h_)
    elif op>0:
        with S.group(opacity=op): paper(S,t,h_)          # the meadow fades with everything else; it is not pulled away
    if t>=CUT1: dust(S,I,t,ecl)
    else: thud(S,I,t)
    old=1.-ecl; S.post.update(bloom=.30,paper=.30+.25*old,sat=1.-.05*old,contrast=1.-.03*old,lift=tuple(x*old for x in FADE['lift']),vig=.30,grain=.018,sharpen=.10)
HOLE=(-128.,-338.,50.)                                     # the tear is in this sky, too: above the sun, small
def houses(S,I,t,ecl):
    """the two houses between which the piece of tower sticks. It pushes them apart; after the fall they still lean"""
    s=clock.FILM[0]; z,cx,cy=pcam(t); k=math.floor((s-clock.LUR)*8+1e-6); a=1. if t>=CUT1 else 0. if k<0 else [1.7,.7,1.15,1.][min(k,3)]; cam=Cam((0,0,0),foc=B); it=[]
    for i,(b,x,y,ry,rz,w) in enumerate([(0,-196-196,296,20,5,48.),(1,-196+206,304,-16,-6,46.)]):
        e=-1 if i==0 else 1; q=cam.unproj((x+e*26*a-cx)*z,(y+4*a-cy)*z,12.); it.append((S.d['blk'][b],[T(*q)@Ry(ry)@Rz(rz*a)@Sc(w*z/B*12.)]))
    c=cam.unproj((-196-cx)*z,(330-cy)*z,12.); I.draw(cam,it,PALW,light=(-.62,.55,-.56),sun=(0,0,2500),bounds=(tuple(c),4.2*z),haze=(0,1,0,0),lw=.85,ink=BROWN,cut=1.-ecl,ecl=ecl,ea=(.22,.31,.38),eb=(.74,.78,.77))
def thud(S,I,t):
    """dust where it lands: a ring of small woodcut clouds jumps up on both sides and sinks again"""
    u=clock.FILM[0]-clock.LUR
    if not 0<=u<1.1: return
    z,cx,cy=pcam(t); cam=Cam((0,0,0),foc=B); g=(1-(1-min(1.,u/.3))**2)*(1-.75*ss(u,.45,1.05)); L=[]
    for i,(x,y,w,k,f) in enumerate([(-150,300,190,1,1),(140,306,180,3,-1),(-250,330,170,5,-1),(236,336,160,1,-1),(-10,352,200,3,1)]):
        w=w*g; q=cam.unproj((TX_+x*(.55+.45*min(1.,u/.35))-cx)*z,(y+22-w*.16-cy)*z,11.5); L.append((q[0],q[1],11.5+.01*i,w*z/B*11.5,k,f,0,.21+.13*i,.12))
    I.draw(cam,[],PALW,cl=np.array(L,'f4'),cpal=CPAL,shadow=False,haze=(0,1,0,0),lw=.85,ink=BROWN,cut=1.)
TX_=-196.
def eclipse(t):
    """the pale ball rises in front of the sun; as it covers it, the light and all colours go"""
    return ss(t,18.75,20.6)
ss=lambda t,a,b:(lambda u:u*u*(3-2*u))(min(1.,max(0.,(t-a)/(b-a))))
def gone(t):
    """how much of the world is still there at the end"""
    return 1-ss(t,19.75,20.85)
def world(S,t):
    """everything that is built, at one moment: camera, models with their joints, clouds, light"""
    d=S.d; I=d['I']; cam=camera(t); ecl=eclipse(t); rt=t; t=tau(t)          # rt: seconds of the film, t: the old timing
    W=[]; add=lambda k,M:W.append((k,np.asarray(M)))
    Mx=lambda x,y,z,s=1.,ry=0.,rz=0.,rx=0.:T(x,y,z)@Ry(ry)@Rz(rz)@Rx(rx)@Sc(s)
    # the great roads: all of them run to the sun, each with its own idea of down
    add(d['beam'][0],[Mx(-10.5,-8.6,13)]); add(d['beam'][1],[Mx(15.5,14.6,15,1.,0,180)]); add(d['beam'][0],[Mx(-33,9,40,1.2,0,-90)])
    for k,(M,v) in enumerate([(Mx(-10.5,-8.6,13),1.),(Mx(15.5,14.6,15,1.,0,180),.85),(Mx(-33,9,40,1.2,0,-90),.9)]): add(d['walk'][k],[M@T(0,.02,(rt*v)%26.)])          # pilgrims on every road, each on its own floor
    # far gods, flat with distance
    add(d['seat'],pose(Mx(0,-41-46*(1-sm(t,1.4,5.6)),260,5.2),headM=Rx(3+4*math.sin(t*.25)),wheel=t*2.,arms=[dict(to=(e*(7.4-.3*q),(6.6 if q==0 else 1.2)+.5*math.sin(t*.3+q),-2.5),pole=(e,-.6,.1),hand=(e*.2,1,-.1),palm=(0,.3,-1),curl=(8,10)) for q in(0,1) for e in(-1,1)]))
    add(d['horn'],pose(Mx(-212,-100,430,11.5,-18+3*math.sin(t*.12)),arms=[dict(to=(-4.5,5.5+.6*math.sin(t*.2),-4),pole=(-1,-.5,0)),dict(to=(5,8+.8*math.sin(t*.2+1),-3),pole=(1,-.4,0),hand=(0,1,0))])); add(d['blk'][1],[Mx(-150,18+4*math.sin(t*.2+1),395,9.,20)])
    add(d['horn'],pose(Mx(88,-62,420,8.6,14+3*math.sin(t*.1)),headM=Ry(10)@Rx(-3),arms=[dict(to=(-5.,2.2+.25*math.sin(t*.35+2.4),-4),pole=(-1,-.6,0),hand=(-1,.05,-.3),palm=(0,1,0),curl=(8,8),index=(4,6)),dict(to=(6.2,8.+.5*math.sin(t*.24),-3),pole=(1,-.4,0),hand=(.2,1,0),palm=(0,0,-1))]))
    add(d['lift'],pose(Mx(215,-118,450,12.,-26),arms=[dict(to=(-5,6+.7*math.sin(t*.22),-4),pole=(-1,-.5,0),hand=(0,1,0)),dict(to=(5,3,-4),pole=(1,-.5,0))]))
    # towers growing downward from the sky, course by course
    for i,(x,y,z,s,k,q) in enumerate([(-27,19,74,1.7,0,1.),(-16.5,27,120,2.1,1,2.),(33,31,132,2.3,2,.5),(9,41,185,2.7,0,1.7),(-58,40,200,3.2,2,2.6),(70,52,240,3.6,1,.2)]):
        g=(t+q)/2.2; g=math.floor(g)+sm(g%1.,.0,.75); add(d['hang'][k],[Mx(x,y-g*.42*s,z,s,20*i)])
    # the Lifter sets a town on nothing
    up=sm(t,1.2,4.9); st=sm(t,4.9,5.9); off=sm(t,11.,13.)          # the town stands before his tower gives way; the great hands stay on it, still
    bx,by,bz=-11.3+2.6*st,-7+14.6*up+1.0*st-.7*sm(t,5.6,6.2),47.; add(d['blk'][0],[Mx(bx,by,bz,1.55,14-6*st)])
    LR=Mx(-27.,-14.3+1.0*up-.5*off,61,2.35,-14); hx1=lambda dx,dy,dz:np.array([bx+dx,by+dy,bz+dz]); rest=[(-37.,-20.,50.),(-19.,-20.,46.)]; HA=[]; tw=tower_w(cam,rt)
    for e in(-1,1): p=hx1(e*4.9-.4,-8.2,1.2); p=p+(np.array(rest[0 if e<0 else 1])-p)*off; HA.append(dict(space='world',to=p,pole=(e,-.7,-.1),hand=(0.,1-1.6*off,-.35-.4*off),palm=(-e*.2,.5,-1),curl=(12+20*off,14),thumb=(30,5) if e>0 else (-58,32)))
    LC=Rx(-4-6*sm(t,1.2,2.2)*(1-up))@Ry(-3); hp=np.array([-27.,1.5,60.]); f=uni(uni(np.array([bx,by,bz])-hp)*(1-off)+uni(tw-hp)*off*.55+np.array([-.05,-.02,-.75])*(.55+.45*off))
    add(d['lift'],pose(LR,chest=LC,headM=headto(LR,LC,f,-3*off),lid=.18 if rt<CUT1 else .55,look=(.09*(1-off)+.10*sm(t,11.2,11.6),.05*(1-off)-.10*sm(t,11.2,11.6)),arms=HA))
    for x,y,z,s,k,q in [(5.2,16.5+15*(1-sm(t,0.,5.)),88,1.25,1,1.),(12.5,-3-9*(1-sm(t,.4,5.6)),104,1.2,0,2.4)]: add(d['blk'][k],[Mx(x,y+.5*math.sin(t*.35+q),z,s,20*q+t*.6)])
    look(S,d,cam,rt,add)
    j=sm(t,8.8,11.)*(1-sm(t,14.9,17.)); c=d['cl'].copy(); c[:,0]+=d['dr']*(t-8); sw=sm(t,9.2,11.4)*(1-sm(t,15.4,17.8)); asp=I.casp if hasattr(I,'casp') else np.ones((16,2))
    # the cloud deck swells up as the giant leans through it, and gives the small tower a quiet ground
    ex=[(x+.12*(t-12),top-.55*j-w*asp[k][1]/asp[k][0]*.5-9.5*(1-sw),z,w,k,f,tone,id_,sh) for x,top,z,w,k,f,tone,id_,sh in SWELL]; c=np.concatenate([c,np.array(ex,'f4')]) if sw>.001 else c
    # one calm bank of cloud behind the Fool's tower, always: he must be found at once
    cz=21.; k_=2; q_=cam.eye; w_,bx_,top=.01,0.,-60.          # it stands there after the fall too: the same place, and the tower is missing
    if 1: f_=fly(rt); base=Cam(cam.eye,foc=cam.base); dep=cz-cam.eye[2]; w_=790.*f_*dep/cam.base; at_=lambda x,y:((x-clock.A0[0])*f_+clock.A0[0],(y-clock.A0[1])*f_+clock.A0[1]); q_=base.unproj(*at_(-150.,-190.),dep); bx_=q_[0]; top=q_[1]          # it belongs to the paper world and shrinks into its place with it
    c=np.concatenate([c,np.array([(bx_,top-w_*asp[k_][1]/asp[k_][0]*.5,cz,w_,k_,-1,3,.44,-.22)],'f4')])
    ec2=sm(rt,18.7,20.5); hz=(30.-3*j,520.-430*j,.93,0.) if ec2<=0 else (30.*(1-ec2)-1,520.-500*ec2,.93+.07*ec2,0.)
    bounds=(tuple(np.array((0,3,58.))+(np.array((4,-1,24.))-np.array((0,3,58.)))*j),46.-29.*j)
    return dict(cam=cam,W=W,walk=d['walk'],kw=dict(cl=c,light=(-.62,.55,-.56),sun=(0,0,2500),bounds=bounds,haze=hz,hazec=((1.,.70,.32),(.86,.36,.14)),low=(-9,-24,.55-.38*j),lowc=(1.,.74,.40),lw=.82,ink=BROWN,cut=1.-ecl,ecl=ecl,ea=(.22,.31,.38),eb=(.74,.78,.77),opacity=1. if rt<CUT1 else gone(rt)))
def uni(v): v=np.asarray(v,float); return v/max(np.linalg.norm(v),1e-9)
def headto(root,chest,f,roll=0.):
    """local head matrix that makes the mask face the world direction f, whatever the body does"""
    f=uni(f); R=(Ry(math.degrees(math.atan2(-f[0],-f[2])))@Rx(math.degrees(math.asin(f[1])))@Rz(roll))[:3,:3]; C=(root@chest)[:3,:3]; C=C/np.linalg.norm(C[:,0]); m=np.eye(4); m[:3,:3]=C.T@R; return m
def tower_w(cam,t,z=12.): x,y=tower_at(t); return cam.unproj(x,y,z)
# x, top, z, width, picture, flip, tone, id, shade
SWELL=[(-5.2,-1.2,23.5,11.5,2,1,1,.11,-.05),(3.2,-3.1,22.,9.,0,1,0,.23,.02),(10.5,-2.6,24.,11.,5,-1,3,.37,0.),(-12.5,-2.6,22.,10.,3,1,2,.53,.02),(-1.,-4.2,20.5,8.,4,-1,3,.61,.02),(7.,-4.4,20.,9.,1,1,2,.71,.0)]
def look(S,d,cam,rt,add):
    """The Looker. Hangs a sphere in the sky, notices something, leans down, looks, straightens it, leaves."""
    t=tau(rt); j=sm(t,8.75,11.25)*(1-sm(t,15.1,17.4)); mix=lambda a,b,k:np.asarray(a,float)+(np.asarray(b,float)-np.asarray(a,float))*k
    ball_=np.array([10.5,12.6-2.1*(sm(t,-.6,4.6)-sm(1.,-.6,4.6))+.25*math.sin(t*.5),52.]); add(d['ball'],[T(*ball_)@Ry(t*7)@Sc(.82)])
    x,y,z=mix((24.5,-13.5,58),(6.9,-12.1,36.5),j); root=T(x,y,z)@Ry(float(mix(16,10,j)))@Sc(2.45)
    tilt=float(ks(t,[(11.6,0.),(12.5,-9.)])) if rt<CUT1 else float(ks(rt,[(UP+.05,-9.),(UP+.35,-4.),(16.08,-4.),(16.36,8.),(16.62,8.),(17.2,2.)]))          # after the shove it looks at the ring on its nail, and puts its head on one side
    tw_=sm(t,11.2,13.05)*(1-sm(t,14.3,16.)); chest=Ry(20*tw_)@Rx(-39*j-3-3*tw_)@Rz(-3*j); hp=(root@chest@np.array([0,7.,0,1.]))[:3]; tw=tower_w(cam,rt); front=np.array([-.25,-.02,-1.])
    f0=uni(uni(ball_-hp)*.55+front*.6); f1=uni(uni(tw-hp)*.75+front*.35); f=uni(mix(f0,f1,sm(t,8.35,9.5)*(1-.8*sm(t,15.3,17.)))); f=f if rt<CUT1 else uni([-.34,-.27,-1.])          # after the fall it looks down to the place where the tower stood
    hd=headto(root,chest,f,tilt)
    lid=float(keys(t,[(0,.30),(8.5,.30),(8.8,0.),(11.65,0.),(11.8,1.),(11.92,1.),(12.15,.12),(14.35,.12),(14.5,1.),(14.62,1.),(14.85,.2),(21,.3)])); 
    if rt>=CUT1: lid=float(keys(rt,[(14.5,.50),(14.72,.50),(14.84,.0),(15.6,.0),(15.8,.22),(16.02,.22),(16.10,1.),(16.18,1.),(16.32,.44),(16.7,.44),(16.95,.2),(21,.3)]))          # tired from the sigh; wide awake when the tower gives way; one blink at the ring, and a small smile
    br=float(ks(t,[(8.5,0),(9.,.12),(11.9,.10),(12.5,.0),(14.6,.0),(15.,.12)])); fr=float(ks(t,[(11.9,0),(12.5,1),(14.6,1),(15.,0)]))
    if rt>=CUT1: lid,tilt=.58,-7.          # and mourns
    lk=mix((-.08,.05),(-.07,-.10),sm(t,8.2,8.6)); lk=lk if rt<CUT1 else np.array((-.13,-.14)); tx,ty=tower_at(rt)                                              # screen place of the tower's right side
    ox,oy=(900.,330.) if rt<CUT1 else (float(ks(rt,[(14.2,660.),(TOUCH,0.),(UP+.10,0.),(UP+.48,190.),(16.5,196.),(17.9,900.)])),float(ks(rt,[(14.2,90.),(TOUCH,0.),(UP+.10,0.),(UP+.48,-46.),(16.5,-50.),(17.9,480.)])))
    tip=cam.unproj(tx+ox,ty+oy,9.6)          # it travels in, touches, shoves; lifts the ring before the giant's eyes; goes
    # the left arm is down before the push begins: nothing else swings while we go to the tower
    reach=sm(t,8.7,11.2)*(1-sm(t,15.02,16.8)); away=1.; hold=ball_+np.array([7.0+1.6*sm(t,2.1,3.3),-1.2+.5*sm(t,2.1,3.3),-1.5]); low0=mix((14.5,-21.,54.),(-2.,-19.,26.),j); work=np.array([34.,-20.,50.])
    dirn=uni([-1.,.07,.16]); Lh=(1.15+1.20)*1.35*2.45; wr=tip-dirn*Lh-np.array([0,.36*1.35*2.45,0]); to=mix(work,wr,reach)
    A_=[dict(space='world',to=mix(hold,low0,away),pole=mix((-.9,-.2,-.5),(-1,-.2,.2),away),hand=mix((-1.,.45,-.1),(-.2,-1,-.3),away),palm=mix((-.3,-.2,1.),(0,0,1.),away),curl=tuple(mix((14,16),(20,25),away)),thumb=(35,10)),
        dict(space='world',to=mix(work,wr,reach),pole=mix((1,-.3,.1),(1.,.1,.2),reach),hand=mix((0,-1,-.1),dirn@root[:3,:3]/2.45,reach),palm=mix((-.3,0,1.),np.array([0,-.25,1.])@root[:3,:3]/2.45,reach),curl=tuple(mix((28,30),(72,78),reach)),index=tuple(mix((16,20),(6,9),reach)),thumb=tuple(mix((30,20),(-58,32),reach)))]
    kw=dict(chest=chest,headM=hd,lid=lid,brow=(-9*fr,9*fr*.2) if rt<CUT1 else (15,-15),browup=br,look=tuple(lk),wheel=0.); P=pose(root,arms=A_,**kw)
    if reach>.02:                                                                      # put the real fingertip where it belongs
        for _ in range(4): A_[1]['to']=A_[1]['to']+(tip-(P[20]@np.array([0,-.87,0,1.]))[:3])*reach*(1-sm(t,15.0,15.7)); P=pose(root,arms=A_,**kw)
    d['tip']=(cam.proj((P[20]@np.array([0,-.87,0,1.]))[:3]),(tx,ty)); add(d['look'],P); d['j']=j
    add(d['nailw'][0],P)                                                                   # its long nail
def dust(S,I,t,ecl):
    '''what is left of the tower: a bank of dust, made of the same woodcut clouds, swells up where it stood and sinks again'''
    z,cx,cy=pcam(t); u=t-CUT1-2.5; cam=Cam((0,0,0),foc=B); r=lambda a,b:sm(t,a,b); L=[]
    for i,(x,y,w,k,f,tone) in enumerate([(-330,474,300,1,1,0),(-60,476,270,3,-1,0),(-455,482,220,0,-1,0),(70,482,220,4,1,0),(-190,484,270,5,1,0)]):
        g=.70+.30*sm(t,17.4,18.6); q=cam.unproj((x-cx)*z,(y-w*g*I.casp[k][1]/I.casp[k][0]*.5-cy)*z,12.); L.append((q[0],q[1],12.+.01*i,w*g*z/B*12.,k,f,tone,.2+.13*i,.12))
    I.draw(cam,[],PAL,cl=np.array(L,'f4'),cpal=CPAL,shadow=False,haze=(0,1,0,0),lw=.85,ink=BROWN,cut=1.-ecl,ecl=ecl,ea=(.22,.31,.38),eb=(.74,.78,.77),opacity=1-ss(t,19.4,20.6))
MOON='''uniform float my,ecl; vec4 image(vec2 p){ p.y-=my; float R=.55556,r=length(p),a=1.5/540.; if(r>R+.02) return vec4(0.); vec3 n=vec3(p/R,sqrt(max(0.,1.-dot(p,p)/R/R))); float l=dot(n,normalize(vec3(-.62,.42,.66)))*.5+.5; vec3 c=mix(vec3(.62,.64,.63),vec3(.93,.90,.82),smoothstep(.30,.36,l)*.5+smoothstep(.52,.56,l)*.5);
 float lat=n.y*.92+n.x*.18; float w=smoothstep(.62,.10,l); float h=abs(fract(asin(clamp(lat,-1.,1.))*46.)-.5)*2.; c*=1.-.42*w*smoothstep(1.-w*.75,1.-w*.75+.22,h)*smoothstep(1.,.96,r/R); c*=1.-.035*step(.5,fbm(p*5.+3.))*smoothstep(.3,.6,l); c=mix(c,vec3(.20,.24,.28),smoothstep(R-3.*a,R-1.2*a,r)*.85); return vec4(c,smoothstep(R+a*.7,R-a*.7,r)); }'''
def moon(S,t,ecl):
    '''it rises and slows down evenly, all the way: 14 px a second are left when it passes the middle of the picture, exactly at the cut to scene 15, which goes on from there'''
    u=max(0.,21.-t); y=14.*u+110.*u*u+90.*max(0.,u-2.6)**2; S.shader(MOON,dict(my=-y/540.,ecl=ecl))
