"""The second open hand (8.625 to 14.5 s): on the tower top the giant offers its palm, and the Fool measures it.
The giant is drawn like the rest of the scene (ink3d, smooth 24), the Fool and his tower are paper on 8 poses a second."""
from kit import *
from kit.motion import dangle
import numpy as np, math, skia
from ink3d import *
from gods import pose,spire,ledge,town,STONE,TEAL,RUST,GOLD,DARK,BLACK,BONE,EYE
from clock import CUT0,CUT1
FOC=1500.; TS=.62; FX,FY=-410.,270.                          # tower scale, floor centre on the screen
FH=480.                                                       # height of the Fool in this shot
# ---- the hand: a building one could walk on. fingers along -y, palm to -z, thumb on +x; unit = width of the palm
FIN=[(.385,(.46,.33,.30),.235),(.125,(.52,.37,.31),.240),(-.135,(.48,.34,.30),.235),(-.385,(.38,.27,.26),.215)]     # x, three lengths, width: index to little finger
K0=8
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
            m.box(0,-L-w*.16,0,w*.70,w*.16,w*.66,top=1.32,tex=None,mat=mat); m.box(0,-L-w*.25,0,w*.40,w*.10,w*.40,top=1.7,tex=None,mat=mat); m.box(0,-L-w*.02,w*.46,w*.62,L*.62,.04,tex=None,mat=GOLD)          # the tip, and the nail on the other side
            m.disc(0,-L*.52,-w*.475,w*.40,'disc',mat=GOLD,n=40,depth=.012)                                                                            # its fingerprint is a knot by Durer
        m.pop()
    for i,(x,Ls,w) in enumerate(FIN):
        for j in range(3): seg(K0+1+3*i+j,Ls[j],w*(1-.05*j),i+j,j==2)
    seg(K0+13,.46,.27,0); seg(K0+14,.40,.25,1,True)
    return m
def handpose(W,curl,thumb,fan=1.):
    """W: wrist matrix. curl: for each finger the bend of the three joints in degrees"""
    B=np.tile(np.eye(4),(48,1,1)); B[K0]=W
    for i,(x,Ls,w) in enumerate(FIN):
        a=curl[i]; M=W@T(x,-1.17,-.01)@Rz((x*26+2)*fan)@Rx(a[0]); B[K0+1+3*i]=M; M=M@T(0,-Ls[0],0)@Rx(a[1]); B[K0+2+3*i]=M; B[K0+3+3*i]=M@T(0,-Ls[1],0)@Rx(a[2])
    M=W@T(.44,-.34,-.06)@Rz(thumb[0])@Rx(thumb[1]); B[K0+13]=M; B[K0+14]=M@T(0,-.46,0)@Rx(thumb[2]); return B
def setup(S):
    d=S.pp; d['tw']=S.tex('assets/cut/s09/tower.png')
