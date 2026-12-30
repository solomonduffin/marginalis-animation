"""s24 Winter, dusk. Simon Bening, Gathering Twigs (Getty Ms. 50 verso, CC0). The picture itself, cut in layers; bake.py and bake2.py make the layers.
X, Y below are pixels of the scan. One scene group is painted by daylight, a second group holds the snow that lies (as an order: who turns white first); one shader puts them together and lets the evening come."""
import json,math
from kit import *
from kit.puppet import mat
import numpy as np, skia, cv2
DUR=9.375; P='assets/plates/s24/'; C='assets/cut/s24/'; K=1920/4150.; CX,CY=2415.,1451.; F=1600.
X0,Y0,X1,Y1=290,268,4552,2640
sx=lambda X:(X-CX)*K
sy=lambda Y:(Y-CY)*K
_Z=[(0,2600),(950,2600),(1150,2100),(1400,1500),(1700,850),(1900,480),(2000,360),(2400,60),(2560,0),(2900,-90)]
def zy(Y): return float(np.interp(Y,[a for a,_ in _Z],[b for _,b in _Z]))      # how far away the ground is at the height Y of the picture
# ---- when (seconds)
UP=.25; HIT=.625; UP2=.875; HIT2=1.25; LEAF=.5; FIRST=1.5; HAND=1.75; LAND=2.25; CLOSE=3.5; CUT=3.625      # the near picture leans in on him until CUT; there the wide one begins
AT=4.375; TURNB=4.25; GRIP=4.5; UPB=4.75; ONB=5.125; GOB=5.5; GOR=5.75; WIN=5.25
MANIN=1.; LAMP=6.25; OPEN=7.375; INB=7.75; INR=8.375; SHUT=8.625; FAR2=8.625; FAR3=8.875; BOAT=6.75; GEESE=3.5; CROW=PERCH=99.      # the crow of version 3 is out (version 4): the scene ends on snow and lit windows. To bring it back: CROW=8.5; PERCH=9.25; DUR=9.75
def lin(u): return u
def lampa(p): return [.26,.46,.66,.84,1.][min(4,int(round((p-LAMP)*8)))] if p>=LAMP else 0.      # the wick catches and grows, half a second
def dusk(p): return keys(p,[(0,0.),(1.5,0.),(3.4,.13),(5.6,.46),(7.5,.82),(9.1,1.)],ease=lin)      # the snow cloud takes the light first, then the evening comes; a little with every pose
def lying(p): return keys(p,[(0,0.),(3.2,0.),(4.3,.15),(5.6,.32),(7.,.50),(8.8,.66),(11,.72)],ease=lin)
def setup(S):
    for n in('bg2','ltree','oak','house','house_open','room','doorlow','woman','lit2','man','wife','s2_bg','s2_ltree','s2_oak','s2_house'): setattr(S,n,S.tex(P+n+'.png'))
    S.J={n:json.load(open(P+n+'.json')) for n in('ltree','oak','house','room','doorlow','woman','lit','man','wife')}; S.J['pole']=json.load(open(C+'pole.json'))
    S.red=Puppet(S,C+'red3_rig'); S.blue=Puppet(S,C+'blue2_rig'); S.pole=S.tex(C+'pole2.png'); S.bun=S.tex(C+'bundle.png')
    yy,xx=np.mgrid[0:60,0:120].astype(np.float32); nz=cv2.GaussianBlur(np.random.RandomState(6).normal(0,1,(60,120)).astype(np.float32),(0,0),3); nz/=nz.std(); e=np.minimum(np.hypot((xx-72)/34,(yy-30)/(17-4*np.clip((72-xx)/34,0,1))),np.hypot((xx-22)/14,(yy-31)/12))+.07*nz; v=np.clip((1-e)/.16,0,1); lip=np.clip((yy-30)/22,0,1)*.25
    a=np.zeros((60,120,4),np.uint8); a[...,0]=a[...,2]=255; a[...,1]=(255*(.40+lip)).astype(np.uint8); a[...,3]=(v*255).astype(np.uint8); S.step_=S.tex(a,key='s24step7')      # a print in the snow, sole and heel: only the light is taken from the snow, the twigs stay as they are
    S.flk=[S.tex(flake(i,96 if i<6 else 176),key=f's24dab{i}c') for i in range(7)]; S.field=field()
    S.palm=(92,76); S.tex_bg=S.tex(P+'s3_bg.png'); S.s2_bg=S.tex_bg
    S.gs=[S.tex(C+f'birds/goose_{n}.png') for n in('up','mid','down','low')]; S.cr={n:S.tex(C+f'birds/crow_{n}.png') for n in('up','mid','down','flare','half','sit')}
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
            for d,l,w in((.30,.31,.095),(.62+r.uniform(-.06,.08),.24,.075)): a=np.maximum(a,dab(math.cos(an)*L*d*1.35,math.sin(an)*L*d*1.35,l,w,an))
            for sgn in(-1,1): a=np.maximum(a,dab(math.cos(an)*L*.66+math.cos(an+sgn*1.0)*.10,math.sin(an)*L*.66+math.sin(an+sgn*1.0)*.10,.16,.055,an+sgn*.95,.85))
        a=np.maximum(a,dab(0,0,.17,.16,0)); a=a*np.clip(1.05+.30*g,.5,1.)
    a=np.clip(a*(1+.12*f),0,1); sh=np.roll(np.roll(cv2.GaussianBlur(a,(0,0),1.6),4,0),3,1); lum=np.clip(1-.16*np.clip(X*.5+Y*.8,0,1)+.03*f,0,1); at=np.maximum(a,.42*sh); c=np.where((a>.42*sh)[...,None],np.dstack([250*lum,250*lum,246*lum]),np.array([86.,106.,126.])*np.ones((n,n,1))); return np.dstack([c,at*255]).clip(0,255).astype(np.uint8)
