"""The second open hand (8.625 to 14.5 s): on the tower top the giant offers its palm, and the Fool measures it.
The giant is drawn like the rest of the scene (ink3d, smooth 24), the Fool and his tower are paper on 8 poses a second."""
from kit import *
from kit.motion import dangle
from kit.puppet import mat
import numpy as np, math, skia
from ink3d import *
from gods import pose,spire,ledge,town,STONE,TEAL,RUST,GOLD,DARK,BLACK,BONE,EYE
from clock import CUT0,CUT1,step
FOC=1500.; TS=.62; FX,FY=-410.,270.                          # tower scale, floor centre on the screen
FH=480.                                                       # height of the Fool in this shot
# ---- the hand: a building one could walk on. fingers along -y, palm to -z, thumb on +x; unit = width of the palm
L3=.40                                                        # the last joint of the index: long, it carries the nail he measures
FIN=[(.385,(.46,.33,L3),.235),(.125,(.52,.37,.31),.240),(-.135,(.48,.34,.30),.235),(-.385,(.38,.27,.26),.215)]     # x, three lengths, width: index to little finger
K0=8
def plate(m,pts,z0,z1,mat,size=.5):
    """a flat slab with any convex outline (counter-clockwise), its face towards +z: the back of the finger"""
    p=np.asarray(pts,float); q=np.roll(p,-1,0); n=len(p); c=p.mean(0); P=np.stack([np.repeat(c[None],n,0),q,p],1).reshape(-1,2); P=np.concatenate([P,np.full((len(P),1),z1)],1); m._emit(P,np.repeat([[0,0,1.]],len(P),0),np.zeros((len(P),2)),-1,m.rng.random(),mat,size,np.ones(len(P)))
    a=np.c_[p,np.full(n,z0)]; b=np.c_[p,np.full(n,z1)]; e=np.c_[q,np.full(n,z0)]; f=np.c_[q,np.full(n,z1)]; d=q-p; N=np.c_[d[:,1],-d[:,0],np.zeros(n)]; N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); W=np.stack([a,b,f,a,f,e],1).reshape(-1,3); m._emit(W,np.repeat(N,6,0),np.zeros((len(W),2)),-1,m.rng.random(),mat,size,np.ones(len(W)))
def nailform(w,y0,y1,round_,n=22):
    """outline of a finger's end: straight sides, a round tip at y0 (the free end), base at y1 with soft corners"""
    a=np.linspace(math.pi,2*math.pi,n); h=w/2; return np.concatenate([np.c_[h*np.cos(a),y0+round_+round_*np.sin(a)],[(h,y1-h*.22),(h*.84,y1),(-h*.84,y1),(-h,y1-h*.22)]])
def ridges(m,w,y0,y1,rnd_,z,n=13,th=.0011):
    """the nail is engraved: fine lines along it, closer together towards the sides, so that it looks round"""
    r=np.random.default_rng(8); h=w/2
    for i in range(n):
        x=h*.95*math.sin((i+.5)/n*math.pi-math.pi/2); e=y0+rnd_-math.sqrt(max(0.,1-(x/h)**2))*rnd_+.006; side=abs(x)/h; f=y1-.008
        cuts=[(0.,.10+.10*r.random()+.25*side),(.55-.25*side+.08*r.random(),1.)] if side<.8 else [(0.,1.)]          # the middle stays free of lines: there he will draw
        for a,b in cuts:
            ys=np.linspace(e+(f-e)*a,e+(f-e)*b,9); k=th*(.7+1.3*side)*np.sin(np.linspace(.35,math.pi-.35,9))
            for j in range(8): m._emit(np.array([(x-k[j],ys[j],z+.0006),(x+k[j],ys[j],z+.0006),(x+k[j+1],ys[j+1],z+.0006),(x-k[j],ys[j],z+.0006),(x+k[j+1],ys[j+1],z+.0006),(x-k[j+1],ys[j+1],z+.0006)]),np.repeat([[0,0,1.]],6,0),np.zeros((6,2)),-1,.5,PEN,.004,np.ones(6))
