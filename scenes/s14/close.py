"""The giant hand of the near shots as a model (a building one could walk on), and the long nail of the wide shots. The shots themselves are in palm.py. (The version with the finger, the nail and the ring: out/versions/critique1_before/scenes/s14/close.py)"""
from kit import *
from kit.motion import dangle
from kit.puppet import mat
import numpy as np, math, skia
from ink3d import *
from gods import pose,spire,ledge,town,STONE,TEAL,RUST,GOLD,DARK,BLACK,BONE,EYE
FOC=1500.
# ---- the hand: a building one could walk on. fingers along -y, palm to -z, thumb on +x; unit = width of the palm
L3=.31                                                        # the last joint of the index: long, it carries the nail he measures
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
def hand(at,mat=TEAL,mat2=RUST,nail=False):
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
            if k==2 and nail:                                                                                                                                 # the finger he measures: a round tip, a long nail with its pale moon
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
def models(S,at,U): S.d['hand']=U(hand(at)); S.d['_up']=(at,U); a_,b_=widenail(at); S.d['nailw']=[U(a_)]
def uni(v): v=np.asarray(v,float); return v/max(np.linalg.norm(v),1e-9)
def aim_(d,n):
    """the matrix of a hand whose fingers run along d and whose palm looks along n"""
    y=-uni(d); z=-uni(n); x=uni(np.cross(y,z)); z=np.cross(x,y); m=np.eye(4); m[:3,0],m[:3,1],m[:3,2]=x,y,z; return m
