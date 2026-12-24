"""Version 2: the red robe thrown open below its gold clasp, so that the blue and ochre motley shows under it. From assets/cut/fool/motley/robe.png (untouched) -> assets/cut/s08/hold/robe_open.png, same size and pivot.
The turned-back edge is the ermine of its own hem."""
import cv2,numpy as np
from PIL import Image
a=np.asarray(Image.open('assets/cut/fool/motley/robe.png').convert('RGBA')).astype(np.float32); H,W=a.shape[:2]
L=[(404,392),(322,560),(276,860),(252,1240),(236,1640),(226,2110),(210,2568)]; R=[(545,386),(655,560),(712,860),(748,1240),(780,1640),(815,2000),(870,2568)]
def smooth(P,n=400):
    P=np.array(P,float); t=np.arange(len(P)); u=np.linspace(0,len(P)-1,n); from scipy.interpolate import CubicSpline; return CubicSpline(t,P)(u)
l,r=smooth(L),smooth(R); w=lambda y,k:5*np.sin(y*.013+k)+3*np.sin(y*.041+2*k); l[:,0]+=w(l[:,1],1); r[:,0]+=w(r[:,1],4)
def poly(l,r): m=np.zeros((H*2,W*2),np.uint8); cv2.fillPoly(m,[(np.concatenate([l,r[::-1]])*2).astype(np.int32)],255); return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
b=np.interp(l[:,1],[390,620,1600],[16,50,62]); hole=poly(l+np.stack([b,b*0],1),r-np.stack([b,b*0],1)); full=poly(l,r); band=np.clip(full-hole,0,1)
e=a[2175:2360,215:440,:3]; e=np.concatenate([e,e[:,::-1]],1); e=np.concatenate([e,e[::-1]],0); e=np.tile(e,(H//e.shape[0]+1,W//e.shape[1]+1,1))[:H,:W]
o=a.copy(); al=a[...,3:]/255; sh=cv2.GaussianBlur(full,(0,0),13)[...,None]; o[...,:3]*=1-.45*np.clip(sh*1.3,0,1)*(1-full[...,None])      # the cloth turns under
o[...,:3]=o[...,:3]*(1-band[...,None])+e*np.array([.97,.93,.86])*band[...,None]
ed=lambda m,s:np.clip(cv2.GaussianBlur(np.abs(cv2.Laplacian(cv2.GaussianBlur(m,(0,0),s),cv2.CV_32F)),(0,0),1.2)*9,0,1)[...,None]
ink=np.maximum(ed(full,1.6),ed(hole,1.6)); o[...,:3]=o[...,:3]*(1-ink*.85)+np.array([64,34,24])*ink*.85
horn=np.zeros((H,W),np.float32); g=a[...,:3]; gold=((g[...,0]>120)&(g[...,1]>g[...,0]*.55)&(g[...,2]<g[...,1]*.85)).astype(np.uint8); gold[520:]=0; gold[:,:180]=0; gold[:,720:]=0; k=np.ones((9,9),np.uint8); gold=cv2.morphologyEx(gold,cv2.MORPH_CLOSE,np.ones((17,17),np.uint8)); n,lb,st,_=cv2.connectedComponentsWithStats(gold); keep=np.isin(lb,[i for i in range(1,n) if st[i,4]>3000]).astype(np.uint8); keep=cv2.GaussianBlur(cv2.dilate(keep,np.ones((5,5),np.uint8)).astype(np.float32),(0,0),1.2)[...,None]
o[...,3:]*=1-hole[...,None]; o=o*(1-keep)+a*keep
Image.fromarray(o.clip(0,255).astype(np.uint8)).save('assets/cut/s08/hold/robe_open.png')