RY,RR,RQ=-.348,.037,2.5                                       # where on the nail he draws, how small, and where he begins (radians)
def ringmodel(at,part,bone=K0+3,yc=RY,r=RR,z=None,th=.0044,q0=RQ,turn=1.):
    """the circle he draws: a strip of gold leaf on red bole, laid on the nail, as solid as the nail itself. part: how much of the way round (0..1)"""
    m=Model(at,5); z=NTOP if z is None else z; m.push(np.eye(4),bone); g=np.random.default_rng(3); k=th/.0044
    a_=np.linspace(0,2*math.pi,13); m._emit(np.stack([np.array([(0,yc,z+.001),(.0045*k*math.cos(a),yc+.0045*k*math.sin(a),z+.001),(.0045*k*math.cos(b),yc+.0045*k*math.sin(b),z+.001)]) for a,b in zip(a_,a_[1:])]).reshape(-1,3),np.repeat([[0,0,1.]],36,0),np.zeros((36,2)),-1,.3,PEN,.01,np.ones(36))          # the prick of the standing point
    if part>0:
        n=max(3,int(120*part)); q=q0+turn*np.linspace(0,2*math.pi*part,n+1)
        for w,h0,h1,mt,e in((th*1.65,0.,.0022,BOLE,.21),(th,.0022,.0060,LEAF,.77)):
            wb=w*(1+.05*np.sin(q*3+1.)+.03*np.sin(q*7)); ri,ro=r-wb,r+wb; P=lambda R_,i,h:(R_[i]*math.cos(q[i]),yc+R_[i]*math.sin(q[i]),z+h)
            for i in range(n):
                c,s_=math.cos(q[i]),math.sin(q[i]); t=g.normal(size=2)*.0
                for A,B,C_,D_,N in((P(ri,i,h1),P(ro,i,h1),P(ro,i+1,h1),P(ri,i+1,h1),(t[0],t[1],1.)),(P(ro,i,h0),P(ro,i+1,h0),P(ro,i+1,h1),P(ro,i,h1),(c,s_,.0)),(P(ri,i,h0),P(ri,i+1,h0),P(ri,i+1,h1),P(ri,i,h1),(-c,-s_,.0))):
                    m._emit(np.array([A,B,C_,A,C_,D_]),np.repeat([N],6,0).astype(float),np.zeros((6,2)),-1,e,mt,.05,np.ones(6))
        for i in range(n):          # the pen goes over the gold: short strokes on the side away from the light
            if (i%4)<3 and math.sin(q[i])<.75:
                k_=th*(.42 if i%2 else .30); a,b=q[i],q[i]+.010; r0,r1=r+th*.95-k_*2,r+th*.95; m._emit(np.array([(R_*math.cos(e_),yc+R_*math.sin(e_),z+.0064) for R_,e_ in((r0,a),(r1,a),(r1,b),(r0,a),(r1,b),(r0,b))]),np.repeat([[0,0,1.]],6,0),np.zeros((6,2)),-1,.5,PEN,.004,np.ones(6))
    return m
def hand(at,mat=TEAL,mat2=RUST):
    m=Model(at,21); m.mat=mat; r=m.rng; P=1.20
    m.push(np.eye(4),K0)
    m.box(0,-P,.02,1.04,P,.30,top=.80,tex=('panel','frieze'),mat=mat); m.box(0,-P-.02,0,1.07,.10,.40,tex=('frieze','frieze'),mat=mat2)
    for i,(w,z) in enumerate([(.86,-.150),(.70,-.185)]): m.box(0,-.62-w*.42,z,w,w*.84,.04,top=.96,tex=None,mat=[GOLD,mat][i])                 # two steps up to the carved round in the middle
    m.disc(0,-.62,-.215,.27,'disc',mat=GOLD,n=56,depth=.02)
    for a in range(12): q=a*math.pi/6; m.box(.335*math.sin(q),-.62+.335*math.cos(q)-.02,-.225,.035,.04,.035,tex=None,mat=mat2)
    m.box(.36,-.98,-.16,.24,.60,.12,top=.8,tex=('mason','mason'),mat=mat); m.box(-.40,-.98,-.15,.16,.72,.09,top=.8,tex=('mason','mason'),mat=mat)           # ball of the thumb, heel of the hand
    for i in range(9): m.box(-.47+.94*i/8,-1.17,-.20,.055,.075,.075,tex=None,mat=GOLD if i%2 else mat2)                                              # a low wall below the fingers
    m.box(0,-.04,0,.94,.16,.48,tex=('frieze','frieze'),mat=GOLD); m.box(0,.12,0,.86,.10,.44,tex=None,mat=mat2)
    for i in range(6): spire(m,-.40+.16*i,.03,-.24,.07,.20+.10*r.random(),mat=[mat2,mat][i%2],n=1,tex=None) if False else None
    m.box(0,.20,0,.80,3.6,.52,top=1.35,tex=('pil','pil'),mat=mat); 
    for i in range(4): m.box(0,.55+.8*i,0,.92+.07*i,.10,.62+.05*i,tex=None,mat=GOLD); m.box(0,.66+.8*i,0,.88+.07*i,.24,.58+.05*i,tex=('frieze','frieze'),mat=mat2)
    m.pop()
    def seg(b,L,w,k,last=False):
        """one joint of a finger: course of stone, pad on the palm side, gold band"""
        m.push(np.eye(4),b); m.box(0,-L,0,w*(.93 if last else .97),L,w*.90,top=1.05,tex=('pil','pil'),mat=mat); m.box(0,-.015,0,w*1.13,.050,w*1.06,tex=None,mat=GOLD); m.box(0,-.075,0,w*1.05,.04,w*.98,tex=None,mat=mat2)
        if not last: m.box(0,-L*.86,-w*.47,w*.74,L*.66,w*.12,top=.95,tex=('panel','frieze'),mat=[mat2,mat][k%2])
        else:
            if k==2:                                                                                                                                 # the finger he measures: a round tip, a long nail with its pale moon
                plate(m,nailform(w*.95,-L-w*.27,-L*.80,w*.52),-w*.45,w*.45,mat); plate(m,nailform(w*.90,-L-w*.17,-L*.05,w*.48),w*.44,w*.44+.035,mat2); plate(m,nailform(w*.73,-L-w*.06,-L*.13,w*.42),w*.44+.03,w*.44+.075,HORN); ridges(m,w*.73,-L-w*.06,-L*.13,w*.42,w*.44+.075)
                a_=np.linspace(math.pi,2*math.pi,18); plate(m,np.c_[w*.27*np.cos(a_),-L*.15+w*.27*np.sin(a_)],w*.44+.07,w*.44+.079,MOON)
            else: m.box(0,-L-w*.16,0,w*.70,w*.16,w*.66,top=1.32,tex=None,mat=mat); m.box(0,-L-w*.25,0,w*.40,w*.10,w*.40,top=1.7,tex=None,mat=mat); m.box(0,-L-w*.10,w*.46,w*.62,L*.62,.05,tex=None,mat=GOLD)
            m.disc(0,-L*.52,-w*.475,w*.40,'disc',mat=GOLD,n=40,depth=.012)                                                                            # its fingerprint is a knot by Durer
        m.pop()
    for i,(x,Ls,w) in enumerate(FIN):
        for j in range(3): seg(K0+1+3*i+j,Ls[j],w*(1-.05*j),i+j,j==2)
    w=FIN[0][2]*.90; m.push(np.eye(4),K0+3); m.box(0,-.035,w*.47,w*.94,.05,.10,tex=None,mat=mat2)                                               # the fold of stone where the nail begins
    m.pop()
    seg(K0+13,.46,.27,0); seg(K0+14,.40,.25,1,True)
    return m
