"""s22 July, the hay. The lower picture of the July page of the Spinola Hours, coming alive. All figures are placed in P pixels (assets/plates/s22/P.png), K turns P into stage units."""
from kit import *
import numpy as np, skia, json, os, sys, math
sys.path.insert(0,'scenes/s22')
import importlib, grass22; importlib.reload(grass22)
DUR=7.0
D='assets/cut/s22/'; PL='assets/plates/s22/'
KS=.690; CX,CY=1606.,752.
K=np.array([[KS,0,-CX*KS],[0,KS,-CY*KS],[0,0,1.]])
def T(x,y): return np.array([[1,0,x],[0,1,y],[0,0,1.]])
def R(a,px=0,py=0,sx=1,sy=1):
    r=math.radians(a); c,s=math.cos(r),math.sin(r); return T(px,py)@np.array([[c*sx,-s*sy,0],[s*sx,c*sy,0],[0,0,1.]])@T(-px,-py)
def ang(v): return math.degrees(math.atan2(v[1],v[0]))
def ap(M,p): v=M@np.array([p[0],p[1],1.]); return np.array([v[0],v[1]])
# ---------------------------------------------------------------- depth: the ground is one plane
GY=[-80,300,400,560,690,800,1000,1200,1430,1560]; GZ=[3200,3000,2500,1700,1250,980,610,300,0,-150]
def zg(y): return float(np.interp(y,GY,GZ))
# ---------------------------------------------------------------- times (seconds, all on the 8 poses a second)
SW=[.375,1.625]                        # the two swings
W0,W1=1.875,3.5                        # she walks
JUG=3.5; HAT=4.125; LEAN=4.625; SIT=5.0
def setup(S):
    S.o={k:v for k,v in json.load(open(D+'parts.json')).items()}
    for n in('red_scythe','red_blade','blu_scythe','blu_blade'): S.o['raw/'+n]=json.load(open(D+'raw/'+n+'.json'))['origin']
    for k in S.o: S.tex(D+k+'.png')
    S.land=S.tex(PL+'land.png'); S.gr=grass22.build()
    ny,nx=34,48; xs=np.linspace(200,3200,nx); ys=np.linspace(-80,1560,ny); S.gx,S.gy=np.meshgrid(xs,ys)
def put(S,n,M=None,z=0,**fx):
    o=S.o[n]; M=np.eye(3) if M is None else M; S.sprite_m(D+n+'.png',K@M@T(*o),z=z,**fx)
def jit(p,*k): return T(rnds(-.6,.6,p,*k,'x'),rnds(-.5,.5,p,*k,'y'))@np.eye(3)
def ground(S,t):
    C0=np.linalg.inv(S.cammat(0)); X=(S.gx-CX)*KS; Y=(S.gy-CY)*KS; pts=np.zeros(X.shape+(2,)); 
    for j in range(X.shape[0]):
        C=C0@S.cammat(zg(S.gy[j,0])); pts[j,:,0]=C[0,0]*X[j]+C[0,2]; pts[j,:,1]=C[1,1]*Y[j]+C[1,2]
    S.mesh(S.land,pts,shade=light(S.gx,S.gy,t))
def light(x,y,t):
    """a mild sun that comes out over the meadow while they rest: the one thing that shines"""
    u=ramp(t,3.3,5.8); far=np.clip((np.asarray(y,float)-660)/260,0,1); g=np.exp(-(((np.asarray(x,float)-lerp(1250,1700,u))/lerp(620,1000,u))**2)); return 1+far*g*lerp(.05,.17,u)
# ---------------------------------------------------------------- two-bone arms in P pixels
def arm(sh,el,ha,target,Mp,bend):
    """matrices of upper arm and forearm so that the painted hand point ha lands on target. bend: side of the elbow (+1/-1)"""
    s=ap(Mp,sh); L1=l1=math.dist(sh,el); L2=l2=math.dist(el,ha); d=np.array(target)-s; dd=np.linalg.norm(d); st=dd/math.dist(sh,ha)       # an arm that comes towards us is drawn shorter, not flung out sideways
    L1*=max(.66,st) if st<1 else st; L2*=max(.84,st) if st<1 else st; dd=max(dd,abs(L1-L2)+2)
    a=math.acos(max(-1,min(1,(L1*L1+dd*dd-L2*L2)/(2*L1*dd)))); th=math.atan2(d[1],d[0])+bend*a; e=s+L1*np.array([math.cos(th),math.sin(th)])
    def limb(P0,p,q,w,k): a0=ang(np.subtract(q,p)); a1=ang(np.array(w)-P0); return T(*P0)@R(a1)@np.diag([k,1,1.])@R(-a0)@T(-p[0],-p[1])
    return limb(s,sh,el,e,L1/l1),limb(e,el,ha,target,L2/l2)
