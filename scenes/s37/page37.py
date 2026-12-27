"""Bakes the page of this scene -> assets/plates/s37/. From the plate that s36 ends on (bar_plate.png = out/check/colossus/w/bar_plate.png).
frame.png  what the camera of s36 shows at its end (1920x1080, darkened at the edges, with the bar line); frame_clean.png the same without the bar
page.jpg   the whole plate, twice as fine, with fibres added, for the wall in Blender
(hole.png: hole37.py)
W: 1 unit = his height. Camera A looks from (0,-DA,ZA), 64 mm; the wall stands at y=WY."""
import sys,cv2,numpy as np; sys.path[:0]=['.','out/check/dim']
from scipy import ndimage as nd
O='assets/plates/s37/'; DA=7.14; ZA=.3933; WY=.36; KA=64/36*1920; PXW=KA/(DA+WY)          # pixels of the 1920 frame for one unit on the wall
if __name__=='__main__':
    p=cv2.imread(O+'bar_plate.png').astype(np.float32); H,W=p.shape[:2]; k=.9433; cw,ch=W*k,W*k*9/16
    M=np.array([[cw/1920,0,(W-cw)/2],[0,ch/1080,(H-ch)/2]],np.float32); f=cv2.warpAffine(p,M,(1920,1080),flags=cv2.INTER_AREA|cv2.WARP_INVERSE_MAP); y,x=np.mgrid[0:1080,0:1920]; v=1-.22*(((x/1920-.5)**2+(y/1080-.5)**2)/.5)**1.4; cv2.imwrite(O+'frame.png',np.clip(f*v[...,None],0,255))
    b0=(p.mean(2)<110)[:,1700:2300]; ys,xs=np.where(cv2.morphologyEx(b0.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,3)))); xa,xb=1700+xs.min()-9,1700+xs.max()+10; ya,yb=ys.min()-9,ys.max()+10; wd=xb-xa; print('bar in the plate',xa,xb,ya,yb)          # the bar itself goes: the page behind it is closed with the strip beside it
    r=p[ya:yb,xa+44:xb+44].copy(); lo=lambda a:cv2.GaussianBlur(a,(0,0),25); L=p[ya:yb,xa-3:xa].mean((0,1)); r+=(p[ya:yb,xa-6:xa].mean(1,keepdims=True)*.5+p[ya:yb,xb:xb+6].mean(1,keepdims=True)*.5).mean(0)-r.mean((0,1)); m=np.zeros((yb-ya,wd),np.float32); m[3:-3,3:-3]=1; m=cv2.GaussianBlur(m,(0,0),1.5)[...,None]; pc=p.copy(); pc[ya:yb,xa:xb]=p[ya:yb,xa:xb]*(1-m)+r*m; pc[ya:yb,xa:xb][m[...,0]<.98]=r[m[...,0]<.98]; f2=cv2.warpAffine(pc,M,(1920,1080),flags=cv2.INTER_AREA|cv2.WARP_INVERSE_MAP); cv2.imwrite(O+'frame_clean.png',np.clip(f2*v[...,None],0,255)); p=pc
    rng=np.random.default_rng(5); q=cv2.resize(p,(W*2,H*2),interpolation=cv2.INTER_CUBIC); hp=cv2.imread('assets/plates/s01/vel_a.jpg').astype(np.float32).mean(2); hp=cv2.resize(hp,(W,round(W*hp.shape[0]/hp.shape[1]))); hp=hp/cv2.GaussianBlur(hp,(0,0),9); hp=np.concatenate([hp,hp[::-1]],0); hp=np.concatenate([hp,hp[:,::-1]],1)[:H*2,:W*2]
    fi=sum(cv2.resize(rng.normal(size=(H*2//b+2,W*2//a+2)).astype(np.float32),(W*2,H*2),interpolation=cv2.INTER_CUBIC)*w for a,b,w in((2,2,.5),(9,2,.45),(3,8,.35),(5,5,.3))); q*=((hp-1)*.30+1)[...,None]*(1+.014*fi)[...,None]; e0=round(W*2*.030); q[:,:e0]=q[:,e0:2*e0][:,::-1]; q[:,-e0:]=q[:,-2*e0:-e0][:,::-1]; cv2.imwrite(O+'page.jpg',np.clip(q,0,255),[1,95])
    # the last picture of s36, and the same without its bar: the first pictures of s37
    g=cv2.imread('out/handover/s36_last.png').astype(np.float32); cv2.imwrite(O+'first.png',g); xa,xb,ya,yb=1570,1592,243,737; r=g[ya:yb,xa+26:xb+26]; e=lambda a:cv2.GaussianBlur(a,(0,0),14); base=(g[ya:yb,xa-8:xa].mean(1)+g[ya:yb,xb:xb+8].mean(1))[:,None]/2; base=cv2.GaussianBlur(np.repeat(base,xb-xa,1),(0,0),9); r=r-cv2.GaussianBlur(np.repeat(r.mean(1)[:,None],xb-xa,1),(0,0),9)+base; g[ya+3:yb-3,xa+3:xb-3]=r[3:-3,3:-3]; cv2.imwrite(O+'first_clean.png',np.clip(g,0,255))
    U=cv2.resize(cv2.imread(O+'first_clean.png').astype(np.float32),(3840,2160),interpolation=cv2.INTER_CUBIC); M2=np.array([[cw*2/3840,0,(W*2-cw*2)/2],[0,ch*2/2160,(H*2-ch*2)/2]],np.float32); d=cv2.warpAffine(q,M2,(3840,2160),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP); U+=(d-cv2.GaussianBlur(d,(0,0),2.2))*.9; cv2.imwrite(O+'first2.jpg',np.clip(U,0,255),[1,95])
    # his outline: hole37.py
