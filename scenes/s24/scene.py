"""s24 Winter, dusk. Simon Bening, Gathering Twigs (Getty Ms. 50 verso, CC0). The picture itself, cut in layers; bake.py and bake2.py make the layers.
X, Y below are pixels of the scan. One scene group is painted by daylight, a second group holds the snow that lies (as an order: who turns white first); one shader puts them together and lets the evening come."""
import json,math
from kit import *
import numpy as np, skia, cv2
DUR=11.; P='assets/plates/s24/'; C='assets/cut/s24/'; K=1920/4150.; CX,CY=2415.,1451.; F=1600.
X0,Y0,X1,Y1=290,268,4552,2640
sx=lambda X:(X-CX)*K
sy=lambda Y:(Y-CY)*K
_Z=[(0,2600),(950,2600),(1150,2100),(1400,1500),(1700,850),(1900,480),(2000,360),(2400,60),(2560,0),(2900,-90)]
def zy(Y): return float(np.interp(Y,[a for a,_ in _Z],[b for _,b in _Z]))      # how far away the ground is at the height Y of the picture
# ---- when (seconds)
UP=.375; HIT=.625; LEAF=.5; DOWN=1.125; FIRST=1.5; HAND=1.75; LAND=2.25; CLOSE=3.5; LAY=3.625; TURN=3.875; GO2=4.125; NOTICE=4.375; LIFT=4.75; UPSH=5.25; BACK=5.375; FACE=5.5; GOB=5.625; GOR=5.75; WIN=5.25
MANIN=4.75; LAMP=6.25; OPEN=7.375; INB=7.75; INR=8.375; SHUT=8.625; FAR2=8.625; FAR3=8.875; BOAT=6.75
def lin(u): return u
def lampa(p): return [.26,.46,.66,.84,1.][min(4,int(round((p-LAMP)*8)))] if p>=LAMP else 0.      # the wick catches and grows, half a second
def dusk(p): return keys(p,[(0,0.),(1.5,0.),(3.4,.13),(5.6,.46),(7.5,.82),(9.1,1.)],ease=lin)      # the snow cloud takes the light first, then the evening comes; a little with every pose
def lying(p): return keys(p,[(0,0.),(3.2,0.),(4.3,.15),(5.6,.32),(7.,.50),(8.8,.66),(11,.72)],ease=lin)
def setup(S):
    for n in('bg2','ltree','oak','house','house_open','room','doorlow','woman','lit2','man','wife','s2_bg','s2_ltree','s2_oak','s2_house'): setattr(S,n,S.tex(P+n+'.png'))
    S.J={n:json.load(open(P+n+'.json')) for n in('ltree','oak','house','room','doorlow','woman','lit','man','wife')}; S.J['pole']=json.load(open(C+'pole.json'))
    S.red=Puppet(S,C+'red2_rig'); S.blue=Puppet(S,C+'blue2_rig'); S.hung=hung(S); S.pole=S.tex(C+'pole2.png'); S.bun=S.tex(C+'bundle.png')
    yy,xx=np.mgrid[0:60,0:120].astype(np.float32); nz=cv2.GaussianBlur(np.random.RandomState(6).normal(0,1,(60,120)).astype(np.float32),(0,0),3); nz/=nz.std(); e=np.minimum(np.hypot((xx-72)/34,(yy-30)/(17-4*np.clip((72-xx)/34,0,1))),np.hypot((xx-22)/14,(yy-31)/12))+.07*nz; v=np.clip((1-e)/.16,0,1); lip=np.clip((yy-30)/22,0,1)*.25
    a=np.zeros((60,120,4),np.uint8); a[...,0]=a[...,2]=255; a[...,1]=(255*(.40+lip)).astype(np.uint8); a[...,3]=(v*255).astype(np.uint8); S.step_=S.tex(a,key='s24step7')      # a print in the snow, sole and heel: only the light is taken from the snow, the twigs stay as they are
    S.flk=[S.tex(flake(i),key=f's24dab{i}') for i in range(7)]; S.field=field()
    S.palm=(302,64)
