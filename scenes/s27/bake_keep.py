"""s27: assets/cut/s27/plough.png (the plough of s02 without the scrap of the ploughman's hand on its handle) and keep.png (the top of the castle, torn off below, for the fall at 6.4 s; source assets/cut/s15/r_castle.png)"""
import cv2,numpy as np
a=cv2.imread('assets/cut/s02/v2/plough.png',-1); c=a[130:260,0:130].astype('f4'); b,g,r=c[...,0],c[...,1],c[...,2]; al=c[...,3]>20
m=(((r-g)>62)|((r+g+b)>560)&(r-b<70))&al; m=cv2.dilate(m.astype(np.uint8),np.ones((7,7),np.uint8)); L=c[...,:3].mean(-1)
wood=np.array([52,84,118.])*(.55+.55*np.clip(L/150,0,1.3))[...,None]; w=cv2.GaussianBlur(m.astype('f4'),(0,0),1.6)[...,None]; c[...,:3]=c[...,:3]*(1-w)+np.clip(wood,0,255)*w; a[130:260,0:130]=c.clip(0,255).astype(np.uint8); cv2.imwrite('assets/cut/s27/plough.png',a)
k=cv2.imread('assets/cut/s15/r_castle.png',-1)[:640,262:790].astype('f4'); H,W=k.shape[:2]; r=np.random.RandomState(4); x=np.arange(W); n=lambda q,s:np.interp(x,np.linspace(0,W-1,q),r.normal(0,s,q)); bt=575+n(6,34)+n(22,12)+n(90,3); y=np.arange(H)[:,None]; d=bt[None]-y
k[...,3]*=np.clip(d/2.,0,1)
S=(x[None]<60)&(y>300); k[...,3]*=np.clip((x[None]-(14+n(9,7)+n(60,2)))/2.,0,1)*np.clip(((W-14)+n(9,7)+n(60,2)-x[None])/2.,0,1)
u=k[...,:3].copy(); k[...,:3]=np.clip(u+.8*(u-cv2.GaussianBlur(u,(0,0),2.2))+.45*(u-cv2.GaussianBlur(u,(0,0),14.)),0,255)          # its drawing brought out: windows, courses of stone, edges
e=np.exp(-abs(d-14)/5.)[...,None]*np.array([40,130,255.])+np.exp(-abs(d-14)/30.)[...,None]*np.array([6,40,150.]); dark=np.clip(.10+d/80.,.10,1)[...,None]
k[...,:3]=np.clip((k[...,:3]-120)*1.18+118,0,255)*dark*np.array([.80,.94,1.06])+e*(k[...,3:]>0); cv2.imwrite('assets/cut/s27/keep.png',k.clip(0,255).astype(np.uint8))