HORN,LEAF,BOLE,PEN,MOON=6,7,8,11,12                                    # horn of the nail, gold leaf, the red ground under it, the pen
NTOP=.44*FIN[0][2]*.9+.075                                    # the upper face of the nail
def scratch(at,ya,rad,bone=K0+3,z=NTOP+.004,th=.0042):
    """the arc the Compass draws on the nail: so far it reaches, and no further"""
    m=Model(at,5); m.push(np.eye(4),bone); a=np.radians(np.linspace(-27,27,15)); p=np.c_[rad*np.sin(a),ya+rad*np.cos(a)]; w=th*np.maximum(.25,np.cos(np.linspace(-1.35,1.35,15)))
    for i in range(14):
        d=p[i+1]-p[i]; q=np.array([-d[1],d[0]])/np.hypot(*d); Q=[p[i]-q*w[i],p[i+1]-q*w[i+1],p[i+1]+q*w[i+1],p[i]+q*w[i]]; P=np.array([(*Q[j],z) for j in(0,1,2,0,2,3)]); m._emit(P,np.repeat([[0,0,1.]],6,0),np.zeros((6,2)),-1,.5,DARK,.5,np.ones(6))
    return m
def widenail(at):
    """the same nail on the pointing finger of the wide shots (bone 20 of the Looker), and the two scratches the Fool left on it"""
    m=Model(at,6); m.push(np.eye(4),20); w=.235*1.35; L=.60*1.35; plate(m,nailform(w*.82,-L-w*.08,-L*.34,w*.42),.09,.172,RUST); plate(m,nailform(w*.67,-L,-L*.38,w*.36),.16,.192,HORN); ridges(m,w*.67,-L,-L*.38,w*.36,.192,11,.0017); a=np.linspace(math.pi,2*math.pi,18); plate(m,np.c_[w*.25*np.cos(a),-L*.395+w*.25*np.sin(a)],.19,.197,MOON)
    return m,ringmodel(at,1.,20,-L+.105,.062,.192,.0082)
def handpose(W,curl,thumb,fan=1.):
    """W: wrist matrix. curl: for each finger the bend of the three joints in degrees"""
    B=np.tile(np.eye(4),(48,1,1)); B[K0]=W
    for i,(x,Ls,w) in enumerate(FIN):
        a=curl[i]; M=W@T(x,-1.17,-.01)@Rz((x*26+2)*fan)@Rx(a[0]); B[K0+1+3*i]=M; M=M@T(0,-Ls[0],0)@Rx(a[1]); B[K0+2+3*i]=M; B[K0+3+3*i]=M@T(0,-Ls[1],0)@Rx(a[2])
    M=W@T(.44,-.34,-.06)@Rz(thumb[0])@Rx(thumb[1]); B[K0+13]=M; B[K0+14]=M@T(0,-.46,0)@Rx(thumb[2]); return B
def setup(S):
    d=S.pp; d['tw']=S.tex('assets/cut/s14/tower_dial.png'); d['div']=[S.tex('assets/cut/s14/divider/'+n+'.png') for n in('legA','legB','joint')]