def field():
    """every flake of the picture: when it comes in, where, how near (0 far .. 1 near), which drawing"""
    r=np.random.RandomState(1510); L=[]; t=2.
    while t<11.:
        rate=np.interp(t,[2.,2.6,3.3,4.2,6.,11.],[2.,4.,13.,26.,29.,27.]); t+=r.exponential(1/rate); n=r.rand()**1.7
        x=r.uniform(-1000,1000)
        if t<3.4 and -600<x<-200: x+=440 if x>-400 else -440      # nothing falls across his face and his hand while he looks at the one flake
        L.append((t,x,n,r.randint(0,6),r.uniform(0,6.28),r.uniform(.6,1.4),r.uniform(0,360)))
    return L
def snowfall(S,p,near):
    by={}; k_=dusk(p); base=np.array([1.,1.,1.])*(1-k_)+np.array([.70,.79,.93])*k_
    for t0,x,n,k,ph,sw,ro in S.field:
        if p<CUT and (n<.35 or abs(x+60)<430): continue      # near picture: only a few at the edges, his hand stays alone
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
# ---- the birds: nine far geese, and one crow on the bare tree by the nest. Wings are poses (8 a second), the glide is smooth: they go further than their own length in one pose, a line of them would flicker
TWX,TWY=3596.,520.      # the twig he lands on, scan pixels
def nod(p):
    """how far the top of the tree dips under him, scan pixels"""
    k=int(round((p-PERCH)*8)); return [15,19,7,12,10][min(k,4)] if k>=0 else 0.
def treetop(S,img,p):
    """a piece of the background again, bent a little: the thin top of the tree gives way"""
    d=nod(p)
    if not d: return
    xs=np.linspace(TWX-190,TWX+190,20); ys=np.linspace(TWY-150,TWY+290,24); f=lambda x,y:max(0,1-((x-TWX)/185)**2)**2*(max(0,1-((y-TWY)/280)**2)**2 if y>TWY else max(0,1-((y-TWY)/145)**2)**2)
    pts=np.array([[S.project(sx(x+.35*d*f(x,y)*-1),sy(y+d*f(x,y)),2600) for x in xs] for y in ys]); uv=np.array([[((x-X0)/(X1-X0),(y-Y0)/(Y1-Y0)) for x in xs] for y in ys]); S.mesh(img,pts,uv=uv,screen=True)
