"""leg A of the big Compass without its quarter-circle bar (it reads as a bow): assets/cut/s05/comp_legA.png, for the close view of 3.25 s"""
import numpy as np,cv2
a=cv2.imread('assets/cut/fool/compass/legA.png',-1); h,w=a.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32)
p=np.array([871.,52.]); q=np.array([16.,2575.]); d=(q-p)/np.linalg.norm(q-p); n=np.array([-d[1],d[0]]); s=(x-p[0])*d[0]+(y-p[1])*d[1]; r=(x-p[0])*n[0]+(y-p[1])*n[1]
lim=np.where(s<250,-60.,np.where(s<1330,-13.,-60.)); k=np.clip((r-lim)/2+.5,0,1); a[...,3]=(a[...,3]*k).astype(np.uint8)
e=(s>330)&(s<1330)&(r<-5); a[...,:3]=np.where(e[...,None],(a[...,:3]*.45).astype(np.uint8),a[...,:3])       # the shaded edge the other pieces have
n_,lab,st,_=cv2.connectedComponentsWithStats((a[...,3]>60).astype(np.uint8)); big=1+np.argmax(st[1:,4]); a[...,3]=np.where((lab==big)|(lab==0),a[...,3],0); cv2.imwrite('assets/cut/s05/comp_legA.png',a)