def models(S,at,U): S.d['hand']=U(hand(at))
# ---- times
A0=CUT0; ARR=A0+1.5                                         # the hand has arrived
def scr(cam,p): x,y,_=cam.proj(p); return x,y
CA,CB,OH=(4,1166),(766,1150),(194,663)                       # the two points of his Compass, the tip of his open hand (pixels of the parts)
Z=8.; HS=2.45                                                # distance and size of the hand
def giant(S,cam,t,ks,sm,headto):
    d=S.d; u=t-A0
    # ---- the hand
    come=sm(t,A0-.5,ARR+.1); go=sm(t,13.55,15.0); shut=sm(t,13.3,14.3)
    beck=math.sin(math.pi*min(1,max(0,(t-10.25)/.75)))**2                                 # once, softly: come
    tipx,tipy=ks(t,[(A0-.5,(620,430)),(ARR+.1,(-190,-4)),(13.5,(-190,-4)),(15.1,(760,640))]); tipx+=6*math.sin(t*1.1); tipy+=5*math.sin(t*.9+1)
    roll=float(ks(t,[(A0-.5,-75.),(ARR-.1,0.),(13.7,0.),(14.9,-60.)])); dr=uni(np.array([-1.,.23+.05*(1-come),-.12])); n=uni(np.array([.12,.62,-.78]))
    R=aim_(dr,n)@Ry(roll)
    base=np.array([[2,7,4],[13,22,16],[17,26,20],[24,32,24]],float); shutc=np.array([[30,44,30],[42,56,36],[48,60,40],[54,62,44]],float); half=np.array([[20,24,18],[34,40,26],[44,50,32],[52,56,38]],float)
    c=base*come+half*(1-come); c=c+(shutc-c)*shut; c=c+beck*np.array([[4,12,12],[12,24,20],[14,28,22],[16,28,22]]); th=np.array([34.,12.,14.])*(1-shut)+np.array([4.,46.,40.])*shut
    B=handpose(R@Sc(HS),c,th); tip=(B[K0+3]@np.array([0,-.30-.05,-.05,1.]))[:3]; W=cam.unproj(tipx,tipy,Z)-tip; B=T(*W)@B
    d['h']=B
    # ---- the face above
    s=2.45; root=np.array([5.0+.12*math.sin(t*.4),-12.9+.35*math.sin(t*.55),22.5]); RT=T(*root)@Ry(8)@Sc(s); tilt=float(ks(t,[(A0+.6,2.),(A0+1.9,-7.),(12.9,-7.),(14.2,5.)])); chest=T(0,-3.4,0)@Rx(-10)
    fw=uni(np.array([-.36,-.13,-1.])); H=headto(RT,chest,fw,tilt)
    lid=float(keys(t,[(0,.10),(9.55,.10),(9.68,1.),(9.76,1.),(9.95,.12),(13.05,.12),(13.4,.34),(13.62,1.),(13.92,1.),(14.35,.45),(21,.45)])); hope=float(ks(t,[(9.7,0.),(10.5,1.),(13.2,1.),(13.7,0.)])); sad=float(ks(t,[(13.2,0.),(13.9,1.)]))
    lk=np.array(ks(t,[(9.,(-.10,-.05)),(9.6,(-.15,-.08)),(11.9,(-.15,-.08)),(12.3,(-.12,-.13)),(13.3,(-.15,-.08)),(14.3,(-.06,-.14))]))
    d['g']=pose(RT,chest=chest,headM=T(0,3.4,0)@H,lid=lid,brow=(5*hope+13*sad,-5*hope-13*sad),browup=.10*hope+.05*sad,look=tuple(lk),wheel=0.,arms=[dict(to=(-6,-3,2),pole=(-1,-.5,0)),dict(to=(6,-3,2),pole=(1,-.5,0))])
    d['pad']=[B[K0+3]@np.array([.30*.215*math.cos(a)*1.55,-.30*.52+.30*.215*math.sin(a)*1.55,-.235*.9*.475-.012,1.]) for a in np.linspace(0,2*math.pi,49)]
    return B
def uni(v): v=np.asarray(v,float); return v/max(np.linalg.norm(v),1e-9)
def aim_(d,n):
    y=-uni(d); z=-uni(n); x=uni(np.cross(y,z)); z=np.cross(x,y); m=np.eye(4); m[:3,0],m[:3,1],m[:3,2]=x,y,z; return m
# clouds of this shot: x,y,z (world), width, picture, flip, tone, id, shade
BACK=[(-9.8,-5.6,23.,13.,2,1,3,.13,.10),(-3.4,-5.6,18.,8.,0,-1,3,.31,.08),(9.5,-6.5,17.,11.,1,1,0,.43,.0),(2.8,-7.0,16.5,10.,4,1,3,.52,.05)]
FRONT=[(-3.7,-2.95,7.2,3.6,3,1,1,.21,-.05),(-1.5,-3.05,7.0,3.2,5,-1,3,.63,.02),(1.0,-3.25,6.9,3.0,1,1,0,.72,.0),(3.4,-3.30,6.8,3.2,0,-1,2,.83,.02),(-5.0,-2.6,7.3,2.6,4,-1,2,.91,.0)]
def draw(S,t,SKY,PAL,CPAL,ks,sm,headto):
    d=S.d; I=d['I']; k=1.+.05*sm(t,CUT0-1.5,CUT1+1.); cam=Cam((0,0,0),foc=FOC*k); q=S.pp; p=step(t)
    S.shader(SKY,dict(T=t*1.,sr=.86,ecl=0.,warm=.25,calm=0.,off=(-.80,.17)))
    giant(S,cam,t,ks,sm,headto)
    cl=np.array(BACK,'f4'); cl[:,0]+=np.array([.10,-.12,-.10,.12])*(t-11); hz=(17.,60.,.34,.10)
    kw=dict(light=(-.62,.55,-.56),sun=(-40,8,300),hazec=((1.,.70,.32),(.95,.50,.22)),low=(-15,-28,.5),lowc=(1.,.74,.40),lw=1.)
    I.nocast=set(); I.draw(cam,[(d['look'],d['g'])],PAL,cl=cl,cpal=CPAL,bounds=((5.,-1.,22.),14.),haze=hz,**kw)
    # ---- paper: the tower
    S.camera(0,0,0,k); S.light=(-1.6,-2.); lum=(1.06,.98,.86); shake=0.
    if 9.35<=p<9.75: shake=(1 if int(round(p*8))%2 else -1)*.5
    S.sprite(q['tw'],FX,FY,scale=TS,anchor=(.5,267/2148),rot=1.4+shake,tint=lum,sat=.95,shadow=.45,shadow_off=(-10,8),shadow_blur=22,rim=.25)
    # ---- the hand in front of the wall, then the Fool in front of the hand
    fc=np.array(FRONT,'f4'); fc[:,0]+=np.array([.05,-.05,.06,-.05,.04])*(t-11)
    lim=lambda u:min(CUT1-1e-4,max(CUT0,u)); H=lambda u:(giant(S,cam,lim(u),ks,sm,headto),d['h'])[1]; a_,b_=H(t-1/96),H(t+1/96); v=max(np.hypot(*np.subtract(cam.proj((a_[q_]@np.array([0,-.3,0,1.]))[:3])[:2],cam.proj((b_[q_]@np.array([0,-.3,0,1.]))[:3])[:2])) for q_ in(K0,K0+3,K0+9,K0+14)); n=min(10,1+int(v/2.4))
    for i in range(n): I.draw(cam,[(d['hand'],H(t+((i+.5)/n-.5)/48))],PAL,acc=(i,n),cl=fc,cpal=CPAL,bounds=((2.2,-.6,8.),5.),haze=(0,1,0,0),**{**kw,'low':(-1e9,-1e9,0),'lw':1.15})
    H(t); ring(S,cam,t); fool(S,q,t,p,lum)
    S.post.update(bloom=.30,paper=.30,vig=.34,grain=.018,sharpen=.10)