def twig(S,p):
    """one stronger twig in the painter's own brown, there from the start; the snow on it goes when he lands"""
    d=nod(p); L=[(-22,118),(-15,70),(-5,30),(0,0),(4,-13)]; a=lying(p); a=0 if p>=PERCH else min(1.,a*2.2)
    def f(c):
        q=skia.Path(); P_=[((x-.35*d*(1-y/120.))*K,(y+d*(1-max(0,y)/120.))*K) for x,y in L]; q.moveTo(*P_[0])
        for A,B_ in zip(P_[1:],P_[2:]): q.quadTo(*A,(A[0]+B_[0])/2,(A[1]+B_[1])/2)
        q.lineTo(*P_[-1])
        for w,col in((2.3,skia.Color(112,95,82)),(1.0,skia.Color(80,64,56))): c.drawPath(q,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,Color=col,StrokeCap=skia.Paint.kRound_Cap))
        q=skia.Path(); q.moveTo(P_[2][0],P_[2][1]); q.quadTo(P_[2][0]+9,P_[2][1]-5,P_[2][0]+17,P_[2][1]-15); c.drawPath(q,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=1.3,Color=skia.Color(104,87,75),StrokeCap=skia.Paint.kRound_Cap))
        if a>0:
            for x,y,w in((-3.4,8,2.6),(-1.6,2.,3.4),(.6,-3.5,3.4),(8.4,8.8,2.6),(12.,3.6,2.4)): c.drawCircle(x,y,w*.62*a,skia.Paint(AntiAlias=True,Color=skia.Color(246,246,242)))
    S.draw2d(f,x=sx(TWX),y=sy(TWY),w=120,h=160,res=3,z=2600)
_G=[(0,0)]+[(-47*i-5*math.sin(i*2.1),12.5*i+4*math.sin(i*3.7)) for i in range(1,7)]+[(-41,-15),(-93,-27)]      # a wedge with one long arm, seen from the side
def geese(S,p,t):
    """they come when the flake has melted, high and small, behind the branches, the same way as the men go home"""
    d=t-GEESE
    if d<0 or t>=8.5: return
    X=-560+338*d+4*d*d; far=1-.05*d
    for i,(a,b) in enumerate(_G):
        x=X+a*far+5*math.sin(d*.9+i*1.7); y=float(np.interp(x,[-980,-500,-200,100,330,650,980],[-350,-336,-306,-300,-330,-420,-470]))+b*far*(1-.35*max(0,x)/960)+4*math.sin(d*1.3+i*2.3)
        n=int(round(p*8))+(i*3)%4; po=(0,1,2,3)[n%4]
        S.sprite(S.gs[po],x,y,scale=.135*far*(1+.06*math.sin(i*5.)),rot=-3-(5 if x>150 else 0),z=2600)
def crow(S,p,t,**fx):
    if t<CROW: return
    k=int(round((p-PERCH)*8)); x1,y1=sx(TWX),sy(TWY); s=.235
    if k<0:
        u=(t-CROW)/(PERCH-CROW); v=1-(1-u)**1.5; x=995+(x1-995)*v; y=-318+34*math.sin(math.pi*min(1,v*1.25))*(v<.8)+(y1-24+318)*(max(0,v-.45)/.55)**1.7; n=int(round((p-CROW)*8)); po=('down','up','mid','down','up','flare')[min(n,5)]
        S.sprite(S.cr[po],x,y,scale=s,flip=True,rot=(4,2,0,6,14,6)[min(n,5)],z=2600,**fx); return
    po='flare' if k==0 else 'half' if k==1 else 'sit'; d=nod(p)
    S.sprite(S.cr[po],x1-.35*d*K,y1+d*K,scale=s,flip=True,rot=(3,0,0)[min(k,2)],anchor=(.5+(4 if k==0 else 14)/480.,.5+75/480.),z=2600,**fx)
