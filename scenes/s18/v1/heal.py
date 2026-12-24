"""s18: the skin after the mending. s17's plain vellum with its hole, torn rim and needle holes replaced by whole vellum from the same sheet (its own grain, the place's own slow tone). Run once -> assets/plates/s18/vellum_healed.png"""
import cv2,numpy as np
cv2.setNumThreads(4)
a=cv2.imread('assets/plates/s17/vellum_plain.png',-1).astype(np.float32); H,W=a.shape[:2]; K=1.56; hx,hy=1500*K,760*K; al=a[...,3:]/255.; c=a[...,:3]
G=lambda q,s:cv2.GaussianBlur(q,(0,0),s)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot((xx-hx)/(268*K),(yy-hy)/(338*K)); k=np.clip((1.-d)/.22,0,1)[...,None]; k=k*k*(3-2*k)          # what is replaced
def low(q,v,s=60):
    r=6; f=lambda z:cv2.resize(z,(W//r,H//r),interpolation=cv2.INTER_AREA); z=G(f(q*v),s/r)/np.maximum(G(f(np.repeat(v,3,2)),s/r),1e-3); return cv2.resize(z,(W,H),interpolation=cv2.INTER_CUBIC)
ok=(d>.93).astype(np.float32)[...,None]; v=ok*(al>.99); tone=low(c,v,150)                                                          # the tone of the place, from round about it
src=np.roll(c,(int(-20*K),int(760*K)),(0,1)); det=src/np.maximum(low(src,np.ones((H,W,1),np.float32),45),10)                                    # the grain, from 760 units further left
o=c*(1-k)+np.clip(tone*det,0,255)*k; o=np.dstack([o,np.maximum(al[...,0],k[...,0])*255]); print('open',(o[...,3]<250).sum()); cv2.imwrite('assets/plates/s18/vellum_healed.png',o.clip(0,255).astype(np.uint8))
y0,y1,x0,x1=int(hy-650),int(hy+650),int(hx-1000),int(hx+1000); import sys; cv2.imwrite(sys.argv[1],cv2.resize(o[y0:y1,x0:x1,:3],None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