def ring(S,cam,t):
    """he puts a circle round it: the thin gold ring, drawn on the fingertip while the Compass swings"""
    u=min(1.,max(0.,(step(t)-12.25)/.75)); o=1-min(1.,max(0.,(t-13.7)/.5))
    if u<=0 or o<=0: return
    P=[scr(cam,x[:3]) for x in S.d['pad']]; n=max(2,int(len(P)*u)); S.camera(0,0,0,1.)
    def f(c):
        b=skia.PathBuilder() if hasattr(skia,'PathBuilder') else skia.Path(); b.moveTo(*P[0]); [b.lineTo(*x) for x in P[1:n]]; pa=b.detach() if hasattr(b,'detach') else b
        c.drawPath(pa,skia.Paint(Color=skia.Color(255,196,64),Style=skia.Paint.kStroke_Style,StrokeWidth=4,AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap))
    S.draw2d(f,emit=.55,opacity=o)
# ---- the Fool, pose by pose (native angles: he faces left; 'f' 1 = turned to the hand with his open hand towards it, 0 = turned so that the Compass is towards it)
def P_(x,f,face,swap=None,dy=0,**po): return dict(x=x,f=f,face=face,swap=swap or {},dy=dy,po=po)
CLUTCH=dict(torso=14,head=-5,crest=-22,armL=30,foreLo=136,armR=50,foreR=50,h_compass=20,legL=100,shinL=-138,legR=62,shinR=-134)     # behind the Compass, held up like a fence
KEY=[(0.000,P_(-520,1,'shock',torso=7,head=12,crest=18,armL=70,foreLo=70,armR=-38,foreR=-30,h_compass=20,legL=8,legR=-14,shinR=8)),              # it comes: he leans away, hand up
     (0.625,P_(-535,1,'shock',torso=11,head=15,crest=26,armL=86,foreLo=80,armR=-50,foreR=-36,h_compass=20,legL=12,shinL=-10,legR=-20,shinR=16)),
     (1.125,P_(-522,1,'wonder',torso=5,head=7,crest=10,armL=44,foreLo=62,armR=-32,foreR=-24,h_compass=16,legL=6,legR=-10,shinR=6)),                 # it only waits
     (1.500,P_(-505,1,'curious',torso=0,head=-4,crest=4,armL=26,foreLo=40,armR=-22,foreR=-18,h_compass=12,legL=6,legR=-8,shinR=4)),
     (1.875,P_(-488,1,'curious',torso=-5,head=4,crest=-4,armL=20,foreLo=34,armR=-20,foreR=-16,h_compass=12,legL=12,shinL=-8,legR=-12,shinR=4)),       # a step
     (2.125,P_(-440,1,'wonder',torso=-8,head=6,crest=-8,armL=48,foreLo=34,armR=-18,foreR=-14,h_compass=12,legL=18,shinL=-10,legR=-18,shinR=6)),
     (2.375,P_(-418,1,'happy',torso=-11,head=8,crest=-12,armL=66,foreLo=22,armR=-10,foreR=-12,h_compass=8,legL=22,shinL=-12,legR=-22,shinR=8)),      # his open hand, almost there
     (3.000,P_(-422,1,'curious',{'eyes':'right'},torso=-7,head=-2,crest=-4,armL=54,foreLo=34,armR=-56,foreR=-46,h_compass=44,legL=20,shinL=-12,legR=-20,shinR=8)),   # but the other hand holds the Compass
     (3.375,P_(-372,0,'curious',torso=3,head=3,crest=6,armR=-96,foreR=-22,h_compass=96,armL=22,foreL=14,legL=14,legR=-18,shinR=10)),        # he turns: the Compass goes where the hand was going
     (3.625,P_(-256,0,'concentrate',torso=8,head=10,crest=10,armR=-120,foreR=-4,h_compass=102,armL=32,foreL=24,legL=16,legR=-22,shinR=12)),
     (3.875,P_(-280,0,'concentrate',torso=9,head=13,crest=2,armR=-97,foreR=0,h_compass=50,armL=34,foreL=22,legL=16,legR=-22,shinR=12)),
     (4.125,P_(-240,0,'concentrate',torso=11,head=10,crest=10,armR=-118,foreR=-2,h_compass=94,armL=30,foreL=26,legL=16,legR=-22,shinR=12)),
     (4.375,P_(-316,0,'worry',{'eyes':'wide'},torso=2,head=-8,crest=16,armR=-98,foreR=-20,h_compass=52,armL=20,foreL=16,legL=12,legR=-14,shinR=8)),                          # measured: it has no end
     (4.500,P_(-352,1,'shock',{'eyes':'up'},torso=4,head=16,crest=24,armL=62,foreLo=78,armR=-18,foreR=40,h_compass=-30,legL=10,shinL=-8,legR=-16,shinR=10)),          # and then he sees how big it is
     (4.750,P_(-452,1,'shock',torso=12,head=8,crest=30,armL=84,foreLo=74,armR=4,foreR=74,h_compass=-60,legL=50,shinL=-74,legR=12,shinR=-56)),                              # back, back
     (4.875,P_(-545,1,'worry',**CLUTCH)),                                                                                                                       # small, with the Compass held tight in both hands
     (5.500,P_(-549,1,'worry',{'eyes':'closed'},**{**CLUTCH,'head':-13,'torso':15})),
     (5.625,P_(-549,1,'worry',**{**CLUTCH,'head':-5,'torso':15}))]