def models(S,at,U): S.d['hand']=U(hand(at)); S.d['_up']=(at,U); a_,b_=widenail(at); S.d['nailw']=[U(a_),U(b_)]; S.d['ring']=[U(ringmodel(at,i/6)) for i in range(7)]
# ---- times
A0=CUT0; ARR=A0+1.5; TURN=11.36                              # the hand has arrived; it turns over and offers one finger to be measured
def scr(cam,p): x,y,_=cam.proj(p); return x,y
CA,CB,OH=(4,1166),(766,1150),(194,663)                       # the two points of his Compass, the tip of his open hand (pixels of the parts)
Z=8.; HS=2.45; HBIG=5.2; TIPY=131.                                                # distance and size of the hand
def giant(S,cam,t,ks,sm,headto):
    d=S.d; u=t-A0
    # ---- the hand
    come=sm(t,A0-.5,ARR+.1); one=sm(t,TURN,TURN+.62)                                       # one: he sees the Compass, turns his hand over and holds out a single finger
    beck=math.sin(math.pi*min(1,max(0,(t-10.25)/.75)))**2                                 # once, softly: come
    tipx,tipy=ks(t,[(A0-.5,(620,430)),(ARR+.1,(-190,-4)),(TURN,(-190,-4)),(TURN+.62,(-196,TIPY)),(13.95,(-196,TIPY)),(15.4,(800,560))]); tipx+=6*math.sin(t*1.1)*(1-one); tipy+=5*math.sin(t*.9+1)*(1-one)
    roll=float(ks(t,[(A0-.5,-75.),(ARR-.1,0.),(TURN,0.),(TURN+.62,176.),(13.95,176.),(15.2,215.)])); dr=uni(np.array([-1.,.23+.05*(1-come)-.13*one,-.12+.06*one])); hs=HS+HBIG*one; n=uni(np.array([.12,.62,-.78]))
    R=aim_(dr,n)@Ry(roll)
    base=np.array([[2,7,4],[13,22,16],[17,26,20],[24,32,24]],float); half=np.array([[20,24,18],[34,40,26],[44,50,32],[52,56,38]],float)
    point=np.array([[1,3,2],[76,92,60],[80,94,62],[84,96,64]],float); c=base*come+half*(1-come); c=c+(point-c)*one; c=c+beck*np.array([[4,12,12],[12,24,20],[14,28,22],[16,28,22]]); th=np.array([34.,12.,14.])*(1-one)+np.array([6.,58.,46.])*one
    B=handpose(R@Sc(hs),c,th); tip=(B[K0+3]@np.array([0,-L3-.05,-.05*(1-one),1.]))[:3]; W=cam.unproj(tipx,tipy,Z)-tip; B=T(*W)@B
    d['h']=B
    # ---- the face above
    sigh=float(ks(t,[(13.7,0.),(14.05,.55),(14.65,-1.)]))
    s=2.45; root=np.array([5.0+.12*math.sin(t*.4),-12.9+.35*math.sin(t*.55)+.62*sigh,22.5]); RT=T(*root)@Ry(8)@Sc(s); tilt=float(ks(t,[(A0+.6,-10.5),(A0+1.9,-8.),(13.7,-8.),(14.5,-9.5)])); chest=T(0,-3.4,0)@Rx(-10)
    fw=uni(np.array([-.36,-.13,-1.])); H=headto(RT,chest,fw,tilt)
    lid=float(keys(t,[(0,.10),(9.55,.10),(9.68,1.),(9.76,1.),(9.95,.12),(12.52,.12),(12.66,.55),(12.84,.06),(13.4,.06),(13.5,0.),(13.72,0.),(13.86,.34),(14.0,1.),(14.24,1.),(14.45,.50),(21,.50)])); hope=float(ks(t,[(9.7,0.),(10.5,1.),(13.6,1.),(14.0,0.)])); sad=float(ks(t,[(13.65,0.),(14.2,1.)]))
    lk=np.array(ks(t,[(9.,(-.10,-.05)),(9.6,(-.15,-.08)),(11.6,(-.15,-.08)),(12.0,(-.12,-.14)),(12.75,(-.12,-.14)),(13.0,(-.15,-.15)),(13.25,(-.10,-.17)),(13.5,(-.12,-.15)),(13.6,(-.12,-.15)),(14.4,(-.06,-.14))]))
    d['g']=pose(RT,chest=chest,headM=T(0,3.4,0)@H,lid=lid,brow=(5*hope+13*sad,-5*hope-13*sad),browup=.10*hope+.05*sad,look=tuple(lk),wheel=0.,arms=[dict(to=(-6,-3,2),pole=(-1,-.5,0)),dict(to=(6,-3,2),pole=(1,-.5,0))])
    d['sigh']=sigh; d['nail']=[(B[K0+3]@np.array([0,q_,NTOP,1.]))[:3] for q_ in(-L3-.012,-L3*.15)]; d['pad']=[B[K0+3]@np.array([.30*.215*math.cos(a)*1.55,-.30*.52+.30*.215*math.sin(a)*1.55,-.235*.9*.475-.012,1.]) for a in np.linspace(0,2*math.pi,49)]
    return B
def uni(v): v=np.asarray(v,float); return v/max(np.linalg.norm(v),1e-9)
def aim_(d,n):
    y=-uni(d); z=-uni(n); x=uni(np.cross(y,z)); z=np.cross(x,y); m=np.eye(4); m[:3,0],m[:3,1],m[:3,2]=x,y,z; return m
