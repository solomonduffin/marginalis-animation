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
SW=[.375,1.625]                        # the two swings
W0,W1=1.875,3.5; STOP=-60              # she walks; where she stops, beside the painted place: the jug then stands in clear sky
JUG=3.625; LOOK=4.625; REST=5.0        # she lifts the jug; the red man sees her; his scythe comes up
BOY=5.5; LEAN=5.75; RAKE=6.0; SIT=6.5; FLY=6.75
def setup(S):
    S.o={k:v for k,v in json.load(open(D+'parts.json')).items()}
    for n in('red_scythe','red_blade','blu_scythe','blu_blade'): S.o['raw/'+n]=json.load(open(D+'raw/'+n+'.json'))['origin']
    for k in S.o: S.tex(D+k+'.png')
    S.fw={n:((1006-S.o['fly/w'+n][0])/(w:=cv2.imread(D+'fly/w'+n+'.png').shape)[1],(1052-S.o['fly/w'+n][1])/w[0]) for n in'ab'}
    S.src={}; S.wc={}
    for n in('red/armRw','red/armLw','right/armNw','woman/armw','woman/body','raker/all'):
        a=cv2.imread(D+n+'.png',-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; S.src[n]=a
    def part_of(n,m,p,d,r): a=S.src[n]; h,w=a.shape[:2]; X,Y=np.meshgrid(np.arange(w)+S.o[n][0],np.arange(h)+S.o[n][1]); d=np.array(d,float)/np.linalg.norm(d); S.src[m]=(a*np.clip(((X-p[0])*d[0]+(Y-p[1])*d[1])/r+.5,0,1)[...,None]).astype(np.float32); S.o[m]=S.o[n]
    part_of('red/armLw','red/foreLw',(1608,922),(-93,118),16); part_of('red/armRw','red/handR',(1282,1010),(-56,152),8)
    S.land=S.tex(PL+'land.png'); S.gr=grass22.build()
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
    u=ramp(t,4.6,7.2); far=np.clip((np.asarray(y,float)-660)/260,0,1); g=np.exp(-(((np.asarray(x,float)-lerp(1250,1700,u))/lerp(620,1000,u))**2)); return 1+far*g*lerp(0.,.10,u)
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
RK=swing(0,RA,(-3.5,-14, 1010,1336, 1352,1030, 8,.94),(-1,-2, 1150,1424, 1440,1016, -6,1.),(2,8, 1300,1452, 1500,1002, -18,1.03),(3.5,14, 1420,1444, 1582,992, -27,1.0),step2=(0,0,10,-11,2,-3))+[(3.375,RA,ease_io)]
RL=(-2.5,-8, 1306,1434, 1508,1009, -15,1.)      # at rest: the pole lies on his shoulder as it was painted, only steeper
RK=RK+[(REST,RA),(REST+.125,tuple(lerp(a,b,.3) for a,b in zip(RA,RL)),'hold'),(REST+.25,tuple(lerp(a,b,.75) for a,b in zip(RA,RL)),'hold'),(REST+.375,tuple(lerp(a,b,1.06) for a,b in zip(RA,RL)),'hold'),(REST+.5,RL,'hold')]
# second mower
BA=(0,0, 2643,1452, 2590,1040, 0,1.)
BK=swing(0,BA,(-3,-12, 2560,1492, 2548,1040, 16,.92),(1,-2, 2620,1490, 2584,1034, 8,1.),(4,8, 2700,1470, 2626,1022, -7,1.),(6.5,14, 2768,1438, 2660,1012, -22,.92),step2=(0,0,4,-13,3,-3))+[(3.375,BA,ease_io)]
BL=(-5,-6, 2712,1452, 2646,1040, -4,1.); BK=BK+[(LEAN+.125,BA),(LEAN+.25,tuple(lerp(a,b,.4) for a,b in zip(BA,BL)),'hold'),(LEAN+.375,tuple(lerp(a,b,.85) for a,b in zip(BA,BL)),'hold'),(LEAN+.5,BL,'hold')]
def red(S,p):
    a,dx,bx,by,gx,gy,bt,bl=keys(p,RK); z=zg(1380); Mt=jit(p,'red')@T(dx,0)@R(a,1480,1080); B0,G0=(1092,1380),(1400,1024); Ms=tool(B0,G0,(bx,by),(gx,gy)); I=np.linalg.inv(Mt); u=prog(p,REST,REST+.375)
    hR=ap(Ms,(1262,1052)); hL=ap(Ms,(1515,1036))
    for q in SW: u=max(u,keys(p,[(q+.375,0),(q+.5,.25,'hold'),(q+.625,.7,'hold'),(q+.75,1,'hold')]+([(q+1.125,1),(q+1.25,.35,'hold'),(q+1.375,0,'hold')] if q==SW[0] else [(q+1.5,1),(q+1.625,.45,'hold'),(q+1.75,0,'hold')])))
    hL=hL*(1-u)+(np.array([gx,gy])+[14,-2])*u      # his left hand slips from the grip to the pole
    jR=limb((1378,800),(1318,900),(1262,1052),ap(I,hR),1); jL=limb((1628,785),(1608,918),(1515,1036),ap(I,hL),-1,ws=(-45,92),kmin=.80)
    put(S,'red/legs',legs(dx,1400,330),z); put(S,'red/torso',Mt,z)
    if p<LOOK+.125:
        hd=Mt@R(keys(p,[(0,0),(SW[0],0),(SW[0]+.25,3),(SW[0]+.75,-3),(3.125,-3),(3.375,0),(LOOK,0),(LOOK+.001,-5,'hold')]),1520,750); put(S,'red/head',hd,z); lk=None
    else: lk=keys(p,[(LOOK+.125,(2,.97)),(LOOK+.25,(12,1.),'hold'),(LOOK+.375,(28,1.),'hold'),(LOOK+.5,(24,1.),'hold')]); lk=Mt@T(1507-1459,772-782)@R(lk[0],1459,782,1.14*lk[1],1.14)
    if lk is None: putw(S,'red/armLw',jL,Mt,z); putw(S,'red/armRw',jR,Mt,z); put(S,'red/hat',hd,z)
    else: put(S,'red/look',lk,z); putw(S,'red/armLw',jL,Mt,z); putw(S,'red/armRw',jR,Mt,z)
    pole(S,'red',Ms,(bx,by),bt,bl,z,(1092,1380)); putw(S,'red/foreLw',jL,Mt,z); putw(S,'red/handR',jR,Mt,z)
def pole(S,n,Ms,B,bt,bl,z,B0):
    put(S,'red/scythe' if n=='red' else 'raw/blu_scythe',Ms,z,shadow=.22,shadow_off=(3,5),shadow_blur=5); put(S,f'raw/{n}_blade',T(*B)@R(bt,0,0,bl,1)@T(-B0[0],-B0[1]),z,shadow=.3,shadow_off=(1,6),shadow_blur=5)
def second(S,p):
    a,dx,bx,by,gx,gy,bt,bl=keys(p,BK); z=zg(1430); Mt=jit(p,'sec')@T(dx,0)@R(a,2330,1000); B0,G0=(2643,1452),(2590,1040); Ms=tool(B0,G0,(bx,by),(gx,gy))
    far=ap(Ms,(2607,925)); pv=ap(Mt,(2528,943)); af=ang(far-pv)-ang((2607-2528,925-943)); ls=max(.7,math.dist(far,pv)/math.dist((2607,925),(2528,943))); Mf=T(*pv)@R(af)@T(-2528,-943)
    if ls>1.02: v=(far-pv)/np.linalg.norm(far-pv)*(ls-1)*81; Mf=T(*v)@Mf
    jN=limb((2475,845),(2520,985),(2572,1086),ap(np.linalg.inv(Mt),ap(Ms,(2572,1086))+[34,-2]),1,ws=(-20,60),we=30)      # the fist closes over the pole
    put(S,'right/legs',legs(dx,1440,360),z); put(S,'right/foreF',Mf,z); pole(S,'blu',Ms,(bx,by),bt,bl,z,B0); put(S,'right/torso',Mt,z)
    h=Mt@R(keys(p,[(0,0),(SW[0]+.25,-3),(SW[0]+.75,4),(3.125,3),(3.375,0)]),2400,775); u=p-LEAN; pr=T(2*2395,0)@np.diag([-1,1,1.]); nar=lambda k: R(0,2400,775,k,1)
    if u>=.5: h=Mt@R(5,2400,775)@pr
    elif u>=.375: h=Mt@R(9,2400,775)@nar(.92)@pr
    elif u>=.25: h=Mt@R(5,2400,775)@nar(.70)@pr
    elif u>=.125: h=Mt@R(-4,2400,775)@nar(.72)
    elif u>=0: h=Mt@R(-7,2400,775)
    put(S,'right/head',h,z); putw(S,'right/armNw',jN,Mt,z)
def woman(S,p):
    u=prog(p,W0,W1); n=int(round((p-W0)*8)); go=W0<=p<W1; x=lerp(-650,STOP,u)
    if p<W0: return
    y=150*(1-smooth(clamp((x+650)/420))); f=(n//2)%2 if go else 0; mid=n%2==1 and go; bob=-6 if mid else 0; rk=(1.4 if f else -1.4)*(1 if go else 0)
    z=zg(735); B=T(x,y+bob)@R(rk,1150,720); sa=T(x+(18 if f else -10)*go,y+(-10 if (mid and f) else 0)); sb=T(x+(-14 if f else 12)*go,y+(-10 if (mid and not f) else 0))
    put(S,'woman/shoeA',sa,z); put(S,'woman/shoeB',sb,z)
    sw=((-3.4 if f else 3.4)*(.4 if mid else 1)) if go else keys(p,[(W1,-3.6),(W1+.125,-3.2,'hold'),(W1+.25,1.2,'hold'),(W1+.375,0,'hold')])      # the skirt swings against the step
    a1,a2=keys(p,[(JUG,(9,-6)),(JUG+.125,(-22,-14),'hold'),(JUG+.25,(-56,-30),'hold'),(JUG+.375,(-86,-52),'hold'),(JUG+.5,(-102,-66),'hold'),(JUG+.625,(-96,-60),'hold')]) if p>=JUG else (0,0)
    sg=(5 if f else -5)*go if p<W1 else 0; js=[dict(p=(1192,390),n=(.26,.966),c=(-6,16),a=a1+sg),dict(p=(1207,440),n=(.2,.98),c=(-15,15),a=a2)]; h=fwd(np.array([1217.,499.]),js); g=ap(B,h); up=p>=JUG
    jr=sg*1.2-6 if not up else keys(p,[(JUG,-10),(JUG+.25,-14,'hold'),(JUG+.375,-6,'hold'),(JUG+.5,9,'hold'),(JUG+.625,3,'hold'),(JUG+.75,6,'hold'),(JUG+.875,4,'hold')])
    put(S,'woman/loaves',B,z); jg=lambda: put(S,'woman/jug2',T(*g)@R(jr)@np.diag([.94,.94,1])@T(-1215,-499),z)
    putw(S,'woman/body',[dict(p=(1145,478),n=(0,1.),c=(0,300),a=sw)],B,z); jg(); putw(S,'woman/armw',js,B,z)
def cart(S,p):
    z=zg(1440); put(S,'hay/hay',z=z)
    # the forkful: up, taken with both hands, pulled in and pressed down; the hands stay on it; later he lets himself down behind it
    up=keys(p,[(.5,0),(.75,1,ease_out)]); tk=keys(p,[(1.375,0),(1.625,1,ease_io)]); si=keys(p,[(SIT,0),(SIT+.125,.22,'hold'),(SIT+.25,.6,'hold'),(SIT+.375,1.06,'hold'),(SIT+.5,1,'hold')])
    M=jit(p,'man')@T(5*si,60*si)@R(-9*tk+7*si,262,450); pr=keys(p,[(2.25,0),(2.375,1),(2.5,0),(2.625,1),(2.75,0)]); ar=keys(p,[(.5,11),(.75,0,ease_out),(1.0,0),(1.125,6),(1.375,6),(1.625,17,ease_io)])+7*pr-26*si
    put(S,'man/legs',T(0,62*si),z); put(S,'man/body',M,z)
    if si>0: put(S,'hay/front',z=z)
    dn=1-up; bm=T(34*dn-46*tk,96*dn+22*tk+5*pr)@R(16*dn-15*tk,555,500)
    look=keys(p,[(0,0),(1.625,0),(1.875,-5,ease_io),(SIT,-5),(SIT+.5,-10,ease_io)]); S.gr.tail(S,p,z); on=p>=1.0
    if not on: put(S,'man/arms',M@R(ar,330,345),z)
    put(S,'hay/fork2',boyarm(p)[1],zg(1200)); put(S,'hay/bundle',bm,z)      # the prongs are in the hay until he takes it off them
    if on: put(S,'man/arms',M@R(ar,330,345),z)
    put(S,'man/head',M@R(look,318,308),z)
    return bm
def boyarm(p):
    up=keys(p,[(.5,0),(.75,1,ease_out)]); dw=keys(p,[(1.75,0),(2.0,1,ease_io)]); a=-24*(1-up)-30*dw; A=R(a,738,758); d=ap(A,(632,672))-np.array([632,672]); return A,T(*d)@T(14*(1-up)+18*dw,42*(1-up)+58*dw)@R(4*(1-up)+7*dw,632,672)
def boy(S,p,bm):
    z=zg(1200); put(S,'boy/arm',boyarm(p)[0],z); put(S,'boy/body2',z=z)
    u=p-BOY; h=np.eye(3) if u<0 else R(-4,772,715)@R(0,772,715,.72,1) if u<.125 else R(-4,772,715)@R(0,772,715,-.74,1) if u<.25 else R(-7,772,715)@R(0,772,715,-1,1) if u<.375 else R(-4,772,715)@R(0,772,715,-1,1)
    put(S,'boy/head2',h,z)
def horses(S,p):
    z=zg(1440); q=keys(p,[(0,0),(.25,-3.2,'hold'),(.5,0,'hold'),(.875,-3.2,'hold'),(1.125,0,'hold'),(2.0,-3.2,'hold'),(2.25,0,'hold'),(2.625,-3.2,'hold'),(2.875,0,'hold'),(4.0,-3.2,'hold'),(4.25,0,'hold'),(5.0,-3.2,'hold'),(5.25,0,'hold')]); put(S,'hay/horses',z=z); put(S,'hay/head',R(q,775,1010),z)
def raker(S,p):
    z=zg(880); a=keys(p,[(0,0),(1.125,0),(1.375,1.8),(1.75,1.8),(2.0,0),(2.5,0),(2.75,1.8),(3.25,1.8),(3.5,0),(4.0,0),(4.25,1.8),(4.75,1.8),(5.0,0)]); M=R(a,2850,890); hd=keys(p,[(RAKE,0),(RAKE+.125,5,'hold'),(RAKE+.25,13,'hold'),(RAKE+.375,17,'hold'),(RAKE+.5,15,'hold')])
    put(S,'raker/rake',T(a*7,-a)@M,z); putw(S,'raker/all',[dict(p=(2812,492),n=(-.35,-.937),c=(-14,26),a=hd)],M,z)
def butterflies(S,p):
    """two of them get up out of the mown grass, turn round each other once and sit down on the tips of the grass"""
    if p<FLY: return
    q=p-FLY
    for i,(ks,n) in enumerate((([(0,(1905,1235)),(.25,(1880,1120)),(.5,(1950,1010)),(.75,(2030,985)),(1.,(2010,1085)),(1.125,(1978,1170)),(1.25,(1962,1196))],'a'),([(.125,(2010,1250)),(.375,(2030,1115)),(.625,(1935,985)),(.875,(1880,1050)),(1.,(1846,1130)),(1.125,(1828,1196)),(1.25,(1822,1216))],'b'))):
        if q<ks[0][0]: continue
        x,y=keys(q,ks,ease_io); x1,y1=keys(q+.125,ks,ease_io); land=q>=ks[-1][0]; k=int(round(p*8))+i; f=(1.,.42,.86,.28)[k%4] if not land else ((.34,.34,.34,.55,.8,.55)[(k+3*i)%6]); y+=0 if land else (0,-9,2,8)[k%4]
        z=zg(1240); sc=.42 if i else .45; r=((-14,12)[i] if land else max(-50,min(50,(x1-x)*.55))); X,Y=(x-CX)*KS,(y-CY)*KS; t=(1.02,1.01,.97)
        for s_ in(1,-1): S.sprite(D+'fly/w'+n+'.png',X,Y,scale=sc,sx=f*s_,rot=r,anchor=(S.fw[n]),z=z,tint=t if s_>0 else tuple(v*.88 for v in t))
        S.sprite(D+'fly/body.png',X,Y,scale=sc*.9,rot=r,anchor=(.5,.42),z=z)
def draw(S,t):
    p=step(t); e=smoother(prog(t,.3,DUR-.3)); S.camera(x=lerp(-4,-13,e),y=lerp(3,7,e),z=lerp(0,36,e))
    ground(S,t); S.gr.flowers(S,p,1.); raker(S,p); woman(S,p); bm=cart(S,p); boy(S,p,bm); horses(S,p)
    S.gr.back(S,p); red(S,p); second(S,p); S.gr.front(S,p); butterflies(S,p)
    S.post.update(bloom=.28,vig=.10,paper=.20,sat=1.05,expo=1.0,gain=(1.054,1.045,1.055))