def powder(S,p):
    """a little snow falls from the twig"""
    d=p-PERCH
    if d<0 or d>1.: return
    k_=dusk(p); L=[]
    for i in range(30):
        r=lambda n:rnd(i,'pow'+n); d_=d-.10*r('t')
        if d_<0: continue
        L.append((sx(TWX)+(-16+34*r('x'))+(r('v')-.5)*34*d_,sy(TWY)+(1+17*r("y"))+34*d_+150*d_*d_*(.55+.6*r('g')),(6.5+8*r('s'))*(1-.3*d),360*r('r'),max(0.,min(1.,(1.05-d)*3))))
    if L: L=np.array(L); S.points(L[:,:2],L[:,2],np.array([(.70,.79,.94,a*.95) for a in L[:,4]]),rot=L[:,3],img=S.flk[2],z=2600)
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
BX=-94      # in the wide picture he works a hand's breadth further from the oak
_P=[(1980.,2478.),(2320.,2408.),(2930.,2384.),(3260.,2215.),(3480.,2092.),(3650.,2016.),(3776.,1976.)]; HP=_P[1]
FR=((HP[0]+165,HP[1]+10),(HP[0]-150,HP[1]-22)); WX=2850.; FB=((WX+70,2330.),(WX-165,2356.)); WB0=(WX,2344.)
WR1=Way(_P[:2],sr,1029,CUT-.25,AT,2)      # two steps to his friend
WR2=Way(_P[1:],sr,1029,GOR,INR,7,start=FR,soft=.4)      # and follows him home
WB=Way([(2858.,2340.),(3260.,2196.),(3480.,2090.),(3640.,2018.),(3774.,1978.)],sb,800,GOB,INB,5,start=FB)
WR1.start_=[(sx(x),sy(y)) for x,y in FR]; WB.start_=[(sx(x),sy(y)) for x,y in FB]
STRIKE=(-172,-150,96); ARM=(-20,0,0,1,1); UPR=dict(upper=23,head=-6)
def mix2(a,b,u): return tuple(x+(y-x)*u for x,y in zip(a,b))
def aim(S,Q,M,part,tip,target):
    """turn one arm so that its hand (part pixels) lies on a point of the stage: (degrees, dx, dy, sx, sy)"""
    P_=S.red.parts[part]; T=np.linalg.inv(M['torso'])@np.array([*target,1.]); a0,b0=P_['at'],P_['pivot']; dx,dy=T[0]-a0[0],T[1]-a0[1]; vx,vy=tip[0]-b0[0],tip[1]-b0[1]; a=math.degrees(math.atan2(dy,dx)-math.atan2(vy,vx)); k=min(max(math.hypot(dx,dy)/math.hypot(vx,vy),.8),1.22); return ((a+180)%360-180,0,0,k,1)
def legs_red(S,p,px,py,h,q,A,B):
    M=S.red.solve(px,py,h,q,flip=True,jitter=0,t=p,seed=3); q['legL']=reach(S.red,M,'torso','legL',(179,587),(88,374),A,False); q['legR']=reach(S.red,M,'torso','legR',(319,577),(58,318),B,False); return M
def walk_red(S,p,way):
    (X,Y),(a,la),(b,lb),f=way.feet(p); s=sr(Y); h=1029*s*K; lift=26*s; w=math.cos(math.pi*f)*(1 if int(min(max((p-way.t0)/way.dt,0),way.n-1e-6))%2 else -1); q=dict(head=4,armN=(-72+17*w,0,0,.9,1)); q['torso']=(3+1.5*math.cos(math.pi*f),0,-12*math.sin(math.pi*f)+10); q['armD']=9*w; px,py=sx(X+3*s),sy(Y)
    fa=lambda F,l,far:(sx(F[0]+(24 if far else -16)*sr(F[1])),sy(F[1]-(40 if far else 0)*sr(F[1])-lift*l))
    legs_red(S,p,px,py,h,q,fa(a,la,False),fa(b,lb,True)); return px,py,h,q,Y