# clouds of this shot: x,y,z (world), width, picture, flip, tone, id, shade
def ks_(t,K): (a,x),(b,y)=K; u=min(1.,max(0.,(t-a)/(b-a))); return x+(y-x)*u*u*(3-2*u)
BACK=[(-9.8,-5.6,23.,13.,2,1,3,.13,.10),(-3.4,-5.6,18.,8.,0,-1,3,.31,.08),(9.5,-6.5,17.,11.,1,1,0,.43,.0),(2.8,-7.0,16.5,10.,4,1,3,.52,.05)]
FRONT=[(-3.7,-2.95,7.2,3.6,3,1,1,.21,-.05),(-1.5,-3.05,7.0,3.2,5,-1,3,.63,.02),(1.0,-3.25,6.9,3.0,1,1,0,.72,.0),(3.4,-3.30,6.8,3.2,0,-1,2,.83,.02),(-5.0,-2.6,7.3,2.6,4,-1,2,.91,.0)]
def draw(S,t,SKY,PAL,CPAL,ks,sm,headto):
    d=S.d; I=d['I']; k=1.+.05*sm(t,CUT0-1.5,CUT1+1.); cam=Cam((0,0,0),foc=FOC*k); q=S.pp; p=step(t)
    global ROT; u0=p-step(CUT0); ROT=[r for u_,r in TILT if u_<=u0+1e-6][-1]
    S.shader(SKY,dict(T=t*1.,sr=.86,ecl=0.,warm=.25,calm=0.,off=(-.80,.17)))
    giant(S,cam,t,ks,sm,headto)
    cl=np.array(BACK,'f4'); cl[:,0]+=np.array([.10,-.12,-.10,.12])*(t-11)-.55*sm(t,13.95,14.8); hz=(17.,60.,.34,.10)
    kw=dict(light=(-.62,.55,-.56),sun=(-40,8,300),hazec=((1.,.70,.32),(.95,.50,.22)),low=(-15,-28,.5),lowc=(1.,.74,.40),lw=.85,ink=(.150,.072,.048),cut=1.)
    I.nocast=set(); I.draw(cam,[(d['look'],d['g'])],PAL,cl=cl,cpal=CPAL,bounds=((5.,-1.,22.),14.),haze=hz,**kw)
    # ---- paper: the tower
    S.camera(0,0,0,k); S.light=(-1.6,-2.); lum=(1.06,.98,.86); shake=0.
    if 9.35<=p<9.75: shake=(1 if int(round(p*8))%2 else -1)*.5
    S.sprite(q['tw'],FX,FY,scale=TS,anchor=(.5,267/2148),rot=ROT+shake,tint=lum,sat=.95,shadow=.45,shadow_off=(-10,8),shadow_blur=22,rim=.25)
    # ---- the hand in front of the wall, then the Fool in front of the hand
    fc=np.array(FRONT,'f4'); fc[:,0]+=np.array([.05,-.05,.06,-.05,.04])*(t-11)-.30*sm(t,13.95,14.8)
    lim=lambda u:min(CUT1-1e-4,max(CUT0,u)); H=lambda u:(giant(S,cam,lim(u),ks,sm,headto),d['h'])[1]; a_,b_=H(t-1/96),H(t+1/96); v=max(np.hypot(*np.subtract(cam.proj((a_[q_]@np.array([0,-.3,0,1.]))[:3])[:2],cam.proj((b_[q_]@np.array([0,-.3,0,1.]))[:3])[:2])) for q_ in(K0,K0+3,K0+9,K0+14)); n=min(10,1+int(v/2.4))
    def nail(u):
        '''the two ends of the gold nail, in paper units, at one moment of this shot'''
        v=lim(CUT0+u); H(v); k_=1.+.05*sm(v,CUT0-1.5,CUT1+1.); c_=Cam((0,0,0),foc=FOC*k_); return [np.array(scr(c_,x))/k_ for x in d['nail']]
    def spot(u,q=None):
        """the middle of his little circle, or a point on it, in paper units"""
        v=lim(CUT0+u); hb=H(v); k_=1.+.05*sm(v,CUT0-1.5,CUT1+1.); c_=Cam((0,0,0),foc=FOC*k_); return np.array(scr(c_,(hb[K0+3]@np.array([0 if q is None else RR*math.cos(q),RY+(0 if q is None else RR*math.sin(q)),NTOP,1.]))[:3]))/k_
    ur=p-step(CUT0); ms=[d['ring'][min(6,int(round((ur-PLANT)*8)))]] if ur>=PLANT-1e-6 else []
    for i in range(n): hb=H(t+((i+.5)/n-.5)/48); I.draw(cam,[(d['hand'],hb)]+[(m_,hb) for m_ in ms],PAL,acc=(i,n),cl=fc,cpal=CPAL,bounds=((2.2,-.6,8.),5.),haze=(0,1,0,0),**{**kw,'low':(-1e9,-1e9,0),'lw':.95,'amb':.29,'kkey':.47})
    q['nail']=nail; q['spot']=spot; S.camera(0,0,0,k); fool(S,q,t,p,lum); rubble(S,q,u0,lum); H(t)
    S.post.update(bloom=.30,paper=.55,sat=.95,contrast=.97,lift=(.045,.030,.017),vig=.34,grain=.018,sharpen=.10)
# ---- the Compass that will not open wide enough: (film pose, opening in degrees, where the first point stands, slope of the finger, how far down the leg he holds it)
LEG=2670*.4415*FH/3130; ROT=9.                            # length of a leg on the screen; how crooked his floor is (draw sets it for every pose)
TILT=[(0.,13.),(.125,13.6),(.25,18.),(.375,16.4),(.5,17.2),(.625,16.4),(.75,17.),(.875,15.),(1.,12.6),(1.125,10.6),(1.25,9.4),(1.375,9.),(5.375,9.),(5.625,9.8)]          # the third jerk; then it rocks back and holds, for now
TRY={3.375:(24,.52),3.5:(50,.60),3.625:(74,.68)}              # HE MEASURES: opening, how far down the leg he holds it. As wide as it goes: a third of the nail
PLANT=4.125                                                   # HE DRAWS: the point is planted, then the other leg walks round in six poses
def legs(k,nail):
    """joint, and the two points, for one pose of the measuring: the first point stays on the near end of the nail, the second looks for the far end"""
    op,g=TRY[k]; n0,n1=nail; h=math.radians(op/2); s=2*LEG*math.sin(h); u=uni(n1-n0); v=np.array([u[1],-u[0]]); A=n0+u*16; J=A+u*s/2+v*LEG*math.cos(h); return J,A,A+u*s,J+(A-J)*g
def swing(u,spot):
    """joint, standing point, walking point and the place of his fist, while he draws"""
    n=int(round((u-PLANT)*8)); C=spot(u); M=spot(u,RQ+2*math.pi*n/6); J=C*.72+M*.28+np.array([0,-LEG*.95]); return J,C,M,J+(C-J)*.42
