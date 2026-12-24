"""s22 July, the hay. The lower picture of the July page of the Spinola Hours, coming alive. All figures are placed in P pixels (assets/plates/s22/P.png), K turns P into stage units."""
from kit import *
import numpy as np, skia, json, os, sys, math, cv2
sys.path.insert(0,'scenes/s22')
import importlib, grass22, warp22; importlib.reload(grass22); importlib.reload(warp22)
from warp22 import bend,fwd,limb
DUR=8.5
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
SW=[.375,1.625,2.875]                  # three swings
W0,W1=1.25,2.75; STOP=-60              # she walks; where she stops, beside the painted place: the jug then stands in clear sky
JUG=2.75; CALL=3.625                   # she lifts the flask; she swings it to and fro: come!
REST=4.0; HAT=4.375                    # the red man has ended his stroke, stands up, pushes back his hat with his hand and sees her
BOY=5.5; LEAN=5.75; RAKE=6.125; SIT=6.375; FLY=6.875
def setup(S):
    S.o={k:v for k,v in json.load(open(D+'parts.json')).items()}
    for n in('red_scythe','red_blade','blu_scythe','blu_blade'): S.o['raw/'+n]=json.load(open(D+'raw/'+n+'.json'))['origin']
    for k in S.o: S.tex(D+k+'.png')
    S.fw={n:((1006-S.o['fly/w'+n][0])/(w:=cv2.imread(D+'fly/w'+n+'.png').shape)[1],(1052-S.o['fly/w'+n][1])/w[0]) for n in'ab'}
    S.src={}; S.wc={}
    for n in('woman/armdn','red/armRw','red/armLw','right/armNw','woman/armw','woman/body','raker/all'):
        a=cv2.imread(D+n+'.png',-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; S.src[n]=a
    def part_of(n,m,p,d,r): a=S.src[n]; h,w=a.shape[:2]; X,Y=np.meshgrid(np.arange(w)+S.o[n][0],np.arange(h)+S.o[n][1]); d=np.array(d,float)/np.linalg.norm(d); S.src[m]=(a*np.clip(((X-p[0])*d[0]+(Y-p[1])*d[1])/r+.5,0,1)[...,None]).astype(np.float32); S.o[m]=S.o[n]
    part_of('red/armLw','red/foreLw',(1608,922),(-93,118),16); part_of('red/armRw','red/handR',(1282,1010),(-56,152),8)
    S.land=S.tex(PL+'land2.png'); S.gr=grass22.build()
    ny,nx=34,48; xs=np.linspace(200,3200,nx); ys=np.linspace(-80,1560,ny); S.gx,S.gy=np.meshgrid(xs,ys)
def put(S,n,M=None,z=0,**fx):
    o=S.o[n]; M=np.eye(3) if M is None else M; S.sprite_m(D+n+'.png',K@M@T(*o),z=z,**fx)
def putw(S,n,js,M=None,z=0,**fx):
    """a limb in one piece, bent by warp22"""
    k=(n,)+tuple(round(float(v),3) for j in js for v in(j['a'],j.get('k',1.)))
    if k not in S.wc:
        a,o=bend(S.src[n],S.o[n],js)
        if hasattr(S,'_gl'): b=np.ascontiguousarray(np.minimum(a[...,[2,1,0,3]],a[...,3:]).round().astype(np.uint8)); t=S._gl.texture((b.shape[1],b.shape[0]),4,b.tobytes()); t.build_mipmaps(); t.anisotropy=8.; t.repeat_x=t.repeat_y=False; a=t
        if len(S.wc)>60: q=S.wc.pop(next(iter(S.wc)))[0]; hasattr(q,'release') and q.release()
        S.wc[k]=(a,o)
    a,o=S.wc[k]; S.sprite_m(a,K@(np.eye(3) if M is None else M)@T(*o),z=z,**fx)
def jit(p,*k): return T(rnds(-.6,.6,p,*k,'x'),rnds(-.5,.5,p,*k,'y'))@np.eye(3)
def ground(S,t):
    C0=np.linalg.inv(S.cammat(0)); X=(S.gx-CX)*KS; Y=(S.gy-CY)*KS; pts=np.zeros(X.shape+(2,)); 
    for j in range(X.shape[0]):
        C=C0@S.cammat(zg(S.gy[j,0])); pts[j,:,0]=C[0,0]*X[j]+C[0,2]; pts[j,:,1]=C[1,1]*Y[j]+C[1,2]
    S.mesh(S.land,pts,shade=light(S.gx,S.gy,t))
def light(x,y,t):
    """a mild sun that comes out over the meadow while they rest: the one thing that shines"""
    u=ramp(t,3.9,7.0); far=np.clip((np.asarray(y,float)-660)/260,0,1); g=np.exp(-(((np.asarray(x,float)-lerp(1250,1700,u))/lerp(620,1000,u))**2)); return 1+far*g*lerp(.04,.15,u)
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
def swing(t,rest,W,M1,M2,E,step2=(0,0)):
    """pose tuple over time: anticipation, sweep in three poses, long hold, back"""
    k=[(0,rest)]
    for i,s in enumerate(SW):
        e=tuple(v+step2[j]*i if j<len(step2) else v for j,v in enumerate(E)); w=tuple(v+step2[j]*i*.5 if j<len(step2) else v for j,v in enumerate(W))
        k+=[(s,k[-1][1]),(s+.25,w,ease_out),(s+.375,w),(s+.5,M1,'hold'),(s+.625,M2,'hold'),(s+.75,e,'hold')]+([(s+1.125,e),(s+1.25,tuple(lerp(a,b,.6) for a,b in zip(e,w)))] if i<len(SW)-1 else [(s+1.5,e)])
    return k
# red mower: torso turn, shift x, heel x y, grip x y, blade turn, blade length, how far he stands up
RA=(0,0, 1092,1380, 1400,1024, 0,1., 0)
RK=swing(0,RA,(-3.5,-14, 1010,1336, 1352,1030, 8,.94, 3),(-1,-2, 1150,1424, 1440,1016, -6,1., 0),(2,8, 1300,1452, 1500,1002, -18,1.03, 0),(3.5,14, 1420,1444, 1582,992, -27,1.0, 0),step2=(0,0,5,-6,1,-2))
RL=(-1.5,-20, 1330,1440, 1520,985, -17,1., 26)      # he stands: the pole upright before his shoulder, his weight on the leg we see
RE=RK[-1][1]; mix=lambda a,b,k: tuple(lerp(u,v,k) for u,v in zip(a,b))
RK=RK+[(REST,RE),(REST+.125,mix(RE,RL,.35),'hold'),(REST+.25,mix(RE,RL,.8),'hold'),(REST+.375,mix(RE,RL,1.05),'hold'),(REST+.5,RL,'hold')]
# second mower: torso turn, shift x, heel x y, -, -, blade turn, blade length, how far he stands up. The far hand keeps its painted place at the pole
BA=(0,0, 2643,1452, 0,0, 0,1., 0)
BK=swing(0,BA,(-3,-12, 2548,1476, 0,0, 16,.92, 2),(1,-2, 2620,1490, 0,0, 8,1., 0),(4,10, 2682,1474, 0,0, -7,1., 0),(5.5,18, 2722,1450, 0,0, -20,.96, 0),step2=(0,0,2,-6,0,0))
BL=(-4,-8, 2676,1456, 0,0, -4,1., 18); BE=BK[-1][1]
BK=BK+[(LEAN,BE),(LEAN+.125,mix(BE,BL,.25),'hold'),(LEAN+.25,mix(BE,BL,.6),'hold'),(LEAN+.375,mix(BE,BL,1.05),'hold'),(LEAN+.5,BL,'hold')]
def legs(dx,foot,h,up=0): k=1+up/h; return np.array([[1,-dx/h,dx*foot/h],[0,k,foot*(1-k)],[0,0,1.]])   # the feet stand, the hips go along and up
HA=[(HAT,(0,0,0)),(HAT+.125,(0,0,0),'hold'),(HAT+.25,(-3,1,2),'hold'),(HAT+.375,(-19,0,4),'hold'),(HAT+.5,(-34,-3,6),'hold')]      # hat: up, turn; head: turn
def red(S,p):
    a,dx,bx,by,gx,gy,bt,bl,up=keys(p,RK); z=zg(1380); Mt=jit(p,'red')@T(dx,-up)@R(a,1480,1080); B0,G0=(1092,1380),(1400,1024); Ms=tool(B0,G0,(bx,by),(gx,gy)); I=np.linalg.inv(Mt); u=prog(p,REST+.125,REST+.375)*0+1. if p>=SW[-1]+.75 else 0
    hR=ap(Ms,(1262,1052)); hL=ap(Ms,(1515,1036))
    for q in SW: u=max(u,keys(p,[(q+.375,0),(q+.5,.25,'hold'),(q+.625,.7,'hold'),(q+.75,1,'hold')]+([(q+1.125,1),(q+1.25,.35,'hold'),(q+1.375,0,'hold')] if q<SW[-1] else [])))
    hL=hL*(1-u)+(np.array([gx,gy])+[14,-2])*u      # his left hand slips from the grip to the pole
    hy,hr,hd=keys(p,HA); H=Mt@R(hd+keys(p,[(0,0),(SW[0],0),(SW[0]+.25,3),(SW[0]+.75,-3),(SW[1],-3),(SW[1]+.25,3),(SW[1]+.75,-3),(SW[2],-3),(SW[2]+.25,3),(SW[2]+.75,-3),(REST,-3),(REST+.25,0)]),1520,750); Hh=H@T(0,hy)@R(hr,1510,680)
    # his right hand: at the handle; from HAT on up to the brim, two poses pushing, held, and down again
    n=int(round((p-HAT)*8)); brim=ap(I,ap(Hh,(1414,686))); hand=ap(I,hR); at=0<n<8
    if n in(1,7): hand=np.array([1178,880.])
    elif 1<n<7: hand=brim
    jR=limb((1378,800),(1318,900),(1262,1052),hand,1 if not at else -1,**(dict(we=30,kmin=.80) if at else {})); jL=limb((1628,785),(1608,918),(1515,1036),ap(I,hL),-1,ws=(-45,92),kmin=.80)
    put(S,'red/legs',legs(dx,1400,330,up),z); put(S,'red/torso2',Mt,z); put(S,'red/faceS' if p>=HAT+.75 else 'red/face',H,z)
    if not at: putw(S,'red/armRw',jR,Mt,z)
    putw(S,'red/armLw',jL,Mt,z); put(S,'red/hat2',Hh,z)
    pole(S,'red',Ms,(bx,by),bt,bl,z,(1092,1380)); putw(S,'red/foreLw',jL,Mt,z)
    if at:
        if 1<n<7: A,F=arm((1378,800),(1318,900),(1262,1052),ap(Mt,hand),Mt,BENDS); put(S,'red/armR',A,z); put(S,'red/foreR',F,z)
        else: putw(S,'red/armRw',jR,Mt,z)
    else: putw(S,'red/handR',jR,Mt,z)
BENDS=-1
def pole(S,n,Ms,B,bt,bl,z,B0):
    put(S,'red/scythe' if n=='red' else 'raw/blu_scythe',Ms,z,shadow=.22,shadow_off=(3,5),shadow_blur=5); put(S,f'raw/{n}_blade',T(*B)@R(bt,0,0,bl,1)@T(-B0[0],-B0[1]),z,shadow=.3,shadow_off=(1,6),shadow_blur=5)
def second(S,p):
    a,dx,bx,by,_,_,bt,bl,up=keys(p,BK); z=zg(1430); Mt=jit(p,'sec')@T(dx,-up)@R(a,2330,1000); B0,F0=(2643,1452),(2607,925); Ms=tool(B0,F0,(bx,by),ap(Mt,F0))
    jN=limb((2475,845),(2520,985),(2572,1086),ap(np.linalg.inv(Mt),ap(Ms,(2572,1086))+[34,-2]),1,ws=(-20,60),we=30)      # the fist closes over the pole
    put(S,'right/legs',legs(dx,1440,360,up),z); put(S,'right/foreF',Mt,z); pole(S,'blu',Ms,(bx,by),bt,bl,z,B0); put(S,'right/torso2',Mt,z)
    # he looks round: the face goes away behind his hair, we see the back of his head, the face comes out on the other side; the hat keeps its width
    n=int(round((p-LEAN)*8)); pr=T(2*2395,0)@np.diag([-1,1,1.]); q,M=('right/head',R(keys(p,[(0,0),(SW[0]+.25,-3),(SW[0]+.75,4),(SW[1],4),(SW[1]+.25,-3),(SW[1]+.75,4),(SW[2],4),(SW[2]+.25,-3),(SW[2]+.75,4)]),2400,775)) if n<0 else (('right/head',R(1,2400,775)),('right/headq',R(1,2400,775)),('right/back',R(4,2400,775)),('right/headq',R(5,2400,775)@pr),('right/head3',R(11,2400,775)@pr),('right/head3',R(8,2400,775)@pr))[min(n,5)]
    put(S,q,Mt@M,z); putw(S,'right/armNw',jN,Mt,z)
def woman(S,p):
    if p<W0: return
    n=int(round((p-W0)*8)); go=p<W1; N=int(round((W1-W0)*8)); xs=[-640,-592,-545,-498]; x=xs[n] if n<4 else lerp(-498,STOP,(n-3)/(N-3)) if go else STOP; y=(165,112,62,22)[n] if n<4 else 0
    f=(n//2)%2 if go else 0; mid=n%2==1 and go; bob=-9 if mid else 0; rk=(2.4 if f else -1.6)*(1 if go else 0)
    z=zg(735); B=T(x,y+bob)@R(rk,1150,720); sa=T(x+(26 if f else -16)*go,y+(-12 if (mid and f) else 0)); sb=T(x+(-20 if f else 18)*go,y+(-12 if (mid and not f) else 0))
    put(S,'woman/shoeA',sa,z); put(S,'woman/shoeB',sb,z)
    sw=((-7. if f else 5.)*(.3 if mid else 1)) if go else keys(p,[(W1,-6.),(W1+.125,-4.,'hold'),(W1+.25,2.4,'hold'),(W1+.375,-1.,'hold'),(W1+.5,0,'hold')])      # the skirt swings against the step
    put(S,'woman/bread',B,z); putw(S,'woman/body',[dict(p=(1145,478),n=(0,1.),c=(0,300),a=sw)],B,z)
    if p<JUG+.25:      # the arm hangs, then goes out to the side
        sg=(6 if f else -5)*go; a1,a2=(sg,0) if p<JUG else ((8,4) if p<JUG+.125 else (-34,-26)); js=[dict(p=(1192,392),n=(.26,.966),c=(-6,16),a=a1),dict(p=(1210,440),n=(.2,.98),c=(-15,15),a=a2)]; h=ap(B,fwd(np.array([1216.,499.]),js)); jr=sg*1.6 if p<JUG else (-10 if p<JUG+.125 else 16)
        put(S,'woman/flask',T(*h)@R(jr)@T(-1218,-503),z); putw(S,'woman/armdn',js,B,z)
    else:      # up, and then to and fro: come!
        r,jr=keys(p,[(JUG+.25,(62,20)),(JUG+.375,(34,12),'hold'),(JUG+.5,(14,-10),'hold'),(JUG+.625,(21,6),'hold'),(CALL-.125,(21,0),'hold'),(CALL,(34,14),'hold'),(CALL+.125,(38,4),'hold'),(CALL+.25,(16,-16),'hold'),(CALL+.375,(12,-6),'hold'),(CALL+.5,(24,12),'hold'),(CALL+.625,(22,-4),'hold'),(CALL+.75,(21,0),'hold')])
        M=B@R(r,1192,400); h=ap(M,(1224,309)); put(S,'woman/flask',T(*h)@R(jr)@T(-1218,-501),z); put(S,'woman/armup',M,z)
def cart(S,p):
    z=zg(1440); put(S,'hay/hay',z=z)
    # the forkful: up, taken with both hands, pulled in and pressed down; the hands stay on it; later he lets himself down behind it
    up=keys(p,[(.375,0),(.625,1,ease_out)]); tk=keys(p,[(.875,0),(1.125,1,ease_io)]); si=keys(p,[(SIT,0),(SIT+.125,.3,'hold'),(SIT+.25,.68,'hold'),(SIT+.375,1.08,'hold'),(SIT+.5,1,'hold')])
    M=jit(p,'man')@T(3*si,42*si)@R(-9*tk+4*si,262,450); pr=keys(p,[(1.75,0),(1.875,1),(2.,0),(2.125,1),(2.25,0)]); ar=keys(p,[(.375,11),(.625,0,ease_out),(.75,0),(.875,6),(1.125,17,ease_io)])+7*pr-20*si
    if si<.6: put(S,'man/legs',T(0,62*si),z); put(S,'man/body',M,z)
    else: put(S,'man/sitlegs',T(0,-26*(1-min(1,si)))@R(-7 if si>1.02 else 0,275,512),z); put(S,'man/body2',M,z)      # he sits on the hay, his legs hang down before it
    dn=1-up; bm=T(34*dn-46*tk,96*dn+22*tk+5*pr)@R(16*dn-15*tk,555,500)
    look=keys(p,[(0,0),(1.125,0),(1.375,-5,ease_io),(SIT,-5),(SIT+.5,-10,ease_io)]); S.gr.tail(S,p,z); on=p>=.75
    if not on: put(S,'man/arms',M@R(ar,330,345),z)
    put(S,'hay/fork2',boyarm(p)[1],zg(1200)); put(S,'hay/bundle',bm,z)      # the prongs are in the hay until he takes it off them
    if on: put(S,'man/arms',M@R(ar,330,345),z)
    put(S,'man/head',M@R(look,318,308),z)
    return bm
def boyarm(p):
    up=keys(p,[(.375,0),(.625,1,ease_out)]); dw=keys(p,[(1.125,0),(1.375,1,ease_io)]); a=-24*(1-up)-30*dw; A=R(a,738,758); d=ap(A,(632,672))-np.array([632,672]); return A,T(*d)@T(14*(1-up)+18*dw,42*(1-up)+58*dw)@R(4*(1-up)+7*dw,632,672)
def boy(S,p,bm):
    z=zg(1200); put(S,'boy/arm',boyarm(p)[0],z); put(S,'boy/body2',z=z)
    u=p-BOY; h=np.eye(3) if u<0 else R(-4,772,715)@R(0,772,715,.72,1) if u<.125 else R(-4,772,715)@R(0,772,715,-.74,1) if u<.25 else R(-7,772,715)@R(0,772,715,-1,1) if u<.375 else R(-4,772,715)@R(0,772,715,-1,1)
    put(S,'boy/head2',h,z)
def horses(S,p):
    z=zg(1440); q=keys(p,[(0,0),(.25,-3.2,'hold'),(.5,0,'hold'),(.875,-3.2,'hold'),(1.125,0,'hold'),(2.0,-3.2,'hold'),(2.25,0,'hold'),(2.625,-3.2,'hold'),(2.875,0,'hold'),(4.0,-3.2,'hold'),(4.25,0,'hold'),(5.0,-3.2,'hold'),(5.25,0,'hold')]); put(S,'hay/horses',z=z); put(S,'hay/head',R(q,775,1010),z)
def raker(S,p):
    z=zg(880); a=keys(p,[(0,0),(1.0,0),(1.25,1.8),(1.5,1.8),(1.75,0),(2.25,0),(2.5,1.8),(2.75,1.8),(3.0,0),(3.5,0),(3.75,1.8),(4.0,1.8),(4.25,0)]); M=R(a,2850,890); hd,w=keys(p,[(RAKE,(0,0)),(RAKE+.125,(5,3),'hold'),(RAKE+.25,(12,7),'hold'),(RAKE+.375,(18,10),'hold'),(RAKE+.5,(16,9),'hold')])
    put(S,'raker/rake',T(a*7+w*.4,-a-w*2.1)@M@T(2700,690)@np.diag([.62,.62,1])@T(-2700,-690),z); putw(S,'raker/all',[dict(p=(2850,700),n=(-.2,-.98),c=(-40,40),a=w),dict(p=(2812,492),n=(-.35,-.937),c=(-14,26),a=hd)],M,z)
def butterflies(S,p):
    """two of them get up out of the mown grass, turn round each other once and sit down on the tips of the grass"""
    if p<FLY: return
    q=p-FLY
    for i,(ks,n) in enumerate((([(0,(1905,1262)),(.25,(1880,1120)),(.5,(1950,1010)),(.75,(2030,985)),(1.,(2010,1085)),(1.125,(1978,1170)),(1.25,(1962,1196))],'a'),([(.125,(2010,1272)),(.375,(2030,1115)),(.625,(1935,985)),(.875,(1880,1050)),(1.,(1846,1130)),(1.125,(1828,1196)),(1.25,(1822,1216))],'b'))):
        if q<ks[0][0]: continue
        x,y=keys(q,ks,ease_io); x1,y1=keys(q+.125,ks,ease_io); land=q>=ks[-1][0]; k=int(round(p*8))+i; f=(.16,.3)[int(round((q-ks[0][0])*8))] if q-ks[0][0]<.2 else (1.,.42,.86,.28)[k%4] if not land else ((.34,.34,.34,.55,.8,.55)[(k+3*i)%6]); y+=0 if land else (0,-9,2,8)[k%4]
        z=zg(1240); sc=.42 if i else .45; r=((-14,12)[i] if land else max(-50,min(50,(x1-x)*.55))); X,Y=(x-CX)*KS,(y-CY)*KS; t=(1.02,1.01,.97)
        for s_ in(1,-1): S.sprite(D+'fly/w'+n+'.png',X,Y,scale=sc,sx=f*s_,rot=r,anchor=(S.fw[n]),z=z,tint=t if s_>0 else tuple(v*.88 for v in t))
        S.sprite(D+'fly/body.png',X,Y,scale=sc*.9,rot=r,anchor=(.5,.42),z=z)
def draw(S,t):
    p=step(t); e=smoother(prog(t,.3,DUR-.3)); S.camera(x=lerp(-4,-13,e),y=lerp(3,7,e),z=lerp(0,36,e))
    ground(S,t); S.gr.flowers(S,p,1.); raker(S,p); woman(S,p); bm=cart(S,p); boy(S,p,bm); horses(S,p)
    S.gr.back(S,p); red(S,p); second(S,p); S.gr.front(S,p); butterflies(S,p); S.gr.tuft(S,p,1905,1300,4); S.gr.tuft(S,p,2010,1306,9)
    S.post.update(bloom=.28,vig=.10,paper=.20,sat=1.05,expo=1.0,gain=(1.095,1.072,1.045))
