"""hair3.png, only for the fall (22.625 on), when the tower no longer stands before it: the small red face low in the breast is covered with the painting's own strands
from just above it, and six slits in the strands are closed. Run after bake_hair.py."""
import cv2,numpy as np
cv2.setNumThreads(4); D='assets/cut/s12/form/'; h=cv2.imread(D+'hair2.png',-1); o=h.copy()
x0,x1,y0,y1,dy=846,1000,1036,1246,184
m=np.zeros(h.shape[:2],np.float32); hole=(h[...,3]<250).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(hole,connectivity=8)
c=l[1150,925]; assert c>0 and 5000<s[c,4]<40000,s[c]; print('face',s[c]); m=cv2.GaussianBlur(cv2.dilate((l==c).astype(np.uint8),np.ones((15,15),np.uint8)).astype(np.float32),(0,0),3.5)[...,None]
src=np.roll(h,dy,0); ok=src[...,3:].astype(np.float32)/255; print('source open',float((ok*m).sum()/m.sum()))
o=(h*(1-m)+src*m); o[...,3:]=np.maximum(h[...,3:],src[...,3:]*m); 
rgb=np.where(m>0,o[...,:3],h[...,:3]); f=(h[...,3:]/255.)*(1-m); rgb=np.where(m>0,(h[...,:3]*f+src[...,:3]*m)/np.maximum(f+m,1e-3),h[...,:3]); o=np.concatenate([rgb,np.clip(np.maximum(o[...,3:],h[...,3:]),0,255)],2).clip(0,255).astype(np.uint8)
t=np.zeros(h.shape[:2],np.uint8)
for i in range(1,n):
    if 3<s[i,4]<400 and 600<s[i,0]<1300 and 300<s[i,1]<1000: t[l==i]=1
t=cv2.dilate(t,np.ones((7,5),np.uint8)); fill=cv2.inpaint(o[...,:3],t,5,cv2.INPAINT_TELEA); o[...,:3]=np.where(t[...,None]>0,fill,o[...,:3]); o[...,3]=np.where(t>0,255,o[...,3])
cv2.imwrite(D+'hair3.png',o); q=o[300:1300,560:1300]; a=q[...,3:]/255.; cv2.imwrite('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s12/hair3.jpg',(q[...,:3]*a+np.array([200,0,200])*(1-a)).astype(np.uint8))