def flake(i,n=96):
    """a snowflake as a miniature painter sets it down: one dab of lead white, thick at one end; number 6, the one in his hand, is a small star made of such dabs"""
    r=np.random.RandomState(40+i); yy,xx=np.mgrid[0:n,0:n].astype(np.float32); X,Y=(xx-n/2)/(n/2),(yy-n/2)/(n/2); g=cv2.GaussianBlur(r.normal(0,1,(n,n)).astype(np.float32),(0,0),5); g/=g.std(); f=cv2.GaussianBlur(r.normal(0,1,(n,n)).astype(np.float32),(0,0),1.6); f/=f.std(); a=np.zeros((n,n),np.float32)
    def dab(cx,cy,l,w,an,k=1.):
        c,s=math.cos(an),math.sin(an); u=((X-cx)*c+(Y-cy)*s)/l; v=(-(X-cx)*s+(Y-cy)*c)/(w*(1-.35*u)); return np.clip((1-np.hypot(u,v)-.10*g)/.34,0,1)*k
    if i<6:
        a=dab(0,0,.66,.50+.08*(i%3),r.uniform(0,3)); a=np.maximum(a,dab(r.uniform(-.3,.3),r.uniform(-.3,.3),.44,.40,r.uniform(0,3)))
    else:
        for k in range(6):
            an=k*math.pi/3+.16+r.uniform(-.09,.09); L=r.uniform(.60,.74)
            for d,l,w in((.30,.30,.15),(.60+r.uniform(-.06,.08),.22,.125)): a=np.maximum(a,dab(math.cos(an)*L*d*1.35,math.sin(an)*L*d*1.35,l,w,an))
            for sgn in(-1,1): a=np.maximum(a,dab(math.cos(an)*L*.66+math.cos(an+sgn*1.0)*.10,math.sin(an)*L*.66+math.sin(an+sgn*1.0)*.10,.15,.085,an+sgn*.95,.8))
        a=np.maximum(a,dab(0,0,.24,.22,0)); a=a*np.clip(1.05+.30*g,.5,1.)
    a=np.clip(a*(1+.12*f),0,1); sh=np.roll(np.roll(cv2.GaussianBlur(a,(0,0),1.6),4,0),3,1); lum=np.clip(1-.16*np.clip(X*.5+Y*.8,0,1)+.03*f,0,1); at=np.maximum(a,.42*sh); c=np.where((a>.42*sh)[...,None],np.dstack([250*lum,250*lum,246*lum]),np.array([86.,106.,126.])*np.ones((n,n,1))); return np.dstack([c,at*255]).clip(0,255).astype(np.uint8)
def field():
    """every flake of the picture: when it comes in, where, how near (0 far .. 1 near), which drawing"""
    r=np.random.RandomState(1510); L=[]; t=2.
    while t<DUR:
        rate=np.interp(t,[2.,2.6,3.3,4.2,6.,11.],[2.,4.,13.,26.,29.,27.]); t+=r.exponential(1/rate); n=r.rand()**1.7
        x=r.uniform(-1000,1000)
        if t<3.4 and -600<x<-200: x+=440 if x>-400 else -440      # nothing falls across his face and his hand while he looks at the one flake
        L.append((t,x,n,r.randint(0,6),r.uniform(0,6.28),r.uniform(.6,1.4),r.uniform(0,360)))
    return L
def snowfall(S,p,near):
    by={}; k_=dusk(p); base=np.array([1.,1.,1.])*(1-k_)+np.array([.70,.79,.93])*k_
    for t0,x,n,k,ph,sw,ro in S.field:
        if (n>.72)!=near: continue
        d=p-t0
        if d<0: continue
        v=66+118*n; y0=-565+(700*rnd(t0,'y') if n<.55 else 0); y=y0+v*d; end=(sy(1500+700*rnd(t0,'e')) if n<.45 else sy(2100+560*rnd(t0,'e')) if n<=.72 else 600)
        if y>end: continue
        X=x-9*d+(10+16*n)*sw*math.sin(d*(1.3+.5*sw)+ph); s=(5.5+15*n**1.25)*(min(1,.3+d*2.) if y0>-565 else 1)      # the far ones come out of the grey air anywhere, small first
        by.setdefault(k,[]).append((X,y,s*1.25,(ro+math.sin(d*1.1+ph)*28),.62+.38*n))
    for k,L in by.items(): L=np.array(L); S.points(L[:,:2],L[:,2],(*base,.94),rot=L[:,3],img=S.flk[k],screen=True)
# ---- layers
def bgmesh(S,img):
    ys=np.array([Y0,600,900,1100,1250,1400,1550,1700,1800,1900,2000,2100,2200,2300,2400,2520,Y1],float); xs=np.linspace(X0,X1,9); pts=np.array([[S.project(sx(x),sy(y),zy(y)) for x in xs] for y in ys]); uv=np.array([[((x-X0)/(X1-X0),(y-Y0)/(Y1-Y0)) for x in xs] for y in ys]); S.mesh(img,pts,uv=uv,screen=True)