def floor_(x): return FY+36*TS+(x-FX)*math.tan(math.radians(ROT))
def drawing(u): return PLANT<=u<5.
def trying(u): return 3.375<=u<3.875 or drawing(u)
def snapped(u): return 3.875<=u<PLANT or 5.<=u<5.25
def leg_sprite(S,img,J,tip,pv,tp,**k):
    """one leg: from the joint to its point, a third broader than the scan, so that it still reads from afar"""
    s=FH/3130; v=np.subtract(tp,pv).astype(float); l=math.hypot(tip[0]-J[0],tip[1]-J[1]); sx=s*1.30; sy=math.sqrt(max(1.,l*l-(v[0]*sx)**2))/abs(v[1])          # as long as it looks from here: its point stands exactly where it should
    a=math.degrees(math.atan2(tip[1]-J[1],tip[0]-J[0])-math.atan2(v[1]*sy,v[0]*sx)); S.sprite_m(img,mat(J[0],J[1],a,sx,sy,pv[0],pv[1]),**k)
def divider(S,J,A,B,lum,back=False):
    K=.4415; fx=dict(tint=(.74*lum[0],.65*lum[1],.55*lum[2]),contrast=1.15,shadow=.8,shadow_off=(-4,8),shadow_blur=6,rim=.5); a,b,c=S.pp['div']
    L_=[(b,J,B,(78*K,-52*K),(943*K,2454*K)),(a,J,A,(871*K,52*K),(8*K,2579*K))]
    if back: L_=[(a,J,B,(871*K,52*K),(8*K,2579*K)),(b,J,A,(78*K,-52*K),(943*K,2454*K))]          # the walking leg is on the other side
    if B[1]>A[1]: L_=[l_ for l_ in L_ if l_[2] is not B]+[l_ for l_ in L_ if l_[2] is B]          # what is nearer to us is in front
    for l_ in L_: leg_sprite(S,*l_,**fx)
    s=FH/3130*1.15; S.sprite_m(c,mat(J[0],J[1],0,s,s,144*K,129*K),**fx)