def blue_at(S,p,X,Y,A,B,upper,head,skirt=14,dy=0.):
    s=sb(Y); h=677*s*K; q=dict(upper=upper,head=head,skirt=(skirt,0,-22+dy)); px,py=sx(X),sy(Y); M=S.blue.solve(px,py,h,q,flip=True,jitter=0,t=p,seed=4); q['legF']=reach(S.blue,M,'skirt','legF',(200,120),(62,372),A,False); q['legB']=reach(S.blue,M,'skirt','legB',(262,165),(352,412),B,False); return px,py,h,q,Y
def walk_blue(S,p,way):
    (X,Y),(a,la),(b,lb),f=way.feet(p); s=sb(Y); lift=30*s; fa=lambda F,l,far:(sx(F[0]+(20 if far else -26)*sb(F[1])),sy(F[1]-(22 if far else 0)*sb(F[1])-lift*l)); return blue_at(S,p,X,Y,fa(a,la,True),fa(b,lb,False),23,-6,14+1.6*math.cos(math.pi*f),-9*math.sin(math.pi*f))
def load(S,p):
    """the bundle: on the ground, in the older man's hand, on the younger one's back. -> matrix, or None in the house. One thing on one path, it never jumps"""
    if p>=INB+.25: return None
    G=mat(sx(2607+BX+262),sy(2193+140),0,K,K,262,140)
    if p<UPB: return G if p<GRIP else mat(sx(2607+BX+262)-(12 if p<GRIP+.125 else 21),sy(2193+140)-(8 if p<GRIP+.125 else 20),11 if p<GRIP+.125 else 24,K,K,262,140)      # by its thick end, the tail still on the ground
    px,py,h,q,Y,o=blue(S,max(p,ONB)); M=S.blue.solve(px,py,h,q,flip=True,jitter=0,t=p,seed=4); k=h/677; a=S.blue.point(M,'upper',318,150); E=(a[0]-6*k,a[1]-48*k,44,.95*k)
    if p>=ONB: return mat(E[0],E[1],E[2],E[3],E[3],262,140)
    u=[.34,.72,.96][min(int(round((p-UPB)*8)),2)]; x0,y0=sx(2607+BX+262)-21,sy(2193+140)-20; return mat(x0+(E[0]-x0)*u-22*math.sin(math.pi*u),y0+(E[1]-y0)*u,24+(E[2]-24)*u+4*math.sin(math.pi*u),K+(E[3]-K)*u,K+(E[3]-K)*u,262,140)
