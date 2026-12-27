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
from grass22 import RS,BS              # the moments at which a blade starts to go through the grass: the red man, the second man, half a cycle apart
STAND,WIPE,WAVE,BENT=4.125,4.5,5.25,7.0      # red alone stands up, looks to the woman, wipes his brow, lifts his hand to her; bends down again at BENT; his next stroke is RS[-1]
W0,W1=1.0,3.375; STOP=-150             # she walks; where she stops, beside the painted place: the flask then hangs in clear sky
JUG=3.5; W2=5.75                       # she lifts the flask and beckons with it; he has answered, so she comes
HARE=5.5                               # two ears come up out of the uncut grass between the men; it leaps at 5.875 and runs away to the left
TOSS=6.5                               # the grey throws up its head
FLY=2.0                                # two butterflies where the grass has fallen
def setup(S):
    S.o={**json.load(open(D+'parts.json')),**json.load(open(D+'parts3v.json')),**json.load(open(D+'parts4.json'))}
    for n in('red_scythe','red_blade','blu_scythe','blu_blade'): S.o['raw/'+n]=json.load(open(D+'raw/'+n+'.json'))['origin']
    for k in S.o: S.tex(D+k+'.png')
    S.fw={n:((1006-S.o['fly/w'+n][0])/(w:=cv2.imread(D+'fly/w'+n+'.png').shape)[1],(1052-S.o['fly/w'+n][1])/w[0]) for n in'ab'}
    S.src={}; S.wc={}
    for n in('woman/armdn','red/armRw','red/armLw','right/armNw','woman/body','hay/bhead','hay/head','raker/all'):
        a=cv2.imread(D+n+'.png',-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; S.src[n]=a
    def part_of(n,m,p,d,r): a=S.src[n]; h,w=a.shape[:2]; X,Y=np.meshgrid(np.arange(w)+S.o[n][0],np.arange(h)+S.o[n][1]); d=np.array(d,float)/np.linalg.norm(d); S.src[m]=(a*np.clip(((X-p[0])*d[0]+(Y-p[1])*d[1])/r+.5,0,1)[...,None]).astype(np.float32); S.o[m]=S.o[n]
    part_of('red/armLw','red/foreLw',(1608,922),(-93,118),16); part_of('red/armRw','red/handR',(1282,1010),(-56,152),8)
    for n in('look','leap','reach','land','gath','push'): S.tex(D+'hare4/'+n+'.png')
    S.land=S.tex(PL+'land3.png'); S.gr=grass22.build()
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
    """the shadow of one cloud goes over the meadow from left to right (1 to 7 s); behind it the sun is a little warmer"""
    x=np.asarray(x,float); y=np.asarray(y,float); c=lerp(-500,4300,prog(t,.2,7.6))-(y-900)*.5; d=(x-c)/620; far=np.clip((y-330)/120,0,1); sh=np.exp(-np.abs(d)**3); return 1+far*(-.17*sh+.05*np.clip(-d,0,1))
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
def cyc(S0,rest,W,M1,M2,E,step=(0,0),start=None):
    """endless mowing: one round is 1.5 s. The blade is back for three poses, goes through the grass in three, hangs for two, comes home in a low arc. Each round he stands a little farther in (step)"""
    k=[]; q=lambda v,i,f=1.: tuple(a+(step[j]*i*f if j<len(step) else 0) for j,a in enumerate(v)); mid=lambda a,b,u,up=0: tuple(lerp(x,y,u)-(up if j==3 else 0) for j,(x,y) in enumerate(zip(a,b)))
    for i,s in enumerate(S0):
        w,e,n=q(W,i),q(E,i),q(W,i+1); k+=[(s-.25,w,'hold'),(s-.125,mid(w,q(M1,i),-.12),'hold'),(s,q(M1,i),'hold'),(s+.125,q(M2,i),'hold'),(s+.25,e,'hold'),(s+.375,mid(e,q(M2,i),-.10),'hold'),(s+.5,mid(e,n,.12,4),'hold'),(s+.625,mid(e,n,.34,14),'hold'),(s+.75,mid(e,n,.60,18),'hold'),(s+.875,mid(e,n,.84,10),'hold'),(s+1.,mid(e,n,1.04),'hold'),(s+1.125,n,'hold')]
    return k
mix=lambda a,b,k: tuple(lerp(u,v,k) for u,v in zip(a,b))
# red mower: torso turn, shift x, heel x y, grip x y, blade turn, blade length, how far he stands up, how far the left hand has slipped along the pole
RW=(-3.5,-14, 1010,1340, 1352,1030, 8,.94, 3, 0); RE=(3.5,14, 1420,1452, 1582,992, -27,1.0, 0, 1)
RL=(1.5,-14, 1376,1442, 1534,990, -20,1., 26, 1)      # he stands up and leans on the pole
RK=cyc(RS[:3],None,RW,(-1,-2, 1150,1432, 1440,1016, -6,1., 0, .25),(2,8, 1300,1458, 1500,1002, -18,1.03, 0, .7),RE,step=(0,0,4,-9,1,-3)); RK=[k for k in RK if k[0]<STAND]; _a=RK[-1][1]
RK+=[(STAND+.125*i,mix(_a,RL,f),'hold') for i,f in enumerate((.2,.6,1.06,1.))]
_s=lambda a,dx,up: tuple((a,dx,*RL[2:8],up,1)); RK+=[(6.125,_s(5,10,44),'hold'),(6.25,_s(7,20,52),'hold'),(6.375,_s(5,12,36),'hold'),(6.5,_s(1,-10,28),'hold'),(6.625,_s(-1,-20,24),'hold')]      # the hare runs by at his foot: he starts back
_n=cyc([RS[3]],None,RW,(-1,-2, 1150,1432, 1440,1016, -6,1., 0, .25),(2,8, 1300,1458, 1500,1002, -18,1.03, 0, .7),RE); RK+=[(BENT+.125*i,mix(RL,RW,f),'hold') for i,f in enumerate((.15,.5,.85))]+[(a,tuple(x+(-18 if j==3 else 0) for j,x in enumerate(b)),c) for a,b,c in _n if a>=BENT+.375]
# second mower: torso turn, shift x, heel x y, -, -, blade turn, blade length, how far he stands up. The far hand keeps its painted place at the pole
BK=cyc(BS,None,(-4,-16, 2536,1478, 0,0, 18,.92, 3),(1,-2, 2620,1490, 0,0, 8,1., 0),(4,12, 2690,1474, 0,0, -7,1., 0),(6.5,22, 2736,1450, 0,0, -20,.96, 0),step=(0,0,2,-5,0,0))
def legs(dx,foot,h,up=0): k=1+up/h; return np.array([[1,-dx/h,dx*foot/h],[0,k,foot*(1-k)],[0,0,1.]])   # the feet stand, the hips go along and up
def nod(p,S0,a,b):
    """the head goes with the blade: a when it is back, b when it is through"""
    u=min([(p-s) for s in S0 if p-s>=-.5] or [9]); return a if u<0 else lerp(a,b,min(1,(u+.125)/.375)) if u<.5 else lerp(b,a,min(1,(u-.5)/.5)) if u<1.2 else a
def red(S,p):
    a,dx,bx,by,gx,gy,bt,bl,up,u=keys(p,RK); n=sum(p>=s+.75 for s in RS[:3]); adv=T(3*n,-5*n); z=zg(1380); Mt=adv@jit(p,'red')@T(dx,-up)@R(a,1480,1080); B0,G0=(1092,1380),(1400,1024); Ms=tool(B0,G0,(bx,by),(gx,gy)); I=np.linalg.inv(Mt)
    hR=ap(Ms,(1262,1052)); hL=ap(Ms,(1515,1036)); hL=hL*(1-u)+(np.array([gx,gy])+[14,-2])*u      # his left hand slips from the grip to the pole
    st=prog(p,STAND,STAND+.25)*(1-prog(p,BENT,BENT+.375)); hd=lerp(nod(p,RS,3,-3),keys(p,[(0,0),(STAND+.125,8,'hold'),(WIPE+.125,3,'hold'),(WIPE+.25,-5,'hold'),(WIPE+.5,-1,'hold'),(WIPE+.625,-6,'hold'),(WAVE,8,'hold'),(5.875,2,'hold'),(6.,10,'hold'),(6.25,3,'hold'),(6.375,-5,'hold'),(6.5,-11,'hold'),(6.875,-8,'hold')]),st)
    hx=keys(p,[(0,0),(6.,8,'hold'),(6.25,0,'hold'),(6.5,-9,'hold'),(BENT,-5,'hold')])*st
    H=Mt@T(hx,0)@R(hd,1520,750)@T(-5*st,0)      # the painter's head and hat, one piece; it only tilts
    # the free arm: up before the breast, over the brow and back, then out to the side to the woman, and down to the grip. Poses in the frame of the body
    q=keys(p,[(0,(0,0,0)),(WIPE,(1,1312,968),'hold'),(WIPE+.125,(2,1436,826),'hold'),(WIPE+.25,(2,1470,716),'hold'),(WIPE+.375,(2,1512,708),'hold'),(WIPE+.5,(2,1552,714),'hold'),(WIPE+.625,(2,1500,708),'hold'),(WAVE,(2,1330,700),'hold'),(WAVE+.125,(2,1238,682),'hold'),(WAVE+.25,(2,1220,708),'hold'),(WAVE+.375,(2,1242,680),'hold'),(WAVE+.5,(2,1224,704),'hold'),(WAVE+.625,(2,1222,846),'hold'),(WAVE+.75,(0,0,0),'hold')]); tR=ap(I,hR)
    if q[0]>0: tR=np.array(q[1:3],float)
    jL=limb((1628,785),(1608,918),(1515,1036),ap(I,hL),-1,ws=(-45,92),kmin=.80); H2=H@(T(0,-9)@R(-3,1520,690) if q[0]==2 and p<WAVE else np.eye(3))      # the sleeve pushes the hat up a little
    put(S,'red/torso2',Mt,z); put(S,'red/head4',H,z); putw(S,'red/armLw',jL,Mt,z); up2=lambda: (put(S,'red/armR',U,z),put(S,'red/foreR',F,z))
    if q[0]==2: U,F=arm((1378,800),(1318,900),(1262,1052),ap(Mt,tR),Mt,-1)
    else: putw(S,'red/armRw',jR:=limb((1378,800),(1318,900),(1262,1052),tR,1),Mt,z)
    put(S,'red/hat2',H2,z); q[0]==2 and up2()
    pole(S,'red',Ms,(bx,by),bt,bl,z,(1092,1380)); putw(S,'red/foreLw',jL,Mt,z)
    if q[0]==0: putw(S,'red/handR',jR,Mt,z)
def redlegs(S,p):
    """behind the grass that still stands: the rear leg goes down into it"""
    dx,up=(lambda k:(k[1],k[8]))(keys(p,RK)); n=sum(p>=s+.75 for s in RS[:3]); z=zg(1380); put(S,'red/legs4',T(3*n,-5*n)@legs(dx,1400,330,up),z); put(S,'grass/leg',z=z); S.gr.shin(S,p)
def pole(S,n,Ms,B,bt,bl,z,B0):
    put(S,'red/scythe' if n=='red' else 'raw/blu_scythe',Ms,z,shadow=.22,shadow_off=(3,5),shadow_blur=5); put(S,f'raw/{n}_blade',T(*B)@R(bt,0,0,bl,1)@T(-B0[0],-B0[1]),z,shadow=.3,shadow_off=(1,6),shadow_blur=5)
def second(S,p):
    a,dx,bx,by,_,_,bt,bl,up=keys(p,BK); n=sum(p>=v+.75 for v in BS); adv=T(2*n,-4*n); z=zg(1430); Mt=adv@jit(p,'sec')@T(dx,-up)@R(a,2330,1000); B0,F0=(2643,1452),(2607,925); Ms=tool(B0,F0,(bx,by),ap(Mt,F0))
    jN=limb((2475,845),(2520,985),(2572,1086),ap(np.linalg.inv(Mt),ap(Ms,(2572,1086))+[34,-2]),1,ws=(-20,60),we=30)      # the fist closes over the pole
    put(S,'right/legs',adv@legs(dx,1440,360,up),z); put(S,'right/foreF',Mt,z); pole(S,'blu',Ms,(bx,by),bt,bl,z,B0); put(S,'right/torso2',Mt,z)
    put(S,'right/head',Mt@R(nod(p,BS,-4,5),2400,775),z); putw(S,'right/armNw',jN,Mt,z)
def woman(S,p):
    """along the fence and then down into the meadow, nearer and larger; stops, lifts the flask, beckons; when he has lifted his hand to her she comes on"""
    if p<W0+.125: return
    n=int(round((p-W0)*8)); go1=p<W1; go2=p>=W2; go=go1 or go2; N=int(round((W1-W0)*8)); xs=[-640,-600,-566,-532]; x=xs[n] if n<4 else lerp(-532,STOP,(n-3)/(N-3)) if go1 else STOP; y=(165,112,62,22)[n] if n<4 else 0
    if go2: n=int(round((p-W2)*8))+1; x+=8*n
    dr=62*smooth(prog(p,1.5,W1))+34*prog(p,W2,DUR); y+=dr; k=1+.0019*dr; z=zg(735+dr); fx=dict(contrast=1.14,sat=1.16,bright=.97)
    f=(n//2)%2 if go else 0; mid=n%2==1 and go; bob=-11 if mid else 0; rk=(3.2 if f else -2.2)*(1 if go else 0)
    W=T(x,y)@T(1150,735)@np.diag([k,k,1.])@T(-1150,-735); B=W@T(0,bob)@R(rk,1150,720); sa=W@T((26 if f else -16)*go,-14 if (mid and f) else 0); sb=W@T((-20 if f else 18)*go,-14 if (mid and not f) else 0)
    put_=lambda nm,M: put(S,nm,M,z,**fx)
    S.sprite_m(D+'hare/shadow.png',K@W@T(1048,712)@np.diag([.82,.62,1.]),z=z,opacity=.5)
    put_('woman/shoeA',sa); put_('woman/shoeB',sb)
    sw=((-9. if f else 7.)*(.3 if mid else 1)) if go else keys(p,[(W1,-6.),(W1+.125,-4.,'hold'),(W1+.25,2.4,'hold'),(W1+.375,-1.,'hold'),(W1+.5,0,'hold')])      # the skirt swings against the step
    putw(S,'woman/body',[dict(p=(1145,478),n=(0,1.),c=(0,300),a=sw)],B,z,**fx); FL=lambda h,r: B@T(*h)@R(r)@np.diag([1.22,1.22,1.])@T(-1218,-502)
    if p<JUG+.25 or p>=W2-.25:      # the arm hangs, goes out to the side; afterwards it comes down the same way
        out=JUG+.125<=p<JUG+.25 or W2-.25<=p<W2-.125; half=JUG<=p<JUG+.125 or W2-.125<=p<W2; sg=(6 if f else -5)*go; a1,a2=(-34,-26) if out else (8,4) if half else (sg,0); js=[dict(p=(1192,392),n=(.26,.966),c=(-6,16),a=a1),dict(p=(1210,440),n=(.2,.98),c=(-15,15),a=a2)]; h=fwd(np.array([1216.,499.]),js); jr=16 if out else -10 if half else sg*1.6
        put_('woman/flask',FL(h,jr)); putw(S,'woman/armdn',js,B,z,**fx)
    else:      # up, and then to and fro: come!
        r,jr=keys(p,[(JUG+.25,(62,20)),(JUG+.375,(38,14),'hold'),(JUG+.5,(20,6),'hold'),(JUG+.625,(12,-6),'hold'),(JUG+.75,(15,2),'hold')])
        if p>=JUG+.875: q=int(round((p-JUG-.875)*8))%8; r+=(8,24,34,24,8,-4,-6,0)[q]; jr+=(-10,-16,-6,12,16,6,-8,-4)[q]      # come!
        if W2-.375<=p: r=62
        M=R(r,1192,400); h=ap(M,(1224,309)); put_('woman/flask',FL(h,jr)); put_('woman/armup',B@M)
# ---------------------------------------------------------------- hay goes up: one forkful every 2.5 s, boy and cart together
CYC=2.5; PH=.5                         # at the first picture the fork is already on its way up
#      time  arm of the boy, turn of the fork, man's back, man's arms, taken (0 fork, 1 cart), pressed down
CK=[(0,(-52,-96,3,9,0,0)),(.125,(-45,-78,3,9,0,0),'hold'),(.25,(-32,-50,2,10,0,0),'hold'),(.375,(-17,-22,1,10,0,0),'hold'),(.5,(-5,-5,0,6,0,0),'hold'),(.625,(1,2,0,0,0,0),'hold'),(.75,(0,0,0,0,0,0),'hold'),(1.,(0,0,-2,6,.15,0),'hold'),(1.125,(-3,2,-5,11,.55,0),'hold'),(1.25,(-9,5,-9,17,1,0),'hold'),(1.375,(-17,2,-8,20,1,.3),'hold'),(1.5,(-28,-14,-3,24,1,.7),'hold'),(1.625,(-38,-38,3,22,1,1),'hold'),(1.75,(-47,-66,6,18,1,1.),'hold'),(1.875,(-54,-92,2,12,1,1.15),'hold'),(2.,(-58,-108,5,18,1,1.3),'hold'),(2.125,(-60,-114,1,11,1,1.4),'hold'),(2.25,(-59,-110,4,15,1,1.4),'hold'),(2.375,(-56,-104,3,10,1,1.4),'hold')]
def hayp(p): q=(p+PH)%CYC; return keys(q,CK)
def forkm(a,f): A=R(a,738,758); d=ap(A,(632,672)); return A,T(*(d-np.array([632,672])))@R(f,632,672)
def cart(S,p):
    z=zg(1440); a,f,mb,ma,tk,pr=hayp(p); A,F=forkm(a,f); M=jit(p,'man')@R(mb,262,450)
    if tk>=1 and pr>=.3: put(S,'hay/bundle',T(-74-62*pr,22+64*pr)@R(-15-14*pr,555,500),z)      # it is pressed into the heap: the heap hides it
    put(S,'hay/hay',z=z); put(S,'man/legs',z=z); put(S,'man/body',M,z); on=tk>0
    if not on: put(S,'man/arms',M@R(ma,330,345),z)
    put(S,'hay/fork2',F,zg(1200))
    if tk<1 or pr<.3: put(S,'hay/bundle',F@T(0,0) if tk==0 else T(-46*tk,22*tk)@R(-15*tk,555,500),z)
    elif pr<1: put(S,'hay/bundle',T(-74-62*pr,22+64*pr)@R(-15-14*pr,555,500),z)
    if on: put(S,'man/arms',M@R(ma,330,345),z)
    put(S,'man/head',M@R(mb*-.4,318,308),z)
def boy(S,p):
    a,f,*_=hayp(p); z=zg(1200); put(S,'boy/arm',forkm(a,f)[0],z); b=R(a*.06,770,900); put(S,'boy/body2',z=z); put(S,'boy/head2',R(-a*.10-3,772,715),z)
def horses(S,p):
    z=zg(1440); put(S,'hay/horses4',z=z)
    # the bay lowers its head, shakes it once, looks after the hare
    b=keys(p,[(0,2),(.5,5,'hold'),(.625,8,'hold'),(.875,6,'hold'),(1.125,9,'hold'),(1.75,7,'hold'),(2.,2,'hold'),(2.125,-2,'hold'),(2.75,0,'hold'),(2.875,4,'hold'),(3.375,8,'hold'),(3.5,10,'hold'),(4.,7,'hold'),(4.25,9,'hold'),(4.75,5,'hold'),(4.875,1,'hold'),(5.5,-1,'hold'),(6.5,-4,'hold'),(6.625,-7,'hold'),(7.25,-5,'hold'),(7.5,-1,'hold'),(7.75,4,'hold'),(8.125,7,'hold')])
    # the grey crops the grass in small tugs, throws up its head when the hare goes by, comes down again
    g=(0,-2.4,-3.6,-1.2,0,1.6,2.4,0,0,-3.2)[int(round(p*8))%10]; g=keys(p,[(TOSS-.125,g),(TOSS,-20,'hold'),(TOSS+.125,-44,'hold'),(TOSS+.25,-52,'hold'),(TOSS+.375,-47,'hold'),(TOSS+.5,-43,'hold'),(TOSS+.625,-32,'hold'),(TOSS+.75,-17,'hold'),(TOSS+.875,-7,'hold'),(TOSS+1.,-2,'hold'),(TOSS+1.125,g,'hold')]) if p>=TOSS else g
    kn=1-.34*max(0,min(1,(-g-6)/40))      # the neck comes towards us when it goes up, so it is drawn shorter
    putw(S,'hay/head',[dict(p=(790,1030),n=(.12,.99),c=(-10,110),a=g*.72,k=kn,ax=(.12,.99),L=210.),dict(p=(815,1190),n=(.1,.99),c=(-40,50),a=g*.14)],None,z)
    putw(S,'hay/bhead',[dict(p=(345,1070),n=(.97,.05),c=(-10,130),a=b*1.05),dict(p=(500,1010),n=(.75,.6),c=(-30,60),a=b*.8)],None,z)
def raker(S,p):
    """one long pull every 1.25 s: she leans out, draws the rake home, lifts it"""
    z=zg(880); q=int(round(p*8))%10; a,l=((-6,0),(-10,0),(-10,0),(-6,0),(0,0),(6,0),(8,0),(7,-14),(2,-22),(-3,-10))[q]
    js=[dict(p=(2850,720),n=(0,-1.),c=(-60,90),a=a)]; h=fwd(np.array([2722.,650.]),js)-np.array([2722.,650.]); put(S,'raker/rake',T(h[0]*1.15,h[1]*.4+l)@R(-a*.8+l*.4,2722,650)@T(2700,690)@np.diag([.62,.62,1])@T(-2700,-690),z); putw(S,'raker/all',js,None,z)
# ---------------------------------------------------------------- the hare: three bounds from the uncut grass to under the horses' noses
#     pose, x and y of its middle in P. It leaves the grass behind the second man, passes before red, before the horses
HK=[('look',2160,1432),('look',2154,1366),('look',2154,1360),('leap',2050,1290),('reach',1830,1330),('land',1650,1408),('gath',1500,1376),('push',1375,1374),('reach',1190,1356),('land',1015,1408),('gath',870,1376),('push',745,1374),('reach',565,1356),('land',385,1408),('gath',235,1376),('push',95,1374),('reach',-90,1356)]
LEAP=HARE+.375
def harepos(p): i=int(round((p-HARE)*8)); return HK[i] if 0<=i<len(HK) else None
def hare(S,p,inside):
    """inside: it still sits in the grass, the nearest row stands before it"""
    h=harepos(p)
    if not h or (h[1]>1900)!=inside: return
    n,x,y=h; z=zg(1430); k=.80
    if not inside: w,o,sy=(330,.62,.62) if n in('land','gath','push') else (270,.36,.5); S.sprite_m(D+'hare/shadow.png',K@T(x-w/2,1506-32*sy)@np.diag([w/256,sy,1.]),z=z,opacity=o)
    S.sprite_m(D+'hare4/'+n+'.png',K@T(x,y)@np.diag([k,k,1.])@T(-355,-395),z=z)
    if not inside and n!='reach': S.gr.feet(S,p,x,1504)
def butterflies(S,p):
    """two of them get up out of the mown grass, turn round each other once and sit down on the tips of the grass"""
    if p<FLY: return
    q=p-FLY
    for i,(ks,n) in enumerate((([(0,(1905,1262)),(.25,(1880,1120)),(.5,(1950,1010)),(.75,(2030,985)),(1.,(2010,1085)),(1.125,(1978,1170)),(1.25,(1962,1196)),(3.625,(1962,1196)),(3.875,(1990,1080)),(4.5,(2070,970)),(4.75,(2110,900)),(5.,(2050,930)),(5.25,(2100,1040)),(5.5,(2150,1130)),(5.625,(2156,1170))],'a'),([(.125,(2010,1272)),(.375,(2030,1115)),(.625,(1935,985)),(.875,(1880,1050)),(1.,(1846,1130)),(1.125,(1828,1196)),(1.25,(1822,1216)),(3.5,(1822,1216)),(3.75,(1860,1090)),(4.375,(1950,1010)),(4.625,(2010,900)),(4.875,(2110,880)),(5.125,(2040,1010)),(5.375,(1990,1120)),(5.5,(1984,1158))],'b'))):
        if q<ks[0][0]: continue
        x,y=keys(q,ks,ease_io); x1,y1=keys(q+.125,ks,ease_io); land=q>=ks[-1][0] or math.dist((x,y),(x1,y1))<1; k=int(round(p*8))+i; f=(.16,.3)[int(round((q-ks[0][0])*8))] if q-ks[0][0]<.2 else (1.,.42,.86,.28)[k%4] if not land else ((.34,.34,.34,.55,.8,.55)[(k+3*i)%6]); y+=0 if land else (0,-9,2,8)[k%4]
        z=zg(1240); sc=.42 if i else .45; r=((-14,12)[i] if land else max(-50,min(50,(x1-x)*.55))); X,Y=(x-CX)*KS,(y-CY)*KS; t=(1.02,1.01,.97)
        for s_ in(1,-1): S.sprite(D+'fly/w'+n+'.png',X,Y,scale=sc,sx=f*s_,rot=r,anchor=(S.fw[n]),z=z,tint=t if s_>0 else tuple(v*.88 for v in t))
        S.sprite(D+'fly/body.png',X,Y,scale=sc*.9,rot=r,anchor=(.5,.42),z=z)
def rows(S,p):
    """his painted grass, still standing: piece after piece goes where the blade has passed"""
    for w,S0,n in(('r',RS,4),('b',BS,6)):
        yield w,[(i,k) for i in range(n)[::-1] for k in range(3) if p<S0[i]+k/8-1e-6]
def stand(S,p,w):
    for i,k in dict(rows(S,p))[w]: put(S,f'grass/{w}{i}_{k}',sway(p,i+k),zg(1330))
def sway(p,k): return np.array([[1,.012*math.sin(p*2.1+k*1.7),-.012*math.sin(p*2.1+k*1.7)*1440],[0,1,0],[0,0,1.]])
def draw(S,t):
    p=step(t); e=smoother(prog(t,.3,DUR-.3)); S.camera(x=lerp(-4,-13,e),y=lerp(3,7,e),z=lerp(0,36,e))
    ground(S,t); S.gr.flowers(S,p,1.); raker(S,p); woman(S,p); cart(S,p); boy(S,p); horses(S,p)
    S.gr.back(S,p)
    for i in range(4):
        if i==3: hare(S,p,True)
        put(S,f'grass/n{i}',sway(p,i+9),zg(1330))
    if harepos(p) and harepos(p)[1]>1900: S.gr.fringe(S,p//.25,grass22.HX,1446,150,80,(60,112))
    S.gr.mid(S,p); S.gr.front(S,p,'red','lying'); redlegs(S,p); stand(S,p,'r'); S.gr.front(S,p,'red','up'); red(S,p); S.gr.front(S,p,'red','over')
    S.gr.front(S,p,'sec','lying'); stand(S,p,'b'); S.gr.front(S,p,'sec','up'); second(S,p); S.gr.front(S,p,'sec','over'); butterflies(S,p); S.gr.burst(S,p,LEAP); hare(S,p,False)
    S.post.update(bloom=.28,vig=.10,paper=.20,sat=1.05,expo=1.04,gain=(1.095,1.072,1.045))