# ---- the Fool, pose by pose (native angles: he faces left; 'f' 1 = turned to the hand with his open hand towards it, 0 = turned so that the Compass is towards it)
def P_(x,f,face,swap=None,dy=0,**po): return dict(x=x,f=f,face=face,swap=swap or {},dy=dy,po=po)
CLUTCH=dict(torso=14,head=-5,crest=-22,armL=30,foreLo=136,armR=50,foreR=50,h_compass=20,legL=100,shinL=-138,legR=62,shinR=-134)     # behind the Compass, held up like a fence
SLIDE=dict(torso=20,head=10,crest=34,armL=132,foreLo=30,armR=-108,foreR=-30,h_compass=10,legL=42,shinL=-8,legR=22,shinR=-6,tasL=26,tasR=30)
HOLD=dict(torso=-50,head=-6,crest=-30,armL=52,foreLo=8,armR=-52,foreR=-34,h_compass=10,legL=88,shinL=-118,legR=30,shinR=-104)
KEY=[(0.000,P_(-318,1,'shock',{'eyes':'wide'},root=8,**SLIDE)),                                                                               # THE TOWER IS FALLING: he slides down the crooked floor
     (0.125,P_(-240,1,'shock',{'eyes':'wide'},root=8,**{**SLIDE,'armL':112,'armR':-124,'crest':20,'legL':50})),
     (0.250,P_(-176,1,'shock',{'eyes':'wide'},root=4,**{**HOLD,'torso':-34,'head':16,'crest':-60,'armL':70,'armR':-100,'legL':64,'shinL':-84,'legR':6,'shinR':-50})),                                # against the wall: a stone breaks off
     (0.375,P_(-180,1,'shock',{'eyes':'down'},**HOLD)),                                                                                        # he looks down
     (0.500,P_(-180,1,'shock',{'eyes':'down'},**{**HOLD,'crest':-38})),
     (0.750,P_(-186,1,'shock',{'eyes':'wide'},**{**HOLD,'torso':-20,'head':8,'crest':-10,'armL':40})),                                          # something comes: he looks up
     (0.875,P_(-250,1,'shock',{'eyes':'wide'},torso=8,head=8,crest=10,armL=96,foreLo=40,armR=-60,foreR=-36,h_compass=10,legL=34,shinL=-30,legR=-34,shinR=6)),   # up the slope again, backwards
     (1.000,P_(-340,1,'shock',torso=12,head=12,crest=22,armL=80,foreLo=60,armR=-50,foreR=-36,h_compass=20,legL=10,shinL=-10,legR=-26,shinR=16)),
     (1.125,P_(-420,1,'shock',torso=8,head=12,crest=18,armL=70,foreLo=70,armR=-38,foreR=-30,h_compass=20,legL=26,shinL=-20,legR=-14,shinR=8)),
     (1.250,P_(-500,1,'wonder',torso=5,head=7,crest=10,armL=44,foreLo=62,armR=-32,foreR=-24,h_compass=16,legL=6,legR=-10,shinR=6)),                 # it only waits
     (1.500,P_(-505,1,'curious',torso=0,head=-4,crest=4,armL=26,foreLo=40,armR=-22,foreR=-18,h_compass=12,legL=6,legR=-8,shinR=4)),
     (1.875,P_(-488,1,'curious',torso=-5,head=4,crest=-4,armL=20,foreLo=34,armR=-20,foreR=-16,h_compass=12,legL=12,shinL=-8,legR=-12,shinR=4)),       # a step
     (2.125,P_(-440,1,'wonder',torso=-8,head=6,crest=-8,armL=48,foreLo=34,armR=-18,foreR=-14,h_compass=12,legL=18,shinL=-10,legR=-18,shinR=6)),
     (2.375,P_(-418,1,'happy',torso=-11,head=8,crest=-12,armL=66,foreLo=22,armR=-10,foreR=-12,h_compass=8,legL=22,shinL=-12,legR=-22,shinR=8)),      # his open hand, almost there
     (2.750,P_(-422,1,'curious',{'eyes':'right'},torso=-7,head=-2,crest=-4,armL=54,foreLo=34,armR=-56,foreR=-46,h_compass=44,legL=20,shinL=-12,legR=-20,shinR=8)),   # but the other hand holds the Compass
     (3.125,P_(-372,0,'curious',torso=3,head=3,crest=6,armR=-96,foreR=-22,h_compass=96,armL=22,foreL=14,legL=14,legR=-18,shinR=10)),        # he turns: the Compass goes where the hand was going
     (3.250,P_(-304,0,'concentrate',torso=6,head=7,crest=-8,armR=-90,foreR=-14,h_compass=90,armL=2,foreL=24,legL=26,shinL=-14,legR=-28,shinR=16)),             # one long step to the finger
     (3.375,P_(-238,0,'concentrate',hips=5,torso=3,head=6,crest=10,armL=-14,foreL=30,legL=12,legR=-26,shinR=12)),                             # HE MEASURES: one point on the near end of the nail, the other looks for the far end
     (3.500,P_(-234,0,'concentrate',hips=8,torso=4,head=6,crest=4,armL=10,foreL=34,legL=10,legR=-28,shinR=12)),
     (3.625,P_(-230,0,'worry',{'eyes':'wide'},hips=11,torso=5,head=6,crest=-14,armL=52,foreL=-30,legL=8,legR=-32,shinR=14)),                          # as wide as it goes: a third of the nail. Held
     (3.875,P_(-300,0,'shock',{'eyes':'wide'},torso=-7,head=-8,crest=30,armR=-112,foreR=-34,armL=40,foreL=-24,legL=10,legR=-16,shinR=10)),      # it slips and snaps shut
     (4.000,P_(-296,0,'smug',torso=-3,head=-2,crest=8,armR=-104,foreR=-44,armL=28,foreL=-40,legL=10,legR=-16,shinR=10)),                   # then a small one, to his own measure
     (4.125,P_(-200,0,'concentrate',hips=8,torso=4,head=6,crest=2,armL=30,foreL=-30,legL=10,legR=-26,shinR=10)),                       # HE DRAWS: the point is planted
     (4.250,P_(-200,0,'concentrate',{'mouth':'tongue'},hips=6,torso=3,head=8,crest=-6,armL=44,foreL=-44,legL=12,legR=-24,shinR=10)),               # and the other leg walks round, six poses, the gold comes out under it
     (4.375,P_(-200,0,'concentrate',{'mouth':'tongue'},hips=10,torso=5,head=8,crest=-14,armL=60,foreL=-56,legL=8,legR=-28,shinR=12)),
     (4.500,P_(-200,0,'concentrate',{'mouth':'tongue'},hips=13,torso=6,head=5,crest=-22,armL=78,foreL=-60,legL=5,legR=-31,shinR=14)),
     (4.625,P_(-200,0,'concentrate',{'mouth':'tongue'},hips=14,torso=6,head=2,crest=-14,armL=92,foreL=-50,legL=4,legR=-34,shinR=16)),
     (4.750,P_(-200,0,'curious',hips=10,torso=5,head=4,crest=4,armL=80,foreL=-40,legL=8,legR=-29,shinR=12)),
     (4.875,P_(-200,0,'happy',hips=6,torso=3,head=6,crest=18,armL=112,foreL=-24,legL=12,legR=-24,shinR=10)),                               # IT IS CLOSED: his circle, a coin on that nail
     (5.000,P_(-262,0,'shock',{'eyes':'up'},torso=-5,head=-8,crest=30,armR=-128,foreR=-20,armL=70,foreL=-30,legL=54,shinL=-62,legR=30,shinR=-66)),      # it snaps shut; he sees how big the nail is, and ducks to jump
     (5.125,P_(-412,1,'shock',{'eyes':'up'},dy=-44,torso=8,head=10,crest=34,armL=96,foreLo=60,armR=-30,foreR=-20,h_compass=-30,legL=46,shinL=-60,legR=-22,shinR=-30)),   # in the air, backwards
     (5.250,P_(-545,1,'worry',**CLUTCH)),                                                                                                                       # small, behind his Compass
     (5.500,P_(-549,1,'worry',{'eyes':'closed'},**{**CLUTCH,'head':-13,'torso':17,'tasL':34,'tasR':30,'earL':14,'earR':16,'crest':-34})),       # the giant sighs, and he feels it
     (5.750,P_(-549,1,'sad',**{**CLUTCH,'head':-9,'torso':15,'tasL':14,'tasR':12}))]