HOLD=((44,112),(50,116),(78,132),(100,144),(112,150))      # where he takes hold of the bundle, its own pixels
def red(S,p):
    """-> (px,py,h,pose,Y,options) or None when he is in the house. His head is the painted one all the time; it only tilts a few degrees"""
    n=lambda t0:int(round((p-t0)*8)); hide={'bundle','armO','beltk','armN'}; X,Y=R0; px,py,h=sx(X),sy(Y),1029*K; o=dict(swap={},hide=hide); lean=lambda a,**k:dict(torso=a,legL=-a,legR=-a,**k)
    if p<CUT:
        q={}; up=lean(2.2,armU=(14,4,-14),head=-2); mid=lean(-1,armU=(-84,-150,76),head=-3); hit=lean(-5,armU=STRIKE,head=-5)
        if UP<=p<HIT-.125: q=lean(1.2,armU=(8,2,-8)) if p<UP+.125 else up
        elif p<UP: q={}
        elif p<HIT: q=mid
        elif p<UP2: q=hit
        elif p<UP2+.125: q=mid
        elif p<HIT2-.125: q=up
        elif p<HIT2: q=mid
        else: q=hit
        if p>=FIRST: q=lean([-3,-1.5][min(n(FIRST),1)],armU=STRIKE,head=[3,8][min(n(FIRST),1)])      # something white comes down: he looks up
        if p>=HAND:      # the hand leaves the hook in the wood and opens under it
            hide^={'armU','hook','armN'}; q=lean([-1.5,-2,-2.4][min(n(HAND),2)],armN=[(-38,30,10,.86,1),(-14,8,2,.95,1),ARM][min(n(HAND),2)],head=[8,6,4,1][min(n(HAND),3)])
        if p>=LAND: q=lean(-3,armN=(ARM[0]-[4,2,1][min(n(LAND),2)],)+ARM[1:],head=[-2,-5,-7][min(n(LAND),2)])
        return px,py,h,q,Y,o
    hide^={'hook','armU','armN','beltk'}; o['flip']=True
    if p>=INR:
        k=n(INR)
        if k>1: return None
        X,Y=[(3782,1962),(3798,1956)][k]; o['inside']=[.62,.40][k]; s=.285-.01*k; return sx(X),sy(Y),1029*K*s,dict(armN=(-60,0,0,.9,1),head=3,legL=6,legR=-6),Y,o
    if p<AT: return (*walk_red(S,p,WR1),o)
    if p<GOR:      # he takes the bundle at its thick end and puts it on his friend's back
        X,Y=HP; s=sr(Y); h=1029*s*K; k=n(GRIP); lift=p>=UPB; q=dict(torso=(21 if k in(0,1) else 3 if k<0 else [7,3,0][min(k-2,2)],0,(74 if k in(0,1) else 14 if k<4 else 8)),head=-2 if k<5 else 3); px,py=sx(X),sy(Y); A,B=WR1.start_[0],WR1.start_[1]
        M=legs_red(S,p,px,py,h,q,A,B)
        if k<0: q['armN']=(-40,0,0,.95,1)
        elif p<GOB: L_=load(S,p); q['armN']=aim(S,q,M,'armN',(70,120),tuple((L_@np.array([*HOLD[min(max(k,0),4)],1.]))[:2]))
        else: q['armN']=[(-20,0,0,1,1),(-45,0,0,.95,1)][min(n(GOB),1)]
        return px,py,h,q,Y,o
    return (*walk_red(S,p,WR2),o)
def pull(p):
    """he draws the cord tight, again and again, with his whole back: down, haul, hold, give"""
    return [0,-2.5,5,10,11.5,11.5,6][int(round(p*8))%7]
def blue(S,p):
    n=lambda t0:int(round((p-t0)*8)); sw={}; hide={'bundle','hands','backb'}; o=dict(swap=sw,hide=hide,flip=False); X,Y=B0 if p<CUT else (B0[0]+BX,B0[1]); px,py,h=sx(X),sy(Y),677*K; o['cord']=p<TURNB-.125
    if p<TURNB: u=pull(p) if p<TURNB-.125 else 5.; return px,py,h,dict(upper=u,head=-u*.35),Y,o
    o['flip']=True; sw['skirt']='b'
    if p<GOB:
        k=n(ONB); st=WB.start_; up,hd,sk,dy=(12,2,8,0) if p<TURNB+.125 else (17,0,10,6) if k<-3 else (27,-4,13,10) if k<0 else [(34,-8,15,26),(27,-8,14,14),(23,-6,14,2)][min(k,2)]; o['strap']=k>=1
        r=blue_at(S,p,WB0[0],WB0[1],st[0],st[1],up,hd,sk,dy)
        if p<TURNB+.125: r[3]['root']=(0,0,0,.55,1)      # seen from the front for one pose: he turns
        return (*r,o)
    o['strap']=1
    if p>=INB:
        k=n(INB)
        if k>1: return None
        X,Y=[(3786,1962),(3802,1956)][k]; o['inside']=[.62,.40][k]; s=.355-.012*k; return sx(X),sy(Y),677*K*s,dict(UPR,skirt=(14,0,-22),legF=(-30,68,20,1,1.06),legB=(20,-10,-4)),Y,o
    return (*walk_blue(S,p,WB),o)