def lay(S,img,j,z,**fx): S.sprite(img,sx(j['x']),sy(j['y']),scale=K,anchor=(0,0),z=z,**fx)
ZL,ZH,ZO=zy(1880),zy(1985),zy(2560)
# ---- the two men. Both are the painter's own bodies, cut at the joints; the older one never turns his body round, only his head and his boots
KR,KB=1.,1.
def sr(Y): return float(np.interp(Y,[1940,1985,2392,2558],[.265,.29,.80,1.]))      # their size where they stand
def sb(Y): return float(np.interp(Y,[1940,1985,2346],[.335,.365,1.]))
R0,R2=(1677.,2558.),(2420.,2398.); B0=(2930.,2346.)
class Way:
    """a way over the ground, measured in the walker's own steps"""
    def __init__(s,pts,size,h,t0,t1,n,start=None,soft=0.):
        s.start=start; s.soft=soft      # soft: the first steps out of standing are shorter
        P_=[pts[0]]
        for a,b in zip(pts,pts[1:]): P_+=[(a[0]+(b[0]-a[0])*i/40,a[1]+(b[1]-a[1])*i/40) for i in range(1,41)]
        P_=np.array(P_); d=np.diff(P_,axis=0); m=(P_[1:]+P_[:-1])/2; w=np.hypot(d[:,0],d[:,1]*1.5)/np.array([size(y)*h for y in m[:,1]]); s.u=np.r_[0,np.cumsum(w)]; s.P=P_; s.L=s.u[-1]/n; s.n=n; s.t0,s.t1=t0,t1; s.dt=(t1-t0)/n
    def at(s,u):
        if s.soft: x=min(max(u/s.L,0),s.n); u=s.L*(x-s.soft*(1-math.exp(-1.2*x))*(s.n-x)/s.n)
        return float(np.interp(u,s.u,s.P[:,0])),float(np.interp(u,s.u,s.P[:,1]))
    def feet(s,p):
        """body, the two feet (even, odd) and how high each is lifted; a foot that stands does not move"""
        q=min(max((p-s.t0)/s.dt,0),s.n-1e-6); n=int(q); f=q-n; fall=lambda k:s.L*min(max(k+.5,0),s.n) if k>=0 else 0.
        e=f*f*(3-2*f); sw=fall(n-1)+(fall(n+1)-fall(n-1))*e; st=fall(n); a,b=(st,sw) if n%2==0 else (sw,st); la,lb=(0,math.sin(math.pi*f)) if n%2==0 else (math.sin(math.pi*f),0)
        A,B=s.at(a),s.at(b)
        if s.start and n<2:      # the first two steps begin where his feet stand in the painting
            a0,b0=s.start; mix=lambda u,v:(u[0]+(v[0]-u[0])*e,u[1]+(v[1]-u[1])*e)
            if n==0: A,B=a0,mix(b0,s.at(fall(1)))
            else: A=mix(a0,s.at(fall(2)))
        return s.at(s.L*(q)),(A,la),(B,lb),f
    def prints(s,p):
        q=(p-s.t0)/s.dt; return [(*s.at(s.L*(k+.5)),k) for k in range(1 if s.start else 0,s.n) if k<q-1.05]
def reach(Pp,M,par,leg,hip,sole,target,mirror):
    """turn and stretch one leg from the hip (parent pixels) so that its sole stands on the target"""
    piv=Pp.parts[leg]['pivot']; at=Pp.parts[leg]['at']; T=np.linalg.inv(M[par])@np.array([*target,1.]); dx,dy=T[0]-hip[0],T[1]-hip[1]; vx,vy=(sole[0]-piv[0])*(-1 if mirror else 1),sole[1]-piv[1]
    a=math.degrees(math.atan2(dy,dx)-math.atan2(vy,vx)); a=(a+180)%360-180; k=min(max(math.hypot(dx,dy)/math.hypot(vx,vy),.80),1.13); return (a,hip[0]-at[0],hip[1]-at[1],-k if mirror else k,k)
_P=[(1680.,2558.),(2060.,2452.),(2420.,2398.),(2930.,2384.),(3260.,2215.),(3480.,2092.),(3650.,2016.),(3776.,1976.)]; _W=Way(_P,sr,1029,0,1,8); _M=_W.at(1.5*_W.L)
WR1=Way([a for a in _P if a[0]<_M[0]-20]+[_M],sr,1029,GO2,GO2+.906,2,start=((1800.,2583.),(1552.,2569.)))      # two steps, then he waits: the other one takes up his bundle in the open
WR2=Way([_M]+[a for a in _P if a[0]>_M[0]+20],sr,1029,GOR,INR,6,start=(WR1.at(2*WR1.L),WR1.at(1.5*WR1.L)),soft=.6)      # and follows him home
WB=Way([(2944.,2340.),(3260.,2196.),(3480.,2090.),(3640.,2018.),(3774.,1978.)],sb,800,GOB,INB,5)
DOWNARM=(-157,-48,95)
def hung(S):
    """the billhook stays where his fist held it, hanging from the belt, when the hand lets go"""
    M=S.red.solve(0,0,1029,dict(armU=DOWNARM),jitter=0); T=np.linalg.inv(M['torso'])@M['hook']; P_=S.red.parts; v=T@np.array([*P_['hook']['pivot'],1.]); at=P_['beltk']['at']; return (math.degrees(math.atan2(T[1,0],T[0,0]))-P_['beltk'].get('rest',0),v[0]-at[0],v[1]-at[1])