def tool(B0,G0,B,G,mir=1):
    """the scythe's pole: heel goes to B, the grip to G; seen shorter or longer when it swings towards us"""
    a0=ang(np.subtract(G0,B0)); a1=ang(np.subtract(G,B)); k=math.dist(B,G)/math.dist(B0,G0); return T(*B)@R(a1)@np.diag([k,mir,1.])@R(-a0)@T(-B0[0],-B0[1])
def legs(dx,foot,h): return np.array([[1,-dx/h,dx*foot/h],[0,1,0],[0,0,1.]])   # the feet stand, the hips go along
def swing(t,rest,W,M1,M2,E,step2=(0,0)):
    """pose tuple over time: anticipation, sweep in three poses, long hold, back"""
    k=[(0,rest)]
    for i,s in enumerate(SW):
        e=tuple(v+step2[j]*i if j<len(step2) else v for j,v in enumerate(E)); w=tuple(v+step2[j]*i*.5 if j<len(step2) else v for j,v in enumerate(W))
        k+=[(s,k[-1][1]),(s+.25,w,ease_out),(s+.375,w),(s+.5,M1,'hold'),(s+.625,M2,'hold'),(s+.75,e,'hold')]+([(s+1.125,e),(s+1.25,tuple(lerp(a,b,.6) for a,b in zip(e,w)))] if i<len(SW)-1 else [(s+1.5,e)])
    return k
# red mower: torso turn, shift x, heel x y, grip x y, blade turn, blade length
RA=(0,0, 1092,1380, 1400,1024, 0,1.)
RK=swing(0,RA,(-3.5,-14, 1010,1336, 1352,1030, 8,.94),(-1,-2, 1150,1424, 1440,1016, -6,1.),(2,8, 1316,1452, 1508,1000, -20,1.03),(4,16, 1452,1440, 1596,984, -31,1.0),step2=(0,0,14,-13,3,-3))+[(3.375,RA,ease_io)]
RL=(0,-4, 1836,1430, 1784,985, -12,1.)
RK=RK+[(HAT-.125,RA),(HAT+.25,RL,ease_io)]
# second mower
BA=(0,0, 2643,1452, 2590,1040, 0,1.)
BK=swing(0,BA,(-3,-12, 2560,1492, 2548,1040, 16,.92),(1,-2, 2620,1490, 2584,1034, 8,1.),(4,8, 2700,1470, 2626,1022, -7,1.),(6.5,14, 2768,1438, 2660,1012, -22,.92),step2=(0,0,4,-13,3,-3))+[(3.375,BA,ease_io)]
BL=(-5,-6, 2712,1452, 2646,1040, -4,1.); BK=BK+[(LEAN,BA),(LEAN+.375,BL,ease_io)]
def red(S,p):
    a,dx,bx,by,gx,gy,bt,bl=keys(p,RK); z=zg(1380); Mt=jit(p,'red')@T(dx,0)@R(a,1480,1080); B0,G0=(1092,1380),(1400,1024); Ms=tool(B0,G0,(bx,by),(gx,gy),-1 if p>=HAT+.125 else 1)   # upright he turns the pole round: the grip comes to his hip
    put(S,'red/legs',legs(dx,1400,330),z); hd=Mt@R(keys(p,[(0,0),(SW[0],0),(SW[0]+.25,3),(SW[0]+.75,-3),(3.125,-3),(3.375,0),(HAT,0),(HAT+.375,-4)]),1520,750)
    pu=keys(p,[(HAT+.375,0),(HAT+.5,1,'hold')]); hat=hd@T(5*pu,-27*pu)@R(-7*pu,1600,690)@R(0,1510,690,1,1-.06*pu)
    hand=ap(Ms,(1262,1052)); reach=ap(hd,(1398,716)); tg=reach if p>=HAT+.25 else np.array([1172.,884.]) if p>=HAT+.125 else hand
    if pu: tg=ap(hat,(1386,700))
    uR,fR=arm((1378,800),(1318,900),(1262,1052),tg,Mt,-1 if p>=HAT+.25 else 1); uL,fL=arm((1628,785),(1608,918),(1515,1036),ap(Ms,(1515,1036)),Mt,-1)
    lift=p>=HAT+.125
    if not lift: put(S,'red/armR',uR,z)
    put(S,'red/torso',Mt,z); put(S,'red/head',hd,z); put(S,'red/armL',uL,z)
    if not lift: put(S,'red/hat',hat,z)
    if not lift: put(S,'red/foreR',fR,z)
    pole(S,'red',Ms,(bx,by),bt,bl,z,(1092,1380))
    put(S,'red/foreL',fL,z)
    if lift: put(S,'red/hat',hat,z); put(S,'red/armR',uR,z); put(S,'red/foreR',fR,z)