def shade(S,at,w,z,snow=False,k=1.):
    """a small dark place under each sole and a faint one between them; on the snow it only takes the light away"""
    (ax,ay),(bx,by)=at; m=((ax+bx)/2,(ay+by)/2); q=[(ax,ay),(bx,by),m]; z_=[(w*.62,w*.17),(w*.62,w*.17),(w*1.5+abs(ax-bx)*.6,w*.36)]
    if snow: S.points(q,z_,[(1,.34,1,.95),(1,.34,1,.95),(1,.55,1,.75)],z=z,blend='mul')
    else: S.points(q,z_,[(.04,.04,.06,.80*k),(.04,.04,.06,.80*k),(.05,.05,.08,.34*k)],z=z)
SOLES=dict(r=(('legL',88,366),('legR',58,310)),b=(('legF',62,366),('legB',352,406)))
def polefx(S,p,**fx):
    j=S.J['pole']; a=0; px,py=1440,2452
    if p>=CUT: a,px,py=36,985,2512      # it lies where he left it, away from the way home
    else:
        for t0 in(HIT,HIT2): k=int(round((p-t0)*8)); a+=2.2 if k==0 else -.9 if k==1 else 0
    S.sprite(S.pole,sx(px),sy(py),scale=K,anchor=((px-j['x'])/j['w'],(py-j['y'])/j['h']),rot=a,z=0,**fx)
def stuck(S,p,**fx):
    """the billhook stays in the wood when the hand leaves it"""
    if HAND<=p<CUT: M=S.red.solve(sx(R0[0]),sy(R0[1]),1029*K,red(S,HIT2)[3],jitter=0); S.sprite_m(C+'red3_rig/hook_w.png',M['hook'],z=0,edge=0.,**fx)
def cords(S,M,z,p):
    a=S.blue.point(M,'upper',78,432); e=(sx(2757+(BX if p>=CUT else 0)),sy(2292)); S.draw2d(lambda c:[c.drawLine(a[0]-e[0],a[1]-e[1],0,0,skia.Paint(AntiAlias=True,StrokeWidth=w,Color=col,Style=skia.Paint.kStroke_Style)) for w,col in((2.6,skia.Color(66,44,30)),(1.2,skia.Color(196,170,120)))],x=e[0],y=e[1],w=300,h=300,z=z)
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
        if not inside: Q=S.red if who=='r' else S.blue; M=Q.solve(px,py,h,q,flip=o.get('flip',False),jitter=0,t=p,seed=3); shade(S,[Q.point(M,*a) for a in SOLES[who]],300*K*h/(1029*K if who=='r' else 700*K),z,black==0.,1. if o.get('flip') else .7)
        if who=='b' and not inside:
            if p<CUT: S.sprite(S.bun,sx(2607),sy(2193),scale=K,anchor=(0,0),z=z,tint=tint)
            else: S.sprite_m(C+'blue2_rig/bundle.png',load(S,p),z=z,edge=0.,tint=tint)
        M=(S.red if who=='r' else S.blue).draw(px,py,h,t=t,pose=q,seed=3 if who=='r' else 4,flip=o.get('flip',False),hide=o['hide'],swap=o['swap'],jitter=.3 if p<CUT else .12,parts_fx=dict(legL=dict(crop=(0,.105,1,1)),legR=dict(crop=(0,.125,1,1))) if who=='r' and o.get('flip') else dict(legF=dict(crop=(0,.385,1,1))) if who=='b' and .2<p<TURNB else None,**fx)      # walking, the strip of apron above his knees must not look out at the sides
        if who=='b' and o.get('cord') and black is None: cords(S,M,z,p)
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
            pa=skia.Path(); w=(-1+i*.4)*.6; ph=i*1.9
            for j in range(29):
                u=j/28.; y=-u*H; x=(2.2+13*u)*w*math.cos(u*3.1+ph*.6)+u**1.6*58+(1.2+8*u)*math.sin(u*8.5-q*1.7)+(1+5*u)*math.sin(u*13+ph-q*1.1); (pa.moveTo if j==0 else pa.lineTo)(x,y+190)
            al=min(245,(66,50,60,46,62,50)[i]*a*(1+.25*k)); sh=skia.GradientShader.MakeLinear([(0,190),(0,190-H*(.72+.28*rnd(i,'sm')))],[skia.Color(*[int(v*al/255) for v in g],int(al)),skia.Color(0,0,0,0)]);      # the colour is laid down already multiplied by its cover, as the engine wants it
            c.drawPath(pa,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=(9.,5.,7.,11.,4.,6.)[i],Shader=sh,StrokeCap=skia.Paint.kRound_Cap,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,2.4)))
    S.draw2d(f,res=2,x=sx(4312),y=sy(890)-190,w=420,h=420,z=ZH)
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
    q=red(S,max(p,LAND+.25)); M=S.red.solve(q[0],q[1],q[2],q[3],t=max(p,LAND),seed=3,jitter=.3); hx,hy=S.red.point(M,'armN',*S.palm)
    if p<LAND: d=LAND-p; x=hx+26*math.sin(d*2.6)*min(1,d*1.4)+10*d; y=hy-300*d; r=d*70; z=.55+.45*min(1,(p-FIRST)*2)
    else: x,y,r,z=hx,hy,0,1
    s=S.project(x,y,0); S.points([s],(33*z if p<CLOSE-.125 else 17)*S.cam[3],(1,1,1,1),rot=r,img=S.flk[6],screen=True)