def walk_red(S,p,way):
    (X,Y),(a,la),(b,lb),f=way.feet(p); s=sr(Y); h=1029*s*K; lift=15*s; w=math.cos(math.pi*f)*(1 if int(min(max((p-way.t0)/way.dt,0),way.n-1e-6))%2 else -1); q=dict(armU=DOWNARM,beltk=S.hung,head=3); q['torso']=(1.4*math.cos(math.pi*f)+1,0,-9*math.sin(math.pi*f)+7); q['armD']=3*w; px,py=sx(X+3*s),sy(Y)
    M=S.red.solve(px,py,h,q,flip=True,jitter=0,t=p,seed=3); fa=lambda F,l,far:(sx(F[0]+(24 if far else -16)*sr(F[1])),sy(F[1]-(40 if far else 0)*sr(F[1])-lift*l))
    q['legL']=reach(S.red,M,'torso','legL',(179,587),(88,374),fa(a,la,False),False); q['legR']=reach(S.red,M,'torso','legR',(319,577),(58,318),fa(b,lb,True),False); return px,py,h,q,Y
def walk_blue(S,p,way):
    (X,Y),(a,la),(b,lb),f=way.feet(p); s=sb(Y); h=677*s*K; lift=26*s; q=dict(UPR,backb=(0,0,3*math.sin(math.pi*f))); q['skirt']=(14+1.6*math.cos(math.pi*f),0,-22-9*math.sin(math.pi*f)); px,py=sx(X),sy(Y)
    M=S.blue.solve(px,py,h,q,flip=True,jitter=0,t=p,seed=4); fa=lambda F,l,far:(sx(F[0]+(20 if far else -26)*sb(F[1])),sy(F[1]-(22 if far else 0)*sb(F[1])-lift*l))
    q['legF']=reach(S.blue,M,'skirt','legF',(200,120),(62,372),fa(a,la,True),False); q['legB']=reach(S.blue,M,'skirt','legB',(262,165),(352,412),fa(b,lb,False),False); return px,py,h,q,Y
UPR=dict(upper=23,head=-6)
PALM=(-24,-84,22,-1.06,.96)      # the open hand comes across his chest, to where the painter lets him look
def red(S,p):
    """-> (px,py,h,pose,Y,options) or None when he is in the house. His head is the painted one all the time; it only tilts a few degrees"""
    n=lambda t0:int(round((p-t0)*8)); hide={'bundle','armO','beltk'}; X,Y=R0; px,py,h=sx(X),sy(Y),1029*K; o=dict(swap={},hide=hide); lean=lambda a:q.update(torso=a,legL=-a,legR=-a)
    if p<TURN:
        q={}
        if UP<=p<HIT: q=dict(torso=1,armU=(9,2,-10),legL=-1,legR=-1) if p<HIT-.125 else dict(torso=-1,armU=(-108,-34,74),legL=1,legR=1)
        elif p>=HIT: lean([-1.6,-1.4,-1.2,-1,-.7,-.4,-.2,0][min(n(HIT),7)]); q['armU']=(-150,-44,88) if p<DOWN else DOWNARM
        if p>=HAND: hide^={'armU','hook','armO','beltk'}; q['beltk']=S.hung; q['armO']=[(-58,-62,18,-.94,.84),(-38,-74,20,-1.,.92),PALM][min(n(HAND),2)]
        if p>=HAND: q['head']=[1,3,4][min(n(HAND),2)]
        if p>=LAND: q['head']=[0,-3,-4][min(n(LAND),2)]
        if p>=CLOSE: q['armO']=(-50,-66,18,-.95,.86); q['head']=-2
        if p>=LAY: hide^={'armU','armO'}; q['armU']=DOWNARM; lean([-5,-9][min(n(LAY),1)]); q['head']=-3; q['armD']=[-6,-10][min(n(LAY),1)]
        return px,py,h,q,Y,o
    hide^={'hook','beltk'}; o['flip']=True
    if p>=INR:
        k=n(INR)
        if k>1: return None
        X,Y=[(3782,1962),(3798,1956)][k]; o['inside']=[.62,.40][k]; s=.285-.01*k; return sx(X),sy(Y),1029*K*s,dict(armU=DOWNARM,beltk=S.hung,head=3,legL=6,legR=-6),Y,o
    px,py,h,q,Y=walk_red(S,p,WR2) if p>=GOR else walk_red(S,max(p,GO2),WR1)
    if GO2+.9<p<GOR: q['head']=[1,-2,-3][min(n(GO2+.9),2)]      # he looks across at his friend and waits
    if p<GO2:
        a=[8,3][min(n(TURN),1)]; M=S.red.solve(px,py,h,dict(q,torso=(-a,0,7)),flip=True,jitter=0,t=p,seed=3); q=dict(q,torso=(-a,0,7),head=2)
        for leg,hip,sole in(('legL',(179,587),(88,374)),('legR',(319,577),(58,318))):
            M0=S.red.solve(px,py,h,walk_red(S,GO2,WR1)[3],flip=True,jitter=0,t=p,seed=3); q[leg]=reach(S.red,M,'torso',leg,hip,sole,S.red.point(M0,leg,*sole),False)
    return px,py,h,q,Y,o
