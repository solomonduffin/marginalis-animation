"""the painted land of the page: one green meadow with a high horizon, laid over the ruled lines and leaving a bare margin; a pale road through it; and the small dark patch under a foot, the stool. Processor only, half a minute. -> assets/plates/s34/cast/land.png, foot.png, stool.png (540 px a unit)"""
import numpy as np,cv2; from PIL import Image
O='assets/plates/s34/cast/'; K=540; W,H=2880,1620; rng=np.random.default_rng(3); INK=np.array([40,44,22.])
X,Y=np.meshgrid((np.arange(W)+.5)/K-W/2/K,H/2/K-(np.arange(H)+.5)/K); X=X.astype(np.float32); Y=Y.astype(np.float32)
def noise(s,h=H,w=W): a=cv2.resize(rng.normal(size=(int(h/s*2)+4,int(w/s*2)+4)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); return (a-a.mean())/a.std()
def line1(n,s): a=np.interp(np.linspace(0,1,n),np.linspace(0,1,int(n/s)+3),rng.normal(size=int(n/s)+3)); return cv2.GaussianBlur(a[None].astype(np.float32),(0,0),s*.4)[0]
sm=lambda a,b,x: (lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def tile():
    m=np.asarray(Image.open('assets/cut/s21/meadow.png').convert('RGB')).astype(np.float32)[140:232,700:1380]; m=cv2.resize(m,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC); mh,mw=m.shape[:2]; A=np.zeros((H,W,3),np.float32); B=np.zeros((H,W,1),np.float32)
    wx=np.minimum(np.arange(mw),np.arange(mw)[::-1])/90.; wy=np.minimum(np.arange(mh),np.arange(mh)[::-1])/36.; mk=(np.clip(wx,.004,1)[None]*np.clip(wy,.004,1)[:,None])[...,None]
    for y in range(-40,H,mh-50):
        for x in range(-int(rng.integers(60,900)),W,mw-150):
            q=m[:,::-1] if rng.random()<.5 else m; q=q[::-1] if rng.random()<.5 else q; x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+mw),min(H,y+mh)
            if x1<=x0 or y1<=y0: continue
            A[y0:y1,x0:x1]+=(q*mk)[y0-y:y1-y,x0-x:x1-x]; B[y0:y1,x0:x1]+=mk[y0-y:y1-y,x0-x:x1-x]
    A/=np.maximum(B,1e-4); return A
A=tile(); g=A.mean(-1,keepdims=True); A=(g+(A-g)*.62)*np.array([1.62,1.36,1.10])
# the wash: pale and warm in the middle and far away, deep in front
base=np.array([150,172,112.]); far=sm(-1.1,.45,Y); n1,n2,n3=noise(220),noise(46),noise(9)
A=A*(1-.55*far[...,None])+(base*(1+.05*n2+.03*n3)[...,None])*(.55*far)[...,None]
pool=np.exp(-(((X-.35)/1.15)**2+((Y+.02)/.55)**2)); T=.93+.05*n1+.02*n2-.17*sm(-.75,-1.45,Y)+.17*pool; A*=T[...,None]; A+=pool[...,None]*np.array([14,8,-6.])
# rolling ground: the edge of a rise, dark below it like a painter's modelling, a broken ink line on it
def rise(f,a,b,k=1.):
    global A
    x=np.arange(W)/K-W/2/K; e=f(x)+line1(W,60)*.010+line1(W,9)*.0022; d=(e[None]-Y)*K; on=(sm(a,a+.35,x)*(1-sm(b-.35,b,x)))[None]*k; A*=(1-on*.24*np.exp(-np.clip(d,0,999)/46.)*(d>0))[...,None]; A*=(1+on*.13*np.exp(-np.clip(-d,0,999)/30.)*(d<=0))[...,None]
    w=1.5+.8*line1(W,40); l=np.clip(w[None]-abs(d)+.5,0,1)*on*(line1(W,90)>-.7)[None]*.8; A=A*(1-l[...,None])+INK*l[...,None]
    for _ in range(int((b-a)*K/26)):
        q=int(rng.uniform((a+.2+W/2/K)*K,(b-.2+W/2/K)*K)); y=int((H/2/K-e[np.clip(q,0,W-1)])*K); tuft(q,y,.8)
def tuft(q,y,s=1.,col=(58,82,36)):
    for j in range(int(rng.integers(3,6))): cv2.line(A,(int((q+rng.uniform(-6,6)*s)*8),y*8),(int((q+rng.uniform(-13,13)*s)*8),int((y-rng.uniform(9,24)*s)*8)),tuple(float(c) for c in np.array(col)*rng.uniform(.8,1.2)),2 if s<1.3 else 3,cv2.LINE_AA,3)
A=np.ascontiguousarray(A.astype(np.float32))
rise(lambda x:.30+.05*np.sin(x*2.1+1.),.55,2.6,.8); rise(lambda x:-.46-.07*np.sin(x*1.7),-2.6,.1,.9); rise(lambda x:-.62+.10*np.sin(x*1.5+.6),.1,2.7,.9)
# the road: bare vellum with dark sides
P=np.array([(-1.75,-1.60),(-1.25,-1.20),(-.55,-.80),(.25,-.60),(1.00,-.50),(1.58,-.22),(1.72,.10),(1.90,.42),(1.98,.60)]); w_=np.array([.17,.150,.120,.098,.082,.062,.050,.036,.026])
from scipy.interpolate import PchipInterpolator as I
s=np.linspace(0,1,len(P)); u=np.linspace(0,1,700); px,py,pw=I(s,P[:,0])(u),I(s,P[:,1])(u),I(s,w_)(u); D=np.full((H,W),9.,np.float32)
for i in range(0,700,3):
    x0,x1=[int(np.clip((px[i]+q*.5+W/2/K)*K,0,W)) for q in(-1,1)]; y0,y1=[int(np.clip((H/2/K-py[i]-q*.4)*K,0,H)) for q in(1,-1)]
    if x1>x0 and y1>y0: v=np.s_[y0:y1,x0:x1]; D[v]=np.minimum(D[v],np.hypot(X[v]-px[i],(Y[v]-py[i])*1.35)-pw[i])
D=D*K+n2*2.4+n3*1.0; r=np.clip(.5-D,0,1)[...,None]; road=np.array([216,194,150.])*(1+.035*n2+.03*n3-.02*n1)[...,None]*(1-.20*np.exp(-np.clip(-D,0,99)/9.))[...,None]; A=A*(1-.16*np.exp(-np.clip(D,0,99)/14.)*(D>0))[...,None]; A=A*(1-r)+road*r
l=np.clip(1.9+.5*n2-abs(D)+.3,0,1)*(noise(130)>-.55)*.75; A=A*(1-l[...,None])+np.array([70,50,28.])*l[...,None]; A=np.ascontiguousarray(A.astype(np.float32))
# grass and small flowers, larger towards us, none in the quiet middle
F=[(232,222,196),(196,60,44),(222,176,72),(70,92,160)]
for _ in range(620):
    x,y=rng.uniform(-2.55,2.55),rng.uniform(-1.42,.5); k=.55+.9*np.clip((.5-y)/1.9,0,1); q,z=int((x+W/2/K)*K),int((H/2/K-y)*K)
    if D[min(z,H-1),min(q,W-1)]<14 or (((x-.35)/1.35)**2+((y-.0)/.50)**2<1 and rng.random()<.85): continue
    tuft(q,z,k)
    if rng.random()<.34*k:
        c=F[int(rng.choice(4,p=(.5,.2,.2,.1)))]
        for j in range(int(rng.integers(2,5))):
            a,b=q+rng.uniform(-13,13)*k,z-rng.uniform(16,34)*k; cv2.line(A,(int(q*8),z*8),(int(a*8),int(b*8)),(60.,84.,38.),1,cv2.LINE_AA,3)
            for h in np.arange(5)*1.257: cv2.circle(A,(int((a+np.cos(h)*2.7*k)*8),int((b+np.sin(h)*2.7*k)*8)),int(2.3*k*8),tuple(float(v)*rng.uniform(.9,1.05) for v in c),-1,cv2.LINE_AA,3)
            cv2.circle(A,(int(a*8),int(b*8)),int(1.5*k*8),(214.,170.,60.) if c!=F[2] else (150.,80.,30.),-1,cv2.LINE_AA,3)
# where the paint ends: a wet edge, the pigment dark along it; the horizon in ink
x=np.arange(W)/K-W/2/K; top=.45+.035*np.sin(x*2.3+.4)+.13*sm(1.0,1.9,x)-.06*sm(2.2,2.6,x)+line1(W,70)*.012+line1(W,8)*.002; d0=(top[None]-Y)*K
E=np.minimum.reduce([(X+2.60)*K+n1*4+n2*3,(2.60-X)*K+n1*4-n2*3,(Y+1.435)*K+n1*3+n2*3]); d=np.minimum(d0,E); al=np.clip(d+.5,0,1); wet=np.exp(-np.clip(E,0,99)/5.)*(E>-1); A*=(1-.28*wet)[...,None]
k=np.clip(2.5+.5*n2-d0,0,1)*(d0>-1); A=A*(1-.88*k[...,None])+INK*.88*k[...,None]; dry=np.clip(1-.35*np.clip(1-E/30.,0,1)*(n3>.6),0,1); al=al*(.86+.05*n2.clip(-1,1))*dry
Im=np.ascontiguousarray(np.dstack([A,al*255]).clip(0,255).astype(np.uint8))
for _ in range(210):
    q=int(rng.uniform(60,W-60)); z=int((H/2/K-top[q])*K)+3
    for j in range(3): cv2.line(Im,((q+int(rng.integers(-3,4)))*8,z*8),((q+int(rng.integers(-7,8)))*8,(z-int(rng.integers(7,17)))*8),(62,82,34,255),2,cv2.LINE_AA,3)
Image.fromarray(Im).save(O+'land.png')
# the dark under a foot: a few strokes of the brush
f=np.zeros((90,320),np.float32)
for i in range(46): t=(i+.5)/46*2-1; h=(1-t*t)**.5; cx=160+t*140; hh=26*h*rng.uniform(.75,1.1); cv2.line(f,(int((cx-hh*.7)*8),int((45+hh)*8)),(int((cx+hh*.7)*8),int((45-hh)*8)),float(rng.uniform(.55,.95)),3,cv2.LINE_AA,3)
yy,xx=np.mgrid[:90,:320]; soft=np.clip(1.15-np.hypot((xx-160)/150,(yy-45)/32),0,1)**.8*.55; f=np.clip(np.maximum(f*.8,soft),0,1); Image.fromarray(np.dstack([np.full((90,320,3),(34,42,20)),f*255]).astype(np.uint8)).save(O+'foot.png')
# a stool of three boards
bm=np.asarray(Image.open('assets/cut/s02/roof/beam_v3.png').convert('RGB')); st=np.zeros((210,230,4),np.uint8)
def board(q,k,o):
    M=cv2.getPerspectiveTransform(np.float32([(20+o,10),(250+o,10),(250+o,bm.shape[0]-10),(20+o,bm.shape[0]-10)]),np.float32(q)); t=cv2.warpPerspective(bm,M,(230,210),flags=cv2.INTER_AREA).astype(np.float32)*k; m=np.zeros((210,230),np.uint8); cv2.fillPoly(m,[np.int32(np.array(q)*8)],255,cv2.LINE_AA,3); cv2.polylines(m,[np.int32(np.array(q)*8)],True,255,5,cv2.LINE_AA,3); L=np.zeros_like(m); cv2.polylines(L,[np.int32(np.array(q)*8)],True,255,5,cv2.LINE_AA,3); a=(m/255.)[...,None]; l=(L/255.)[...,None]; t=t*(1-l)+np.array([44,24,14.])*l; st[...,:3]=(st[...,:3]*(1-a)+t*a).clip(0,255); st[...,3]=np.maximum(st[...,3],m)
board([(48,40),(72,40),(44,204),(18,204)],.85,0); board([(158,40),(182,40),(212,204),(186,204)],.75,60); board([(40,108),(190,108),(192,126),(38,126)],.7,20); board([(8,12),(222,12),(222,44),(8,44)],1.15,90); Image.fromarray(st).save(O+'stool.png')