def pole(S,n,Ms,B,bt,bl,z,B0):
    put(S,f'raw/{n}_scythe',Ms,z,shadow=.22,shadow_off=(3,5),shadow_blur=5); put(S,f'raw/{n}_blade',T(*B)@R(bt,0,0,bl,1)@T(-B0[0],-B0[1]),z,shadow=.3,shadow_off=(1,6),shadow_blur=5)
def second(S,p):
    a,dx,bx,by,gx,gy,bt,bl=keys(p,BK); z=zg(1430); Mt=jit(p,'sec')@T(dx,0)@R(a,2330,1000); B0,G0=(2643,1452),(2590,1040); Ms=tool(B0,G0,(bx,by),(gx,gy)); ln=p>=LEAN+.25
    far=ap(Ms,(2607,925)); pv=ap(Mt,(2528,943)); af=ang(far-pv)-ang((2607-2528,925-943)); ls=max(.7,math.dist(far,pv)/math.dist((2607,925),(2528,943))); Mf=T(*pv)@R(af)@T(-2528,-943)
    if ls>1.02: v=(far-pv)/np.linalg.norm(far-pv)*(ls-1)*81; Mf=T(*v)@Mf
    uN,fN=arm((2475,845),(2520,985),(2572,1086),ap(Ms,(2588 if ln else 2572,1086)),Mt,1)
    put(S,'right/foreF',Mf,z); pole(S,'blu',Ms,(bx,by),bt,bl,z,B0); put(S,'right/legs',legs(dx,1440,360),z); put(S,'right/torso',Mt,z)
    h=Mt@R(keys(p,[(0,0),(SW[0]+.25,-3),(SW[0]+.75,4),(3.125,3),(3.375,0)]),2400,775)
    if ln: h=Mt@R(4,2400,775)@T(2*2395,0)@np.diag([-1,1,1.])
    elif p>=LEAN+.125: h=Mt@R(6,2400,775)
    put(S,'right/head',h,z); put(S,'right/foreN',fN,z); put(S,'right/armN',uN,z)