def blue(S,p):
    n=lambda t0:int(round((p-t0)*8)); sw={}; hide={'bundle','hands','backb'}; o=dict(swap=sw,hide=hide,flip=False); X,Y=B0; px,py,h=sx(X),sy(Y),677*K; o['cord']=p<LIFT
    if p<NOTICE:      # he draws the cord tight once: pull, hold, let go; then he looks on in peace while the flake falls
        up=[1.6,3.2,4.2,4.2,4.2,2.2,.6][n(.875)] if .875<=p<1.75 else 0.
        return px,py,h,dict(upper=up,head=-up*.4),Y,o
    if p<LIFT: k=n(NOTICE); return px,py,h,dict(upper=[1,2][min(k,1)],head=[3,6][min(k,1)]),Y,o
    if p<BACK:      # he takes up the bundle, holds it, heaves it to his shoulder
        k=n(LIFT)
        if k==0: q=dict(upper=-4,head=4)
        elif k==1: hide-={'bundle','hands'}; q=dict(upper=9,head=2,skirt=(3,0,-6),legF=(-2,14,4),legB=(-1,0,4),bundle=(26,-16,40))
        elif p>=UPSH: sw['skirt']='b'; hide-={'bundle','hands'}; q=dict(upper=20,head=-7,skirt=(8,0,-18),legF=(-15,56,16,1,1.03),legB=(9,-8,-3),bundle=(-14,10,-6))
        else: sw['skirt']='b'; hide-={'bundle','hands'}; q=dict(upper=17,head=-2,skirt=(9,0,-14),legF=(-16,56,16,1,1.02),legB=(9,-8,-4),bundle=(12,-8,16))
        return px,py,h,q,Y,o
    o['flip']=p>=FACE; sw['skirt']='b'; hide-={'backb'}; o['strap']=1      # it lies on his back; then he turns towards home
    if p<GOB: return px,py,h,dict(UPR,skirt=(14,0,-22),legF=(-26,68,20,1,1.06),legB=(14,-10,-4)),Y,o
    if p>=INB:
        k=n(INB)
        if k>1: return None
        X,Y=[(3786,1962),(3802,1956)][k]; o['inside']=[.62,.40][k]; s=.355-.012*k; return sx(X),sy(Y),677*K*s,dict(UPR,skirt=(14,0,-22),legF=(-30,68,20,1,1.06),legB=(20,-10,-4)),Y,o
    px,py,h,q,Y=walk_blue(S,p,WB); return px,py,h,q,Y,o
def shade(S,at,w,z,snow=False,k=1.):
    """a small dark place under each sole and a faint one between them; on the snow it only takes the light away"""
    (ax,ay),(bx,by)=at; m=((ax+bx)/2,(ay+by)/2); q=[(ax,ay),(bx,by),m]; z_=[(w*.62,w*.17),(w*.62,w*.17),(w*1.5+abs(ax-bx)*.6,w*.36)]
    if snow: S.points(q,z_,[(1,.34,1,.95),(1,.34,1,.95),(1,.55,1,.75)],z=z,blend='mul')
    else: S.points(q,z_,[(.04,.04,.06,.80*k),(.04,.04,.06,.80*k),(.05,.05,.08,.34*k)],z=z)
SOLES=dict(r=(('legL',88,366),('legR',58,310)),b=(('legF',62,366),('legB',352,406)))
def polefx(S,p,**fx):
    j=S.J['pole']; n=int(round((p-LAY)*8)); a=[8,20,34,32,33][min(n,4)] if n>=0 else 0; k=int(round((p-HIT)*8)); a+=1.3 if k==0 else -.5 if k==1 else 0
    px,py=1440,2452; S.sprite(S.pole,sx(px),sy(py),scale=K,anchor=((px-j['x'])/j['w'],(py-j['y'])/j['h']),rot=a,z=0,**fx)
def cords(S,M,z):
    a=S.blue.point(M,'upper',78,432); e=(sx(2757),sy(2292)); S.draw2d(lambda c:[c.drawLine(a[0]-e[0],a[1]-e[1],0,0,skia.Paint(AntiAlias=True,StrokeWidth=w,Color=col,Style=skia.Paint.kStroke_Style)) for w,col in((2.6,skia.Color(66,44,30)),(1.2,skia.Color(196,170,120)))],x=e[0],y=e[1],w=300,h=300,z=z)
def strap(S,M,z,s):
    """the cord of the bundle on his back, over the shoulder into his hands"""
    P_=[S.blue.point(M,'upper',*q) for q in((92,318),(150,250),(212,170),(262,84),(300,38))]; e=P_[2]
    def f(c):
        q=skia.Path(); q.moveTo(P_[0][0]-e[0],P_[0][1]-e[1])
        for a in P_[1:]: q.lineTo(a[0]-e[0],a[1]-e[1])
        for w,col in((3.6,skia.Color(52,36,30)),(1.7,skia.Color(176,150,106))): c.drawPath(q,skia.Paint(AntiAlias=True,StrokeWidth=max(.8,w*s),Color=col,Style=skia.Paint.kStroke_Style,PathEffect=skia.CornerPathEffect.Make(8)))
    S.draw2d(f,x=e[0],y=e[1],w=400,h=400,res=2,z=z)
