"""python scenes/s19/props2.py   the cut-paper gold rays round the last pinhole, and the shining trail of the snail -> assets/cut/s19/ray0..2.png, trail.png, trail_glint.png"""
import numpy as np,cv2,sys
sys.path[:0]=['.','scenes/s19']
rng=np.random.default_rng(4); G=cv2.imread('assets/cut/page/stem_gold.png',-1)[...,:3]          # gold leaf (CC0, already in the film)
def pil(a): return a
for i in range(3):          # one ray: a thin leaf of gold cut with a knife, dark ink edge; the root is at the bottom
    H,W=300,72; S=4; m=np.zeros((H*S,W*S),np.uint8); b=[11,8,9][i]; mid=W/2+[3,-4,0][i]; P=np.array([(W/2-b,H-8),(mid-b*.80,H*.45),(W/2+[2,-2,1][i],8),(mid+b*.95,H*.5),(W/2+b,H-8)])*S
    cv2.fillPoly(m,[P.astype(np.int32)],255,cv2.LINE_AA); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; k=cv2.erode(m,np.ones((3,3))); k=cv2.GaussianBlur(cv2.erode(k,np.ones((3,3))),(0,0),.7)
    t=cv2.resize(np.tile(G[i*300:i*300+300],(1,3,1)),(W,H)).astype(np.float32); x=(np.arange(W)-W/2)/b; t=t*(1.10-.20*np.clip(x,-1,1))[None,:,None]; ink=np.array([20,38,62],np.float32); c=t*k[...,None]+ink*(1-k[...,None])
    cv2.imwrite(f'assets/cut/s19/ray{i}.png',np.dstack([c.clip(0,255),m*255]).astype(np.uint8))
from margin_new import TRAIL,TB
import margin_new as M
K=2.; x0,y0,x1,y1=TB; W,H=int((x1-x0)*K),int((y1-y0)*K); u,P=M.trail(400); q=(P-[x0,y0])*K
w=(8.5+2.6*np.sin(u*31)+1.6*np.sin(u*67+1)+5*np.exp(-(u/.035)**2))*K                               # half width: he pulls and rests, wide and narrow
D=np.full((H,W),9.,np.float32); Y,X=np.mgrid[0:H,0:W].astype(np.float32); U=np.zeros((H,W),np.float32); SD=np.zeros((H,W),np.float32); T=np.gradient(q,axis=0); T/=np.hypot(*T.T)[:,None]
for (a,b),r,t,v in zip(q,w,T,u): d=np.hypot(X-a,Y-b)/r; k=d<D; D[k]=d[k]; U[k]=v; SD[k]=(((X-a)*-t[1]+(Y-b)*t[0])/r)[k]
m=np.clip((1-D)/.12,0,1); rim=np.exp(-((D-.88)/.13)**2)*m; lo=np.exp(-((D-1.05)/.16)**2)*(D<1.5)
hi=np.exp(-((SD+.42)/.16)**2)*m*np.clip(.75+.5*np.sin(U*43)+.3*np.sin(U*101+2),0,1); sp=np.exp(-((SD-.45)/.10)**2)*m*np.clip(np.sin(U*61+1)*1.2,0,1)
A=np.clip(.30*m+.42*rim+.40*lo,0,1); C=np.zeros((H,W,3),np.float32); wh=np.array([246,250,252],np.float32); br=np.array([70,98,128],np.float32); body=np.array([206,222,232],np.float32)
den=.30*m+.42*rim+.40*lo+1e-4; C=(body*(.30*m)[...,None]+br*(.42*rim+.40*lo)[...,None])/den[...,None]; z=np.clip(hi*.95+sp*.6,0,1); C=C*(1-z[...,None])+wh*z[...,None]; A=np.clip(A*(1-z)+z,0,1)
cv2.imwrite('assets/cut/s19/trail.png',np.dstack([C,A*255]).clip(0,255).astype(np.uint8)); print('trail',W,H)