def woman(S,p):
    u=prog(p,W0,W1); n=int(round((p-W0)*8)); go=W0<=p<W1; x=lerp(-650,0,u); 
    if p<W0: return
    y=150*(1-smooth(clamp((x+650)/420))); f=(n//2)%2 if go else 0; mid=n%2==1 and go; bob=-5 if mid else 0; rk=(1.6 if f else -1.6)*(1 if go else 0)
    z=zg(735); B=T(x,y+bob)@R(rk,1150,720); sa=T(x+(18 if f else -10)*go,y+(-9 if (mid and f) else 0)); sb=T(x+(-14 if f else 12)*go,y+(-9 if (mid and not f) else 0))
    put(S,'woman/shoeA',sa,z); put(S,'woman/shoeB',sb,z)
    a1=keys(p,[(JUG,0),(JUG+.125,14),(JUG+.25,-40,'hold'),(JUG+.375,-88,'hold'),(JUG+.5,-94,'hold')]); a2=keys(p,[(JUG,0),(JUG+.125,10),(JUG+.25,-30,'hold'),(JUG+.375,-50,'hold'),(JUG+.5,-46,'hold')])
    sg=(5 if f else -5)*go if p<W1 else keys(p,[(W1,7),(W1+.125,-4,'hold'),(W1+.25,0,'hold')]); Mu=B@R(a1+sg*.6,1195,399); Mf=Mu@R(a2,1207,437); h=ap(Mf,(1214,503)); jr=sg*1.3+keys(p,[(JUG+.375,0),(JUG+.5,9,'hold'),(JUG+.625,-6,'hold'),(JUG+.75,2,'hold'),(JUG+.875,0,'hold')])
    put(S,'woman/jug',T(*h)@R(jr)@T(-1216,-503),z); put(S,'woman/armF',Mf,z); put(S,'woman/body',B,z,wave=None); put(S,'woman/armU',Mu,z)
def cart(S,p):
    z=zg(1440); put(S,'hay/hay',z=z)
    # the forkful: up, taken, pulled in; later he sits down behind it
    up=keys(p,[(.5,0),(.75,1,ease_out)]); tk=keys(p,[(1.375,0),(1.625,1,ease_io)]); si=keys(p,[(SIT,0),(SIT+.125,.3,'hold'),(SIT+.25,.75,'hold'),(SIT+.375,1.08,'hold'),(SIT+.5,1,'hold')])
    M=jit(p,'man')@T(38*si,50*si)@R(-9*tk+3*si,262,450); ar=keys(p,[(.5,11),(.75,0,ease_out),(1.375,0),(1.625,12,ease_io),(2.25,12),(2.375,20),(2.5,12),(2.625,20),(2.75,14),(SIT,14),(SIT+.375,27)])
    if si<.5: put(S,'man/legs',T(0,30*si),z)
    else: put(S,'man/legs',T(52,36)@R(-52,270,445),z)
    put(S,'man/body',M,z)
    dn=1-up; bm=T(34*dn-46*tk,96*dn+22*tk)@R(16*dn-15*tk,555,500)
    look=keys(p,[(0,0),(1.625,0),(1.875,-5,ease_io),(SIT,-5),(SIT+.5,-9,ease_io)]); put(S,'man/arms',M@R(ar,330,345),z); put(S,'man/head',M@R(look,318,308),z); S.gr.tail(S,p,z); put(S,'hay/bundle',bm,z)
    return bm
def boy(S,p,bm):
    z=zg(1200); up=keys(p,[(.5,0),(.75,1,ease_out)]); dw=keys(p,[(1.75,0),(2.0,1,ease_io)]); a=-24*(1-up)-30*dw; A=R(a,738,758); d=ap(A,(632,672))-np.array([632,672])
    F=T(*d)@T(14*(1-up)+18*dw,42*(1-up)+58*dw)@R(4*(1-up)+7*dw,632,672); put(S,'hay/fork',F,z); p>=1.875 and put(S,'hay/tines',F,z); put(S,'boy/arm',A,z); put(S,'boy/body',z=z)
def horses(S,p):
    z=zg(1440); q=keys(p,[(0,0),(.25,-1.6,'hold'),(.5,0,'hold'),(.875,-1.6,'hold'),(1.125,0,'hold'),(2.0,-1.6,'hold'),(2.25,0,'hold'),(2.625,-1.6,'hold'),(2.875,0,'hold'),(4.0,-1.6,'hold'),(4.25,0,'hold'),(5.0,-1.6,'hold'),(5.25,0,'hold')]); put(S,'hay/horses',z=z); put(S,'hay/head',T(0,-q*3)@R(q,775,1010),z)
def raker(S,p):
    z=zg(880); a=keys(p,[(0,0),(1.125,0),(1.375,1.8),(1.75,1.8),(2.0,0),(2.5,0),(2.75,1.8),(3.25,1.8),(3.5,0)]); M=R(a,2850,890); put(S,'raker/rake',T(a*7,-a)@M,z); put(S,'raker/all',M,z)
BF='assets/cut/s02/bfly.png'
def butterflies(S,p):
    """two whites get up out of the mown grass, turn round each other once and sit down again"""
    if p<5.25: return
    q0=p; p=6.25+(p-5.25)*1.3   # they wait until the man has sat down
    for i,(ks,z,h,tint) in enumerate((([(6.25,(1905,1235)),(6.5,(1880,1130)),(6.875,(1955,1010)),(7.125,(2040,985)),(7.375,(2010,1060)),(7.625,(1965,1118)),(7.875,(1958,1150))],420,46,(1.,.99,.92)),([(6.375,(2010,1250)),(6.625,(2030,1120)),(7.,(1935,985)),(7.25,(1890,1040)),(7.5,(1850,1085)),(7.75,(1818,1108))],460,42,(1.,.93,.70)))):
        if p<ks[0][0]: continue
        x,y=keys(p,ks,ease_io); land=p>=ks[-1][0]; n=int(round(q0*8))+i; f=(.95,.35,.75,.25)[n%4] if not land else (.8 if (n//4)%2 else .55); y+=(0,-9,2,8)[n%4]*(0 if land else 1); q=dict(h=h,anchor=(.70,.835),z=z,tint=tint); X,Y=(x-CX)*KS,(y-CY)*KS; r=(8 if i else -6)+(0 if land else 9*math.sin(n*1.3)); S.sprite(BF,X,Y,sx=f*.72,rot=r+(16 if f>.5 else 6),flip=not i,**{**q,'tint':tuple(v*.86 for v in tint)}); S.sprite(BF,X,Y,sx=f,rot=r-(10 if f>.5 else 0),flip=bool(i),**q)
def draw(S,t):
    p=step(t); e=smoother(prog(t,.3,DUR-.3)); S.camera(x=lerp(-4,-13,e),y=lerp(3,7,e),z=lerp(0,36,e))
    ground(S,t); S.gr.flowers(S,p,1.); raker(S,p); woman(S,p); bm=cart(S,p); boy(S,p,bm); horses(S,p)
    S.gr.back(S,p); red(S,p); second(S,p); S.gr.front(S,p); butterflies(S,p)
    S.post.update(bloom=.28,vig=.10,paper=.20,sat=1.05,expo=1.06,gain=(1.09,1.055,.99))