def men(S,p,t,black=None,inside=False):
    """black: 0..1, their light in the lamp picture; inside: only the one who is in the doorway"""
    L=[]
    for who,f in(('b',blue),('r',red)):
        r=f(S,p)
        if r is None or (('inside' in r[5])!=inside): continue
        L.append((r[4],who,r))
    for Y,who,(px,py,h,q,_,o) in sorted(L,key=lambda a:a[0]):
        z=zy(Y) if Y<2550 else 0; c=o.get('inside'); tint=(1,1,1) if black is None else (black,)*3; fx=dict(edge=0.,z=z,tint=tint)
        if inside: fx['z']=ZH; fx['tint']=(c*1.12,c*1.0,c*.86) if black is None else (black,)*3
        if not inside: Q=S.red if who=='r' else S.blue; M=Q.solve(px,py,h,q,flip=o.get('flip',False),jitter=0,t=p,seed=3); shade(S,[Q.point(M,*a) for a in SOLES[who]],300*K*h/(1029*K if who=='r' else 700*K),z,black==0.,1. if o.get('flip') else .5)
        if who=='b' and p<LIFT+.125 and not inside: S.sprite(S.bun,sx(2607),sy(2193),scale=K,anchor=(0,0),z=z,tint=tint)
        M=(S.red if who=='r' else S.blue).draw(px,py,h,t=t,pose=q,seed=3 if who=='r' else 4,flip=o.get('flip',False),hide=o['hide'],swap=o['swap'],jitter=.3 if p<GO2 else .12,parts_fx=dict(legL=dict(crop=(0,.105,1,1)),legR=dict(crop=(0,.125,1,1))) if who=='r' and o.get('flip') else None,**fx)      # walking, the strip of apron above his knees must not look out at the sides
        if who=='b' and o.get('cord') and black is None: cords(S,M,z)
        if who=='b' and o.get('strap') and black is None and not inside: strap(S,M,z,h/(677*K))
def prints(S,p):
    """dark steps in the thin snow, exactly where the feet stood"""
    q=[]
    for w,size,k0 in((WR1,sr,1.),(WR2,sr,1.),(WB,sb,1.25)):
        for X,Y,k in w.prints(p):
            s=size(Y)*k0; far=k%2; q.append((sx(X+(24 if far else -16)*s),sy(Y-(40 if far else -4)*s),Y,s))
    return q
def people(S,p,**fx):
    """the far neighbours go in as well, slowly: the woman along the path behind the oak, the man in at his door"""
    d=max(0,p-.75)*34; j=S.J['wife']
    if d<150: S.sprite(S.wife,sx(j['x']+j['w']/2+d),sy(j['y']+j['h']+(2 if int(p*4)%2 and d else 0)),scale=K,anchor=(.5,1),rot=(1.5 if int(p*4)%2 else -1.5) if d else 0,z=zy(1700),**fx)
    if p<MANIN: j=S.J['man']; S.sprite(S.man,sx(j['x']),sy(j['y']),scale=K,anchor=(0,0),z=zy(1750),**fx)
DARK=(.33,.35,.46)
def cottage(S,p,lamp=False):
    """the big cottage; from the lighting of the lamp on its door is a real door with a room behind it. lamp=True: only what shines, for the light picture"""
    lit=p>=LAMP; a=lampa(p); fl=1+.03*math.sin(math.floor(p*4)*2.4); g=lambda v:dict(tint=(v*a*fl,)*3)
    if p<WIN:
        if not lamp: lay(S,S.house,S.J['house'],ZH)
        return
    lay(S,S.room,S.J['room'],ZH,**(g(.74) if lamp else dict(tint=tuple(v+(1-v)*a for v in DARK))))
    w=int(round((p-WIN)*8))
    if w<5 and not lamp: j=S.J['woman']; S.sprite(S.woman,sx(j['x']-[6,18,36,58,84][w]),sy(j['y']),scale=K,anchor=(0,0),z=ZH)      # she sees how dark it grows and goes in; then the lamp is lit
    men(S,p,p,None if not lamp else .15,inside=True)
    if not(OPEN<=p<SHUT): j=S.J['doorlow']; half=OPEN-.13<p<OPEN or SHUT<=p<SHUT+.12; S.sprite(S.doorlow,sx(j['x']),sy(j['y']),scale=K,anchor=(0,0),sx=.45 if half else 1,z=ZH,**(dict(tint=(0,0,0)) if lamp else {}))
    lay(S,S.house_open,S.J['house'],ZH,**(dict(tint=(0,0,0)) if lamp else {}))      # the wall in front: nobody inside shows through it
    if lit and not lamp: lay(S,S.lit2,S.J['lit'],ZH,opacity=a)
