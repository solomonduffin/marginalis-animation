"""assets/plates/s27/wayB_*.png out of assets/plates/hell3 (half size and less)"""
import cv2,numpy as np,json; cv2.setNumThreads(4)
R='assets/plates/hell3/'; L=json.load(open(R+'layers.json')); O='assets/plates/s27/wayB_'; k=.5; C=None
for l in L[:4]:
    a=cv2.resize(cv2.imread(R+l['file'],-1),None,fx=k,fy=k,interpolation=cv2.INTER_AREA); x,y=int(l['at'][0]*k),int(l['at'][1]*k)
    if C is None: C=a[...,:3].astype('f4'); continue
    h,w=a.shape[:2]; h=min(h,C.shape[0]-y); w=min(w,C.shape[1]-x); a=a[:h,:w].astype('f4'); m=a[...,3:]/255.; C[y:y+h,x:x+w]=C[y:y+h,x:x+w]*(1-m)+a[...,:3]*m
c=C[60:1500,1250:2860]; c=np.clip(255*(np.clip(c,0,255)/255)**.80*1.12,0,255); cv2.imwrite(O+'hell_back.png',np.dstack([c,np.full(c.shape[:2],255.)]).astype(np.uint8))
a=cv2.resize(cv2.imread(R+'near_right.png',-1),None,fx=k,fy=k,interpolation=cv2.INTER_AREA)[:,::-1].astype('f4'); a[...,:3]=np.clip(255*(a[...,:3]/255)**.85*1.05,0,255); cv2.imwrite(O+'hell_prow.png',a.astype(np.uint8)); print(c.shape,a.shape)
