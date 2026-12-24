"""repairs to the cast cut-outs: poet's coat where the lady's sleeve was, easel frame and canvas"""
from bakelib import *
K='assets/cut/s02/'
a=src(K+'poet_p.png'); h,w=a.shape[:2]; V=poly(a.shape,[[486,395],[560,372],[690,372],[800,440],[850,520],[840,600],[760,640],[700,700],[600,840],[552,905],[520,880],[492,800],[484,600],[478,470]],1.5)
s=np.roll(a,(-330,205),(0,1)); s[...,:3]=np.where(s[...,3:]>200,s[...,:3],np.array([30,82,140])); sh=np.clip(1-(np.arange(w)[None]-480)/900,.62,1)[...,None]; keep=a[...,3]/255; rim=(cv2.GaussianBlur(a[...,:3],(0,0),2)@np.array([.3,.6,.1])>165)&(V>.5)&(np.arange(h)[:,None]>370); old=keep*(1-rim); old=cv2.GaussianBlur(old.astype(np.float32),(0,0),1.0)
rgb=a[...,:3]*old[...,None]+(s[...,:3]*sh*.9)*(1-old[...,None]); m=np.maximum(keep*(1-(V<.5)*0),V); out=np.dstack([np.where(V[...,None]>.02,rgb,a[...,:3]),m*255]); save(K+'poet_f.png',out)
# easel: rebuild the frame corner hidden by the painter's hand, fill the panel
PAD=180; e=np.pad(src(K+'easel.png'),((0,0),(PAD,0),(0,0))); H,Wd=e.shape[:2]; o=e.copy()
LX=lambda y:PAD+446-(y-150)*.605          # outer left edge of the frame
for y in range(835,1130):                  # left bar, copied along its own slope
    y0=y-300-((y-835)//300)*0; x=int(LX(y))-14; x0=int(LX(y0))-14; n=112
    if y0>150 and x>=0: o[y,x:x+n]=e[y0,x0:x0+n]
bl=e[1060:1400,PAD+22:PAD+230].copy()      # bottom bar, extended to the hidden corner
for k in (1,): yy,xx=1060-int(.5*168)*k,PAD+22-168*k; z=bl[...,3:]/255*(np.arange(bl.shape[1])[None,:,None]<172)*((np.arange(340)[:,None]<128+.5*np.arange(208)[None])[...,None]); q0=o[yy:yy+340,max(0,xx):xx+208]; o[yy:yy+340,max(0,xx):xx+208]=q0*(1-z)+bl*z
q=np.float32([[PAD+486,192],[PAD+1004,188],[PAD+470,1292],[PAD-30,1054]])
pw,ph=900,1130; sk=src('assets/plates/s02/sky.png',(1200,40,1200+560,540)); sk=cv2.resize(sk,(pw,ph),interpolation=cv2.INTER_CUBIC); ca=src('assets/plates/s02/castle.png',None,.70); pic=sk.copy(); cy=30; cx=-20; hh=min(ph-cy,ca.shape[0]); ww=min(pw,ca.shape[1]+cx); C=ca[:hh,-cx:-cx+ww]; al=C[...,3:]/255; pic[cy:cy+hh,:ww,:3]=pic[cy:cy+hh,:ww,:3]*(1-al)+C[...,:3]*al
g=src('research/raw/book/vellum_ljs225_endleaf.jpg',(400,400,400+pw,400+ph)); g=grade(g,(1.05,1.03,.98),.9)
def canvas(k):
    """k 0..1: how much of the picture is painted (from the top down, ragged like brush strokes)"""
    n=cv2.resize(np.random.RandomState(4).normal(0,1,(40,9)).astype(np.float32),(pw,ph),interpolation=cv2.INTER_CUBIC); f=np.clip(((k*1.25-.1)*ph+n*26-np.arange(ph)[:,None])/14,0,1)[...,None]; p=g[...,:3]*(1-f)+pic[...,:3]*f
    l=pic[...,:3].mean(-1); ink=np.clip((cv2.GaussianBlur(l,(0,0),6)-l-7)/16,0,1)[...,None]*(1-f); return p*(1-ink*.6)+np.array([90,55,35])*ink*.6
M=cv2.getPerspectiveTransform(np.float32([[0,0],[pw,0],[pw,ph],[0,ph]]),q); mk=poly(o.shape,q,1.2); ins=0
for i,k in enumerate((.28,.45,.62,.8,1.05)):
    c=cv2.warpPerspective(canvas(k).astype(np.float32),M,(Wd,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); z=o.copy(); z[...,:3]=z[...,:3]*(1-mk[...,None])+c*mk[...,None]; z[...,3]=np.maximum(z[...,3],mk*255); save(K+f'easel_{i}.png',z)
look(sys.argv[1]+'/k3.jpg',K+'poet_f.png',K+'easel_0.png',K+'easel_2.png',K+'easel_4.png',H=1000)