GRADE='''
uniform sampler2D A; uniform sampler2D N; uniform sampler2D Lm; uniform float k; uniform float amt; uniform float hor;
vec4 image(vec2 p){ vec2 u=gl_FragCoord.xy/R; vec3 c=texture(A,u).rgb; vec4 n=texture(N,u); float T=1.02-amt;
 float s=amt<=0.?0.:smoothstep(T-.045,T+.075,n.r)*smoothstep(.02,.08,n.r)*clamp(n.b,0.,1.); float thick=smoothstep(T-.02,T+.30,n.r);
 vec3 sn=mix(vec3(.69,.765,.83),vec3(.985,.985,.97),thick)*(.36+.70*n.g);
 c=mix(c,sn,s*mix(.72,1.,thick));
 vec3 day=c; float l=dot(c,vec3(.299,.587,.114));
 float g=exp(-pow((u.y-hor)/.13,2.))*smoothstep(.05,.45,k)*(1.-.35*smoothstep(.55,1.,k)); float pale=smoothstep(.45,.80,l)*smoothstep(hor-.17,hor-.02,u.y);
 vec3 m=mix(vec3(l),c,mix(1.,.62,k)); vec3 night=pow(max(m,0.),vec3(1.12))*vec3(.325,.440,.632)+vec3(.012,.020,.040);
 night*=mix(1.,.80+.35*smoothstep(1.,.42,u.y),pale);
 vec3 o=mix(c,night,k); o=mix(o,o*vec3(1.30,1.02,.80)+vec3(.10,.035,.0)*l,g*pale*.8);
 o+=day*texture(Lm,u).rgb;
 return vec4(o,1.); }'''
def lights(S,p):
    """where the lamp falls, multiplied into the paint: the wall, the snow before the door, the heap of wood; then what shines itself, and who stands in front of it"""
    a=lampa(p); fl=1+.035*math.sin(math.floor(p*4)*2.4)
    if a:
        cottage(S,p,True); z=ZH; op=1.16 if OPEN<=p<SHUT else 1.; q=[((3950,1700),(560,380),.50),((3782,1760),(300,330),.38),((3850,2050),(880,230),.50*op),((3700,2080),(620,170),.33*op),((4090,1850),(420,300),.18),((3775,2010),(300,150),.30*(op>1))]
        S.points([(sx(x),sy(y)) for (x,y),_,_ in q],[(w*K*1.5,h*K*1.5) for _,(w,h),_ in q],[(1.*e*a*fl,.60*e*a*fl,.20*e*a*fl,1) for *_,e in q],z=z,blend='add')
    for t0,X,Y,r in((FAR2,2262,1652,190),(FAR3,1672,1040,120)):
        if p>=t0: S.points([(sx(X),sy(Y))],[(r*K*1.7,r*K*1.1)],(.62*min(1,.5+(p-t0)*4),.36*min(1,.5+(p-t0)*4),.11,1),z=zy(Y),blend='add')
    if a: lay(S,S.lit2,S.J['lit'],ZH,tint=(.94*a*fl,)*3); men(S,p,p,.16); lay(S,S.oak,S.J['oak'],ZO,tint=(0,0,0))
def lamps(S,p):
    if p>=LAMP: a=lampa(p); S.points([(sx(3950),sy(1700)),(sx(3780),sy(1760))],[(380*K,270*K),(230*K,330*K)],[(.20*a,.105*a,.03*a,1),(.12*a,.062*a,.016*a,1)],z=ZH,blend='add')
    def pane(ps,col):
        def f(c):
            for x,y,w,h in ps: c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),skia.Paint(AntiAlias=True,Color=col))
        return f
    if p>=FAR2: z=zy(1652); S.draw2d(pane([(-9.5,-7,6,13),(-1,-7,6,13)],skia.Color(255,202,104)),key='w2',x=sx(2262),y=sy(1648),w=40,h=40,res=6,z=z); S.points([(sx(2262),sy(1650))],[(60,50)],(.24,.12,.035,1),z=z,blend='add')
    if p>=FAR3: z=zy(1040); S.draw2d(pane([(-3,-3.5,5.5,7)],skia.Color(255,204,112)),key='w3',x=sx(1682),y=sy(1036),w=30,h=30,res=6,z=z); S.points([(sx(1681),sy(1036))],[(44,37)],(.24,.12,.035,1),z=z,blend='add')
    if p>=BOAT: a=min(1,(p-BOAT)*1.5); z=zy(1330); S.points([(sx(503),sy(1322)),(sx(494),sy(1432))],[(17,17),(10,24)],[(1.*a,.70*a,.32*a,1),(.34*a,.22*a,.09*a,1)],z=z,blend='add')