_FIT={}
def fist(F,M): return F.point(M,'foreR',*F.parts['handR']['at'])
def fit(F,po,x,g):
    """bend his arm until the fist is at g, his feet stay where they are: the hand must really hold the Compass"""
    def err(a,b):
        M=F.solve(x,floor_(x),FH,{**po,'armR':a,'foreR':b},False,0,1.,0.,3,0.); lo=max(F.point(M,s,150,1185)[1] for s in('shinL','shinR')); fx,fy=fist(F,M); return math.hypot(fx-g[0],fy+floor_(x)-lo-g[1])+.02*abs(b+25)
    best=min(((err(a,b),a,b) for a in range(-170,-20,10) for b in range(-110,31,10))); st=5.
    while st>.3:
        q=min(((err(best[1]+i*st,best[2]+j*st),best[1]+i*st,best[2]+j*st) for i in(-1,0,1) for j in(-1,0,1))); best,st=(q,st) if q[0]<best[0]-1e-6 else (best,st/2)
    return best
def rubble(S,d,u,lum):
    """stones that break off the wall where he hits it"""
    for i,(t0,x,y,vx,vy,w) in enumerate([(.25,-58,296,170,-360,92),(.25,-30,336,250,-240,62),(.375,-112,318,60,-320,54),(.625,-84,330,130,-220,50)]):
        v=u-t0
        if v<-1e-6 or v>.9: continue
        S.sprite(d['stone'][i%3],x+vx*v,y+vy*v+1250*v*v,w=w,rot=v*(300 if i%2 else -230)+50*i,tint=lum,sat=.95,shadow=.5,shadow_off=(-5,7),shadow_blur=8,rim=.3)
def fool(S,d,t,p,lum):
    u=p-step(CUT0); key=[k for k in KEY if k[0]<=u+1e-6][-1]; K=key[1]; n=int(round(p*8)); po=dict(K['po']); w=.6*math.sin(n*1.7); trem=1. if 5.1<=u or u<1. or 3.625<=u<3.875 else 0.; F=d['fool']; f=bool(K['f']); T_=key[0] if trying(u) else None; x=K['x']
    po=add(po,dict(head=w+trem*(1.6 if n%2 else -1.6),torso=.5*w*(T_ is None)),{k:v for k,v in dangle(p,.55 if not trem else .9).items() if not (u>=5.4 and k in('tasL','tasR'))}); show=('crown',)+(('openL',) if f else ())
    if not (trying(u) or snapped(u)): show+=('compass',); po['h_compass']=(po['h_compass'],0,0,1.3,1.3)
    if not f: h=po['head']; h=h if isinstance(h,tuple) else (h,0,0); po['head']=(h[0],h[1],h[2],-1,1)                  # body turned, face still towards the hand
    if T_ is not None:
        J,A,B,g=swing(T_,d['spot']) if drawing(u) else legs(T_,d['nail'](T_))
        if T_ not in _FIT: _FIT[T_]=fit(F,{k:v for k,v in po.items() if not k.startswith(('tas','ear','crest'))},x,g); print('fist',T_,[round(float(v),1) for v in _FIT[T_]],'joint',J.round(),'points',A.round(),B.round())
        _,po['armR'],po['foreR']=_FIT[T_]
        if 3.6<T_<3.9: B=B+np.array([2.5 if n%2 else -2.5,0])
    y=floor_(x); H=FH; M=F.solve(x,y,H,po,f,0,1.,.5,3,t); lo=max(F.point(M,s,150,1185)[1] for s in('shinL','shinR'))                # stand on the lower foot, whatever the knees do
    y+=floor_(x)-lo+K['dy']; M=F.solve(x,y,H,po,f,0,1.,.5,3,t)
    if snapped(u): g=np.array(fist(F,M)); e=np.array([.45,-.89]); q=np.array([.89,.45]); J=g-e*LEG*.14; A,B=J+e*LEG-q*9,J+e*LEG+q*9          # shut
    foot=[F.point(M,s,150,1150) for s in('shinL','shinR')]; mx=(foot[0][0]+foot[1][0])/2; ww=abs(foot[0][0]-foot[1][0])/2+34
    S.draw2d(lambda c:c.drawOval(skia.Rect.MakeXYWH(mx-ww-14,floor_(x)-11,2*ww,20),skia.Paint(Color=skia.Color(40,14,12,150),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,6))),key=('blob',round(mx),round(ww),round(x)))
    un=dict(t=t,flip=f,seed=3,tint=tuple(.80*v for v in lum),shadow=0,rim=0,jitter=.5); tq=po.get('torso',0); tq=tq if isinstance(tq,(int,float)) else tq[0]
    F.draw(x,y,H,pose={**po,'torso':(tq*.45,0,58)},hide=[n_ for n_ in F.parts if n_!='torso'],**un)          # the shirt goes on under the belt: no gap at the waist when he bends
    F.draw(x,y,H,t=t,pose=po,face=K['face'],swap=K['swap'],show=show,flip=f,seed=3,tint=lum,parts_fx={'h_compass':dict(tint=(.80*lum[0],.72*lum[1],.62*lum[2]))},shadow=.14,shadow_off=(-4,5),shadow_blur=7,rim=.42,jitter=.5)
    if trying(u) or snapped(u):
        divider(S,J,A,B,lum,trying(u) and B[0]<A[0]); F.draw(x,y,H,t=t,pose=po,flip=f,seed=3,tint=lum,shadow=.25,shadow_off=(-2,3),shadow_blur=4,rim=.42,jitter=.5,hide=[n_ for n_ in F.parts if n_!='handR'])     # and his fist closes round the leg.                                                                                           # held in front of him: it must read against the dark finger
