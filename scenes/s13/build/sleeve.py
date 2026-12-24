"""24 Dec 04:50: the angels near the lens get ONE wide sleeve from shoulder to wrist (no more two tubes that overlap at the elbow). Real painted cloth: the pleated skirt of Starnina's golden angel (raw/dots.png) hangs from the arm. Lies along +x, pivot = shoulder, L = shoulder to wrist."""
import os,sys,json,numpy as np,cv2; cv2.setNumThreads(4)
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import parts as K
OUT='assets/cut/s13/parts/'; L=392; PX,PY=70,80; W,H=L+PX+40,360
X,Y=np.meshgrid(np.arange(W,dtype=np.float64)-PX,np.arange(H,dtype=np.float64)-PY); T=np.clip(X/L,0,1)
f=lambda xs,ys:K.sp(np.array(xs,float),np.array(ys,float),X)
top=f([-70,0,90,200,300,392,440],[-44,-46,-40,-37,-35,-34,-34]); bot=f([-70,0,80,170,250,320,372,440],[46,48,56,88,138,186,206,206])
def cuff(y): return np.interp(y,[-60,-34,0,40,90,140,180,200,240],[388,390,394,393,387,379,368,356,318]) # the opening edge
def cloth(src,l,r,y0,sc,flip=False):
    l,r=np.array(l,float),np.array(r,float); sy=y0+(Y-top)*sc; a,b=np.interp(sy,l[:,1],l[:,0]),np.interp(sy,r[:,1],r[:,0]); u=np.clip((X+40)/(L+44),0,1); u=1-u if flip else u
    return cv2.remap(src.astype(np.float32),(a+(b-a)*(.04+.92*u)).astype(np.float32),sy.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
FO=[(70,18,120,62,5),(120,4,190,92,8),(176,10,246,134,9),(232,-6,300,176,11),(296,-20,340,196,10),(352,-14,366,196,7)] # painted folds: from the arm to the hem
def folds(o,seed):
    g=np.random.RandomState(seed)
    for x0,y0,x1,y1,w in FO:
        t=np.clip((Y-y0)/(y1-y0),0,1); cx=x0+(x1-x0)*(t**.8)+7*np.sin(t*3.1); on=np.clip((Y-y0)/26,0,1)*np.clip((y1+14-Y)/20,0,1); ww=w*(.35+.9*t); d=(X-cx)/ww
        br=1+.25*cv2.GaussianBlur(g.normal(0,1,X.shape).astype(np.float32),(0,0),1.0)*2
        dk=np.exp(-np.clip(d,-9,9)**2*1.1)*on*br; li=np.exp(-(np.clip(d,-9,9)+2.1)**2*.9)*on*br; k=np.clip(dk*.62,0,.85)[...,None]; o=o*(1-k)+np.array([104,44,10],np.float32)*k; k=np.clip(li*.34,0,.6)[...,None]; o=o*(1-k)+np.array([255,206,104],np.float32)*k
    return o
def make(n,o,seed):
    o=folds(o,seed); v=(Y-top)/86. # the arm inside: light on its upper side, one shadow under it where the cloth begins to hang
    m=1+.16*np.exp(-((v-.28)/.26)**2)-.24*np.exp(-((v-1.02)/.20)**2)*np.clip((X-60)/120,0,1)-.10*np.clip(v-1.2,0,1); o=o*m[...,None]
    o*=(1-.30*np.clip((top+9-Y)/9,0,1)-.30*np.clip((Y-bot+12)/12,0,1))[...,None]
    e=cuff(Y)-X; band=np.clip(10-e+.5,0,1); o=o*(1-band[...,None])+np.array([236,184,86],np.float32)*(.80+.25*np.sin(Y*.9)[...,None]**2)*band[...,None]; ln=np.exp(-((e-11)/1.4)**2)*.7; o=o*(1-ln[...,None])+np.array([84,38,10],np.float32)*ln[...,None] # gold hem
    a=np.clip(Y-top+.5,0,1)*np.clip(bot-Y+.5,0,1)*np.clip(e+.5,0,1); R_=47.; r=np.hypot(np.minimum(X,0),Y-1); a*=np.where(X<0,np.clip(R_-r+.5,0,1),1.)
    # inside of the sleeve, seen in the opening
    ic=((X-cuff(Y)+2)/22)**2+((Y-46)/78.)**2; ia=np.clip((1-ic)*14,0,1)*(X>cuff(Y)-6); inn=np.array([88,24,12],np.float32)*(.65+.5*np.clip((Y+30)/150,0,1))[...,None]*(1+.10*np.sin(X*.8+Y*.12))[...,None]
    o=np.clip(o*a[...,None]+inn*(1-a[...,None]),0,255); A=np.maximum(a,ia); K.save(n,o,A.astype(np.float32),(PX,PY),seed=seed,r=4,L=L)
    q=np.asarray(Image.open(OUT+n+'.png')).astype(np.float32); x=np.arange(q.shape[1])-K.META[n]['piv'][0]; u=np.clip((x+44)/52,0,1); q[...,3]*=(u*u*(3-2*u))[None]; Image.fromarray(np.clip(q,0,255).astype(np.uint8),'RGBA').save(OUT+n+'.png') # the shoulder melts into the bodice, no cut edge on her breast
d=np.asarray(Image.open(K.RAW+'dots.png').convert('RGB')).astype(np.float32); dc=np.clip(d*np.array([1.08,1.02,.95]),0,255)
make('sl_d',cloth(dc,[(240,430),(300,500),(290,590),(270,680),(262,780),(258,930)],[(530,430),(530,520),(575,700),(620,840),(640,930)],478,1.0,True),21)
G=K.rgba('robe_green'); gg=K.gold(G[...,:3],mask=G[...,3]/255,keep=.05,gam=.8)
#make('sl_g',cloth(gg,[(70,590),(60,800),(40,1000),(25,1200)],[(560,590),(565,800),(560,1000),(555,1060)],640,1.2),22)
J=json.load(open(OUT+'parts.json')); J.pop('sl_g',None); J.update({k:K.META[k] for k in('sl_d',)}); json.dump(J,open(OUT+'parts.json','w'),indent=0); print(K.META)
