"""the gold of his eyes breaks like a shell: the ring eyes (one picture, both eyes) are cut into pieces that crack, stand apart and fall. Made in memory from eyes_goldwide.png"""
import numpy as np, math, cv2
from kit import *
EYE=((145.,165.),(459.,164.)); NP=8
def make(S,path):
    a=cv2.cvtColor(cv2.imread(path,-1),cv2.COLOR_BGRA2RGBA); H,W=a.shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); g=np.random.default_rng(5); n=cv2.GaussianBlur(g.random((H,W)).astype(np.float32),(0,0),7); n=(n-n.mean())/n.std()*5; lab=np.zeros((H,W),int)-1; best=np.full((H,W),1e9); sec=np.full((H,W),1e9); C=[]
    for e,(ex,ey) in enumerate(EYE):
        for i in range(NP):
            t=2*math.pi*(i+.7*g.random())/(NP-1); r=0. if i==0 else (62+26*g.random())*(1. if e==0 else .84); x,y=ex+r*math.cos(t),ey+r*.80*math.sin(t); d=np.hypot(xx-x,yy-y)+n; m=(abs(xx-ex)<158); d=np.where(m,d,1e8); b=d<best; sec=np.where(b,best,np.minimum(sec,d)); lab[b]=len(C); best=np.where(b,d,best); C.append((e,i,x,y))
    al=a[...,3]/255.; gap=sec-best; P=[]
    for j,(e,i,x,y) in enumerate(C):
        k=np.clip((lab==j)*gap/2.2,0,1)*al; q=np.argwhere(k>.05)
        if len(q)<60: continue
        (y0,x0),(y1,x1)=q.min(0),q.max(0)+1; o=a[y0:y1,x0:x1].copy(); o[...,3]=(k[y0:y1,x0:x1]*255).astype(np.uint8); ed=np.clip(gap[y0:y1,x0:x1]/6.,.35,1)[...,None]; o[...,:3]=(o[...,:3]*ed).astype(np.uint8); P.append((S.tex(np.ascontiguousarray(o),key=f'gold9_{j}'),x0,y0,(x0+x1)/2.,(y0+y1)/2.,e,j))
    K=[]
    for lv in range(3):                                            # the cracks: first round the middle, then to the rim, then wide
        rr=np.minimum(np.hypot(xx-EYE[0][0],yy-EYE[0][1]),np.hypot(xx-EYE[1][0],yy-EYE[1][1])); w=(3.2,4.6,8.5)[lv]*np.clip(((60,130,160)[lv]-rr)/30.,0,1); o=np.zeros((H,W,4),np.uint8); o[...,:3]=(34,14,8); o[...,3]=(np.clip(w-gap+.5,0,1)*(gap<30)*al*255).astype(np.uint8); K.append(S.tex(o,key=f'gold9k{lv}'))
    return dict(P=P,K=K)
def cracks(S,M,lv): S.sprite_m(S.gold9['K'][lv],M)
def _T(x,y): return np.array([[1,0,x],[0,1,y],[0,0,1.]])
def fall(S,M,u):
    """u: seconds since they broke. Two poses they stand apart with his own eyes behind them, then they fall one after the other"""
    M=np.asarray(M,float); sc=math.sqrt(abs(np.linalg.det(M[:2,:2])))
    for img,x0,y0,cx,cy,e,j in S.gold9['P']:
        g=np.random.default_rng(100+j).random(6); c=M@np.array([cx,cy,1.]); m=M@np.array([*EYE[e],1.]); d=(c-m)[:2]; a=u-.20-.34*g[0]; k=pick(step(u),[(0,.10),(.125,.18)]); off=d*k; rot=(g[1]-.5)*14*k/.18; z=1.
        if a>0: off=off+np.array([(d[0]*1.1+(g[2]-.5)*50)*min(a*1.6,1.),-60*a+1150*a*a]); rot+=(g[3]-.5)*620*a; z=1+.35*a; 
        if off[1]>900: continue
        r=math.radians(rot); co,si=math.cos(r)*z,math.sin(r)*z; Q=_T(c[0]+off[0],c[1]+off[1])@np.array([[co,-si,0],[si,co,0],[0,0,1.]])@_T(-c[0],-c[1])@M@_T(x0,y0); S.sprite_m(img,Q,tint=(1.18,1.0,.62),shadow=.45,shadow_off=(5+20*max(a,0),8+26*max(a,0)),shadow_blur=6,emit=.12)
