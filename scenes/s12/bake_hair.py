"""finer mask of the brown strands of the breast (arms, faces, garland and cloth stay in front of the stars). After cut_form.py."""
import cv2,numpy as np,sys
cv2.setNumThreads(4); O='assets/cut/s12/form/'
q=cv2.imread(O+'breast.png',-1); al=q[...,3].astype(np.float32)/255; q=q[...,:3]; H,W=q.shape[:2]
s=cv2.resize(q,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); f=cv2.bilateralFilter(s,9,40,5); g=cv2.GaussianBlur(s,(0,0),2.2).astype(np.float32); b,gg,r=g[...,0],g[...,1],g[...,2]
brown=(r-b>34)&(r-gg>24)&(r-gg<72)&(r<176)&(gg-b>10)&(gg-b<60)
E=lambda m,k:cv2.erode(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))>0
D=lambda m,k:cv2.dilate(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))>0
fb,fg,fr=[f[...,i].astype(np.float32) for i in range(3)]
notb=((fr-fg>88)|(fr>196)|((fr-fb<20)&(fr>95))|(fg-fr>-6)|((fr-fb<14)&(fr<75)))
notb=cv2.morphologyEx(notb.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0
m=np.full(s.shape[:2],cv2.GC_PR_BGD,np.uint8); m[brown]=cv2.GC_PR_FGD; m[E(cv2.morphologyEx(brown.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)),13)]=cv2.GC_FGD; m[E(notb,3)]=cv2.GC_BGD
a2=cv2.resize(al,(s.shape[1],s.shape[0])); m[a2<.3]=cv2.GC_BGD
k=.5/.55; poly=np.array([[262,765],[330,768],[480,800],[590,790],[640,755],[700,760],[790,800],[760,930],[250,930],[262,830]],np.float32)*k; cv2.fillPoly(m,[poly.astype(np.int32)],int(cv2.GC_BGD))
# the crown and moustache of the red king, dark tops of the knots: painted by hand
def ell(cx,cy,rx,ry,a=0): cv2.ellipse(m,(int(cx*k),int(cy*k)),(int(rx*k),int(ry*k)),a,0,360,int(cv2.GC_BGD),-1)
ell(483,300,29,44); ell(484,246,30,16); ell(505,470,20,42); ell(612,338,24,42,-18); ell(562,456,20,36); ell(253,302,18,36,28); ell(510,628,17,40); ell(383,322,20,44); ell(580,560,10,75); ell(480,217,30,9); ell(449,226,12,11)
for x0,y0,x1,y1 in ((257,512,283,542),(312,594,338,628),(379,672,394,706),(452,782,467,822),(948,482,982,462),(934,590,964,560),(872,692,888,652),(838,786,852,744),(843,858,852,892)): cv2.line(m,(int(x0/1.4),int(y0/1.4)),(int(x1/1.4),int(y1/1.4)),int(cv2.GC_BGD),9)
G1=np.zeros((1,65)); G2=np.zeros((1,65)); cv2.grabCut(f,m,None,G1,G2,4,cv2.GC_INIT_WITH_MASK)
h=((m==1)|(m==3)).astype(np.uint8); h=cv2.morphologyEx(h,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
def small(x,n):
    c,l,st,_=cv2.connectedComponentsWithStats(x); return np.isin(l,[i for i in range(1,c) if st[i,4]<n])
h[small(h,1500)]=0; h[small(1-h,160)]=1
hm=np.clip((cv2.GaussianBlur(cv2.resize(h.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC),(0,0),1.8)-.25)/.5,0,1)*al
o=cv2.imread(O+'hair.png',-1); o[...,3]=(hm*255).astype(np.uint8); cv2.imwrite(O+'hair.png',o)
v=(q*(1-hm[...,None])+np.array([92,31,16])*hm[...,None]).astype(np.uint8); cv2.imwrite(sys.argv[1],cv2.resize(v,None,fx=.7,fy=.7,interpolation=cv2.INTER_AREA)); print('ok')
