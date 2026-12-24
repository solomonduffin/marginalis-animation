"""The valley floor in one-point perspective: wild (winding river, one ploughed patch) and ruled (canal and chequerboard). Vanishing point (0,YH)."""
import cv2, numpy as np; cv2.setNumThreads(4)
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
YH=-150.; H0=690.; TS=236.; TD=.262       # y=YH+H0/Z ; tile size on screen at Z=1 ; Z grows TD a tile
X0,X1,Y0,Y1=-1500,1500,-147,560; R=1.25    # plate box in stage units, pixels a unit
P='assets/plates/s06/v_'; O='assets/plates/s06/'
HAND=0.9                                    # a ruler held by hand: lines wander by this much at the front
def Zk(k): return 1+k*TD
def yk(k): return YH+H0/Zk(k)
def xk(X,k): return X/Zk(k)                 # X in stage units at the front edge
rgb=lambda f: np.asarray(Image.open(f).convert('RGB')).astype(np.float32)
def norm(a,mean,con=1.,sat=1.):
    a=a.copy(); g=a.mean(-1,keepdims=True); a=g+(a-g)*sat; return (a-a.reshape(-1,3).mean(0))*con+np.array(mean,np.float32)
def flatten(a,s=120): b=cv2.GaussianBlur(a,(0,0),s); return a-b+b.reshape(-1,3).mean(0)
def mir(a): a=np.concatenate([a,a[:,::-1]],1); return np.concatenate([a,a[::-1]],0)
def tex():
    ph=rgb('research/raw/landscapes/phebus_field_forest.jpg'); T={}
    T['wheat']=norm(ph[1600+775:1600+1150,560+120:560+900],(196,132,70),1.12,1.12)
    T['mush']=norm(ph[1600+640:1600+900,560+1720:560+2130],(74,112,72),1.15,1.25)
    T['mush2']=norm(ph[1600+1330:1600+1470,560+100:560+660],(74,112,72),1.15,1.25)
    m=Image.open(P+'meadow2.png').convert('RGBA'); m=np.asarray(m).astype(np.float32)[410:815,900:5300,:3]; T['grass']=flatten(m,60)
    f=np.asarray(Image.open(P+'field2.png').convert('RGBA')).astype(np.float32)[60:500,100:1500,:3]; T['plough']=flatten(f,80)
    w=np.asarray(Image.open(P+'water2.png').convert('RGBA')).astype(np.float32)[30:270,200:3400,:3]; T['water']=w
    return T
def grid():
    xs=np.linspace(X0,X1,int((X1-X0)*R),dtype=np.float32); ys=np.linspace(Y0,Y1,int((Y1-Y0)*R),dtype=np.float32); x,y=np.meshgrid(xs,ys); u=np.clip((y-YH)/500,0,1); x=x+HAND*u*noise(x.shape,46,71); y=np.maximum(y+HAND*u*noise(x.shape,46,72),-149.); Z=H0/(y-YH); return x,y,Z,x*Z,(Z-1)/TD