def smoke(S,p):
    """a thread of smoke in fine brush lines; a new drawing every second pose"""
    q=math.floor(p*4)/4.; k=dusk(p); a=ramp(p,4.,8.,.7,1.); H=165+190*ramp(p,4.,8.5); g=[int(v0+(v1-v0)*k) for v0,v1 in((126,255),(136,255),(144,255))]
    def f(c):
        for i in range(6):
            pa=skia.Path(); w=-1+i*.4; ph=i*1.9
            for j in range(29):
                u=j/28.; y=-u*H; x=(2.2+13*u)*w*math.cos(u*3.1+ph*.6)+u**1.6*58+(1.2+8*u)*math.sin(u*8.5-q*1.7)+(1+5*u)*math.sin(u*13+ph-q*1.1); (pa.moveTo if j==0 else pa.lineTo)(x,y+190)
            al=min(245,(205,150,185,130,200,150)[i]*a*(1+.25*k)); sh=skia.GradientShader.MakeLinear([(0,190),(0,190-H*(.72+.28*rnd(i,'sm')))],[skia.Color(*[int(v*al/255) for v in g],int(al)),skia.Color(0,0,0,0)]);      # the colour is laid down already multiplied by its cover, as the engine wants it
            c.drawPath(pa,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=(5.4,2.6,3.8,7.,2.2,3.2)[i],Shader=sh,StrokeCap=skia.Paint.kRound_Cap))
    S.draw2d(f,x=sx(4312),y=sy(890)-190,w=420,h=420,z=ZH)
def leaf(S,p):
    """the last leaf of the oak"""
    d=p-LEAF
    if d<0 or d>9: return
    d=min(d,1.55); x=2585+58*math.sin(d*3.4)-34*d; y=905+690*d; r=44*math.sin(d*3.4+.7)
    def f(c):
        c.scale(1.35,1.35); q=skia.Path(); q.moveTo(-6,0); q.cubicTo(-3,-4.6,3,-4.4,6.4,-.4); q.cubicTo(3,3.6,-3,4,-6,0); c.drawPath(q,skia.Paint(AntiAlias=True,Color=skia.Color(150,72,20))); c.drawLine(-8.5,1,5,-.3,skia.Paint(AntiAlias=True,Color=skia.Color(92,44,16),StrokeWidth=.9))
    if p<4.5: S.draw2d(f,key='leaf',x=sx(x),y=sy(y),w=40,h=40,res=6,rot=r,z=60)
def hero(S,p):
    """the first flake, his: it comes out of the grey sky, small, sinks slowly and lies in his hand"""
    if p<FIRST or p>=CLOSE: return
    M=S.red.solve(sx(R0[0]),sy(R0[1]),1029*K,dict(armO=PALM),t=max(p,LAND),seed=3,jitter=.3); hx,hy=S.red.point(M,'armO',*S.palm)
    if p<LAND: d=LAND-p; x=hx+26*math.sin(d*2.6)*min(1,d*1.4)+10*d; y=hy-300*d; r=d*70; z=.55+.45*min(1,(p-FIRST)*2)
    else: x,y,r,z=hx,hy,0,1
    s=S.project(x,y,0); S.points([s],29*z,(1,1,1,1),rot=r,img=S.flk[6],screen=True)
def draw(S,t):
    p=step(t); u=smoother(prog(t,.4,10.4)); S.camera(11*u,-4*u,46*u); k=dusk(p); amt=lying(p)
    with S.group(keep=True) as A:
        bgmesh(S,S.bg2); people(S,p); smoke(S,p); lay(S,S.ltree,S.J['ltree'],ZL); cottage(S,p); men(S,p,t); polefx(S,p); leaf(S,p); lay(S,S.oak,S.J['oak'],ZO)
    with S.group(keep=True) as N:
        bgmesh(S,S.s2_bg); q=prints(S,p); people(S,p,tint=(0,0,0))
        for x,y,Y,s in q: S.points([(x,y)],[36*s+3],(1,1,1,.85),img=S.step_,z=zy(Y),rot=-12,blend='mul')
        lay(S,S.ltree,S.J['ltree'],ZL,tint=(0,0,0)); lay(S,S.s2_ltree,S.J['ltree'],ZL); lay(S,S.house,S.J['house'],ZH,tint=(0,0,0)); lay(S,S.s2_house,S.J['house'],ZH)
        men(S,p,t,0.); polefx(S,p,tint=(0,0,0)); lay(S,S.oak,S.J['oak'],ZO,tint=(0,0,0)); lay(S,S.s2_oak,S.J['oak'],ZO)
    with S.group(keep=True) as Lg: lights(S,p)
    S.shader(GRADE,dict(A=A['tex'],N=N['tex'],Lm=Lg['tex'],k=k,amt=amt,hor=.60))
    lamps(S,p); snowfall(S,p,False); hero(S,p); snowfall(S,p,True)
    S.post.update(bloom=.40,vig=.18,paper=.40,sat=1.12,contrast=1.04,expo=1.05)
