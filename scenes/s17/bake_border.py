"""the rags of the border for s17: where the Marotte hops in the leaves are gone, so that she stands clear. assets/plates/tear/border.png -> assets/plates/s17/border17.png"""
import numpy as np, cv2
cv2.setNumThreads(4); a=cv2.imread('assets/plates/tear/border.png',cv2.IMREAD_UNCHANGED); H,W=a.shape[:2]; k=1.25
Y,X=np.mgrid[0:H,0:W].astype(np.float32); x=X/k-1650; y=Y/k-1080; r=np.random.default_rng(17); n=sum(cv2.resize(r.normal(size=(int(H/s)+2,int(W/s)+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*w for s,w in((260,.55),(90,.3),(30,.15),(9,.06)))
d=np.maximum(np.abs(x+1262)-218,np.abs(y-150)-270)+n*46; d=np.maximum(d,(x+1003)*50)          # negative inside; the painted frame (x > -996) stays whole
m=np.clip(-d/5.,0,1); a[...,3]=(a[...,3]*(1-.95*m)).astype(np.uint8); cv2.imwrite('assets/plates/s17/border17.png',a,[cv2.IMWRITE_PNG_COMPRESSION,3])
c=a[...,:3]*(a[...,3:]/255.)+np.array([150,190,215])*(1-a[...,3:]/255.); cv2.imwrite('C:/Users/Solomon/AppData/Local/Temp/claude/s/680452973034/scratchpad/s17b/border.jpg',cv2.resize(c[500:2200,:1500].astype(np.uint8),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