def wob(x,y,a=1.6): return cv2.resize(noise((x.shape[0]//2,x.shape[1]//2),34,71),(x.shape[1],x.shape[0]))*a
def samp(t,u,v,bl=0):
    t=mir(t); h,w=t.shape[:2]; a=cv2.remap(t,(u%w).astype(np.float32),(v%h).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    return a
def noise(shape,s,seed): r=np.random.RandomState(seed).rand(*[max(4,int(q/s)+3) for q in shape]).astype(np.float32); return cv2.resize(r,(shape[1],shape[0]),interpolation=cv2.INTER_CUBIC)*2-1
WILD=[(-150,20),(-138,70),(-124,190),(-108,250),(-92,120),(-74,-60),(-52,-130),(-20,40),(20,270),(66,400),(120,330),(176,110),(240,-30),(310,40),(390,240),(470,330),(560,250)]
from scipy.interpolate import PchipInterpolator, CubicSpline
_c=CubicSpline(*zip(*WILD)); 
def river(state,over=0.):
    """state (near,mid,far): 1 wild, 0 ruled. returns signed 'inside' field: >0 water, in units of local half width"""
    x,y,Z,X,K=grid(); hw=lambda yy:TS/2*(yy-YH)/H0
    if min(state)>0: pass
    ys=np.concatenate([np.linspace(-147,-60,170),np.linspace(-60,560,420)]); s=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1))
    a=state[0]*s((ys-196)/30)+state[1]*(1-s((ys-196)/30))*s((ys+20)/22)+state[2]*(1-s((ys+20)/22)); cx=_c(ys)*a
    wob=1+.20*np.sin(ys*.016+1)*a; w=hw(ys)*(1+.05*0)*np.where(a>0,wob*(1+.12*a),1)
    f=np.full(x.shape,-9.,np.float32)
    for yc,xc,ww,aa in zip(ys,cx,w,a):
        ry=max(1.6,ww*.40)*np.clip(aa,0,1)+1.2; i0=int((yc-ry*1.8-Y0)*R); i1=int((yc+ry*1.8-Y0)*R)+1; i0=max(0,i0); i1=min(x.shape[0],i1)
        if i1<=i0: continue
        j0=max(0,int((xc-ww*1.8-X0)*R)); j1=min(x.shape[1],int((xc+ww*1.8-X0)*R)+1); xx=x[i0:i1,j0:j1]; yy=y[i0:i1,j0:j1]
        d=1-np.sqrt(((xx-xc)/ww)**2+((yy-yc)/ry)**2); np.maximum(f[i0:i1,j0:j1],d,out=f[i0:i1,j0:j1])
    if min(state)<=0:                       # the ruled pieces have knife edges
        hh=hw(y); r=1-np.abs(x)/hh; b=np.zeros_like(x,bool)
        for st,lo,hi in((state[0],206,999),(state[1],-12,206),(state[2],-999,-12)):
            if st==0: b|=(y>lo)&(y<=hi)
        f=np.where(b,r,f)
    return f
def base(T):
    """rolling meadow with crest lines, a ploughed patch and a wheat patch, none of them straight"""
    x,y,Z,X,K=grid(); g=samp(T['grass'],x*1.35+400,y*1.35+100); shade=np.zeros_like(x); r=np.random.RandomState(4)
    for i,(yy,am,per,ph) in enumerate([(-112,5,210,0),(-84,9,300,2.),(-44,14,390,4.2),(14,20,520,1.),(96,26,640,3.3),(200,34,800,5.1),(330,30,900,.6),(450,26,1000,2.4)]):
        c=yy+am*np.sin(x/per*2+ph)+am*.6*np.sin(x/per*4.7+ph*2.3); d=(y-c); ht=(yy-YH)*.42+6; m=d>0; shade=np.where(m,.34*np.exp(-d/(ht*.55))-.20*np.clip((d-ht*.6)/ht,0,1),shade-.30*np.exp(d/(ht*.16)))
    g=g*(1+shade[...,None]*np.array([1.05,.8,.75])); return g
def patch(x,y,cx,cy,rx,ry,seed,amp=.16):
    a=np.arctan2((y-cy)/ry,(x-cx)/rx); r=np.random.RandomState(seed); q=1+amp*sum(r.uniform(-1,1)*np.sin(k*a+r.uniform(0,6)) for k in (2,3,4,5)); return q-np.sqrt(((x-cx)/rx)**2+((y-cy)/ry)**2)
def edge(img,f,unit,col,w,k):
    """dark line where f crosses 0; f in 'unit' stage px"""
    d=np.abs(f)*unit; e=np.clip(1-d/w,0,1)[...,None]*k; return img*(1-e)+np.array(col,np.float32)*e
def paintriver(img,f,T,hard=False):
    x,y,Z,X,K=grid(); hh=TS/2*(y-YH)/H0; w=samp(T['water'],X*1.1+500,(y*2.2+K*26)); w=norm(w,(78,140,168),.95,.95); w*=(1+.10*np.clip((y-0)/500,-1,1)[...,None]*-1)
    m=np.clip(f*hh*R/1.4,0,1)[...,None]; bank=np.clip(1-np.abs(f+.16)*hh/ (hh*.17+1.),0,1)[...,None]*(f<0.02)[...,None]
    img=img*(1-.62*bank)+np.array([70,64,34],np.float32)*.62*bank; img=img*(1-m)+w*m
    sh=np.clip(1-f*hh/(hh*.30+1.5),0,1)[...,None]*m; img=img*(1-.45*sh)+np.array([28,58,84],np.float32)*.45*sh
    fo=np.clip(1-np.abs(f*hh-(hh*.10+1))/(1.1+hh*.02),0,1)[...,None]*m; return img*(1-.55*fo)+np.array([214,232,232],np.float32)*.55*fo
def quay(img,near=True,mid=True,far=True):
    """dressed stone on both sides of the canal"""
    x,y,Z,X,K=grid(); ok=np.zeros_like(x,bool)
    if near: ok|=y>206
    if mid: ok|=(y<=206)&(y>-12)
    if far: ok|=y<=-12
    a=np.abs(X); s=(a>TS/2-2)&(a<TS/2+26)&ok; n=noise(x.shape,5,3)*9+noise(x.shape,40,5)*8; j=np.abs(((K*4)%1)-.5)*2; ln=np.clip((j-(1-.10*np.minimum(Z,4)))/.05,0,1)*(Z<5)
    c=np.array([222,208,178],np.float32)+n[...,None]; c=c*(1-.55*ln[...,None]); lip=np.clip(1-np.abs(a-(TS/2+26))/ (2.2*Z),0,1)*(a<TS/2+28)+np.clip(1-np.abs(a-(TS/2-1))/(2.2*Z),0,1)+.4*np.clip(1-np.abs(a-(TS/2+7))/(1.6*Z),0,1); c=c*(1-.75*np.clip(lip,0,1)[...,None])
    m=cv2.GaussianBlur(s.astype(np.float32),(0,0),.7)[...,None]; return img*(1-m)+c*m
def out(img,name,fade=True):
    x,y,Z,X,K=grid(); al=np.clip((y+147)/6,0,1)*255; img=img*(1-np.clip((Z-3)/60,0,.42)[...,None])+np.array([150,178,176],np.float32)*np.clip((Z-3)/60,0,.42)[...,None]
    Image.fromarray(np.dstack([img,al]).clip(0,255).astype(np.uint8)).save(O+name+'.png'); print(name,img.shape)
