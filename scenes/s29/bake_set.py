"""s29: the set. assets/plates/s29/sky.jpg (the storm sky with the burning cloud, Augsburg Book of Miracles fol. 144, more sky added above), town.png (its black skyline alone), land.png (the burning land of assets/plates/hell3 without its sky)."""
import cv2,numpy as np,json
cv2.setNumThreads(4); O='assets/plates/s29/'; G=lambda q,z:cv2.GaussianBlur(q,(0,0),z)
a=cv2.imread('research/raw/cosmos/miracles_sky_fire.jpg').astype(np.float32); a=cv2.resize(a,(2688,1884),interpolation=cv2.INTER_AREA)      # 1.17 of the 2296 view
k=2688/2296
# above the picture: its own plain left part, turned over; and the spots of old damage painted out
H=440; t0=a[int(5*k):int(186*k),int(8*k):int(585*k)]; t1=a[int(5*k):int(62*k),int(700*k):int(1400*k)]
T_=np.concatenate([t0,t0[:,::-1],t0,t0[:,::-1]],1)[:,:2688]; T_=np.concatenate([T_[::-1],T_,T_[::-1]],0)[-H:]      # its own plain left part, turned over again and again; without its big light and dark, so that no pattern shows
row=G(a[int(5*k):int(40*k)],24).mean(0,keepdims=True); ex=T_-G(T_,38)+G(np.repeat(row,H,0),40)*np.linspace(.80,1.,H)[:,None,None]; sky=np.concatenate([ex,a[int(5*k):]],0)
s0=H-34; w=np.linspace(0,1,68)[:,None,None]; m=G(sky[s0-20:s0+88],14)[20:88]; sky[s0:s0+68]=sky[s0:s0+68]*.8+m*.2
for x,y,r in((1470,96,52),(1455,20,30),(1500,185,14),(1445,190,10)):
    X,Y,R=int(x*k),int((y-6)*k)+H,int(r*k); mk=np.zeros(sky.shape[:2],np.float32); cv2.circle(mk,(X,Y),R,1.,-1); mk=G(mk,9)[...,None]; src=np.roll(sky,(0,int(330*k)),(0,1)); fl=np.zeros(sky.shape[:2],np.float32); hot=(sky[...,2]>sky[...,0]+35).astype(np.float32); mk=mk*(1-G(hot,1.5)[...,None]).clip(0,1); sky=sky*(1-mk)+src*mk
sky=sky[:int((700-6)*k)+H+260]; q_=cv2.bilateralFilter(np.clip(sky,0,255).astype(np.uint8),7,26,3).astype(np.float32); sky=q_*.8+sky*.2; cv2.imwrite(O+'sky.jpg',np.clip(sky,0,255),[1,94]); print('sky',sky.shape,'fire at',1170*k,(270-6)*k+H)
# the skyline
t=a[int(660*k):int(1072*k)]; lum=t.mean(2); ref=G(lum,1.); row=np.percentile(lum[:,::3],88,axis=1)[:,None]; al=np.clip((row*.80-ref)/(row*.10),0,1); al[int((1040-660)*k):]=1; al[:int(34*k)]=0; al[:int(150*k),:int(60*k)]=0; al[:int(80*k),:int(1062*k)]=0; al[:int(80*k),int(1088*k):]=0; al[:int(30*k)]=0; al[:int(44*k),:int(1071*k)]=0; al[:int(44*k),int(1080*k):]=0
cl=cv2.morphologyEx((al>.5).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); nn,lb,st,_=cv2.connectedComponentsWithStats(cl); keep=np.zeros_like(al)
for i in range(1,nn):
    if st[i,4]>400 and st[i,1]+st[i,3]>int(300*k): keep[lb==i]=1
al*=G(cv2.dilate(keep,np.ones((3,3))),.7).clip(0,1); cv2.imwrite(O+'town.png',np.dstack([np.clip(t*.9,0,255),al*255])); print('town',al.shape)
# the land
L=json.load(open('assets/plates/hell3/layers.json')); x0,y0,w,h=3900,1300,3400,1300; C=np.zeros((h,w,4),np.float32)
for l in L:
    if l['file']!='far.png': continue
    im=cv2.imread('assets/plates/hell3/'+l['file'],-1).astype(np.float32); X,Y=l['at']; sx,sy=max(0,x0-X),max(0,y0-Y); dx,dy=max(0,X-x0),max(0,Y-y0); p=im[sy:sy+h-dy,sx:sx+w-dx]; A=p[...,3:]/255.; q=C[dy:dy+p.shape[0],dx:dx+p.shape[1]]; q[...,:3]=q[...,:3]*(1-A)+p[...,:3]*A; q[...,3:]=np.maximum(q[...,3:],A*255)
C=cv2.resize(C,(int(w*.62),int(h*.62)),interpolation=cv2.INTER_AREA); c=C[...,:3]; c=255*(np.clip(c*1.55/255,0,1.2))**.86; C[...,:3]=np.clip(c,0,255); C[...,3:]*=(np.clip((np.arange(C.shape[0])-10)/210.,0,1)**1.3)[:,None,None]; cv2.imwrite(O+'land.png',C.clip(0,255).astype(np.uint8)); print('land',C.shape)
h_=cv2.imread('assets/plates/hell3/mid_house.png',-1).astype(np.float32); h_=cv2.resize(h_,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA); h_[...,:3]=np.clip(255*(np.clip(h_[...,:3]*1.7/255,0,1.2))**.84,0,255); m_=(h_[...,3]>128).astype(np.uint8); dt=cv2.distanceTransform(m_,cv2.DIST_L2,5); hh,ww=m_.shape; Y,X=np.mgrid[0:hh,0:ww]/np.array([hh,ww],float)[:,None,None]; k_=np.clip((Y-.42)/.2,0,1)*np.clip((.74-X)/.08+np.clip((Y-.86)/.05,0,1),0,1); h_[...,3]*=1-k_*(1-np.clip((dt-4)/62,0,1)**.8); cv2.imwrite(O+'house.png',h_.astype(np.uint8))
v=C[...,:3]*(C[...,3:]/255)+np.array([200,0,200])*(1-C[...,3:]/255); cv2.imwrite('out/s29w/land.jpg',v); cv2.imwrite('out/s29w/sky.jpg',cv2.resize(np.clip(sky,0,255),None,fx=.5,fy=.5))
v=t*(al[...,None])+np.array([200,0,200])*(1-al[...,None]); cv2.imwrite('out/s29w/town.jpg',cv2.resize(v,None,fx=.5,fy=.5))