def fool(S,d,t,p,lum):
    u=p-step(CUT0); K=[k for k in KEY if k[0]<=u+1e-6][-1][1]; n=int(round(p*8)); po=dict(K['po']); w=.6*math.sin(n*1.7); trem=1. if 4.9<=u or u<1. else 0.
    po=add(po,dict(head=w+trem*(1.6 if n%2 else -1.6),torso=.5*w),dangle(p,.55 if not trem else .9)); f=bool(K['f']); po['h_compass']=(po['h_compass'],0,0,1.3,1.3); show=('compass','crown')+(('openL',) if f else ())
    if not f: h=po['head']; h=h if isinstance(h,tuple) else (h,0,0); po['head']=(h[0],h[1],h[2],-1,1)                  # body turned, face still towards the hand
    x=K['x']; y=FY+33*TS+K['dy']; H=FH
    F=d['fool']; M=F.solve(x,y,H,po,f,0,1.,.5,3,t); lo=max(F.point(M,s,150,1185)[1] for s in('shinL','shinR'))                # stand on the lower foot, whatever the knees do
    y+=FY+36*TS-lo; S.d['fist']=F.point(M,'foreR',172,184)
    foot=[F.point(M,s,150,1150) for s in('shinL','shinR')]; mx=(foot[0][0]+foot[1][0])/2; ww=abs(foot[0][0]-foot[1][0])/2+34
    S.draw2d(lambda c:c.drawOval(skia.Rect.MakeXYWH(mx-ww-14,FY+36*TS-11,2*ww,20),skia.Paint(Color=skia.Color(40,14,12,150),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,6))),key=('blob',round(mx),round(ww)))
    F.draw(x,y,H,t=t,pose=po,face=K['face'],swap=K['swap'],show=show,flip=f,seed=3,tint=lum,shadow=.14,shadow_off=(-4,5),shadow_blur=7,rim=.3,jitter=.5)