def near(S,t):
    """the first picture leans in on the man and his open hand until they are alone in it"""
    u=smoother(prog(t,.2,1.95)); zm=math.exp(math.log(2.)*u)*(1+.05*prog(t,1.95,CUT)); w=(1-1/zm)*2; x,y=-455*w,205*w; S.camera(.15*x,.15*y,0,zoom=zm); S.shake=(-.85*x*zm,-.85*y*zm)      # hardly any shift between the layers: at this size it would open the seams behind the oak
def draw(S,t):
    p=step(t); S.shake=(0.,0.); u=smoother(prog(t,.4,10.4)); near(S,t) if t<CUT-1e-6 else S.camera(11*u,-4*u,46*u); k=dusk(p); amt=lying(p)
    with S.group(keep=True) as A:
        bgmesh(S,S.bg2); treetop(S,S.bg2,p); twig(S,p); geese(S,p,t); crow(S,p,t); people(S,p); smoke(S,p); lay(S,S.ltree,S.J['ltree'],ZL); cottage(S,p); men(S,p,t); stuck(S,p); polefx(S,p); leaf(S,p); lay(S,S.oak,S.J['oak'],ZO)
    with S.group(keep=True) as N:
        bgmesh(S,S.s2_bg); treetop(S,S.s2_bg,p); crow(S,p,t,tint=(0,0,0)); q=prints(S,p); people(S,p,tint=(0,0,0))
        for x,y,Y,s in q: S.points([(x,y)],[36*s+3],(1,1,1,.85),img=S.step_,z=zy(Y),rot=-12,blend='mul')
        lay(S,S.ltree,S.J['ltree'],ZL,tint=(0,0,0)); lay(S,S.s2_ltree,S.J['ltree'],ZL); lay(S,S.house,S.J['house'],ZH,tint=(0,0,0)); lay(S,S.s2_house,S.J['house'],ZH)
        men(S,p,t,0.); stuck(S,p,tint=(0,0,0)); polefx(S,p,tint=(0,0,0)); lay(S,S.oak,S.J['oak'],ZO,tint=(0,0,0)); lay(S,S.s2_oak,S.J['oak'],ZO)
    with S.group(keep=True) as Lg: lights(S,p)
    S.shader(GRADE,dict(A=A['tex'],N=N['tex'],Lm=Lg['tex'],k=k,amt=amt,hor=.60))
    lamps(S,p); powder(S,p); snowfall(S,p,False); hero(S,p); snowfall(S,p,True)
    S.post.update(bloom=.40,vig=.18,paper=.40,sat=1.12,contrast=1.04,expo=1.05)
