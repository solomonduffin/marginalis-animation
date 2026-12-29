"""Small plates of round 2: patch.png (the last piece of grass, with an edge of blades), tuft.png, glow.png, vellum.png. python scenes/s33/bake_small.py"""
import numpy as np,cv2; from PIL import Image
P='assets/plates/s33/'; cv2.setNumThreads(4); Q=2; sv=lambda a,n:Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1')).save(P+n+'.png')
L=np.asarray(Image.open(P+'land_A.png').convert('RGBA')).astype('f4')/255; r=np.random.default_rng(8)
cx,cy,rx,ry=322*Q,1003*Q,176*Q,46*Q; n=720; an=np.linspace(-np.pi,np.pi,n,endpoint=False); wob=np.interp(np.arange(n)/n*22,np.arange(23),np.r_[(w:=r.normal(size=22)*.05),w[0]]); m=np.zeros((2160,3840),'f4')
X,Y=cx+rx*(1+wob)*np.cos(an),cy+ry*(1+wob)*np.sin(an); cv2.fillPoly(m,[np.round(np.c_[X,Y]*16).astype(int)],1.,cv2.LINE_AA,4)
def blade(m,x,y,h,lean,w,c=1.):
    t=np.linspace(0,1,8); xs=x+lean*t**1.7; ys=y-h*t; ww=w*(1-t)**.8; q=np.r_[np.c_[xs-ww,ys],np.c_[xs+ww,ys][::-1]]; cv2.fillPoly(m,[np.round(q*16).astype(int)],c,cv2.LINE_AA,4)
for x,y in zip(X,Y):
    if r.random()<.85: blade(m,x+r.normal()*3,y+3,r.uniform(8,26)*(1. if y<cy else .75),r.normal()*8,r.uniform(1.4,2.6))
a=L.copy(); a[...,3]=np.minimum(a[...,3],m); e=cv2.GaussianBlur(m,(0,0),5); a[...,:3]*=(.72+.28*np.clip((e-.5)*2.2,0,1))[...,None]; sv(a,'patch')
t=np.zeros((160,220,4),'f4'); src=L[1970:2130,520:740,:3]; k=np.zeros((160,220),'f4'); sh=np.ones((160,220),'f4')
for i in range(26): x=r.uniform(50,170); h=r.uniform(50,135); q=np.zeros_like(k); blade(q,x,156,h,(x-110)*.5+r.normal()*14,r.uniform(3,5.5)); sh=sh*(1-q)+q*r.uniform(.7,1.25); k=np.maximum(k,q)
t[...,:3]=src*sh[...,None]; t[...,3]=k*np.clip((158-np.arange(160))/26.,0,1)[:,None]; sv(t,'tuft')
yy,xx=np.mgrid[-1:1:256j,-1:1:256j]; g=np.clip(1-np.hypot(xx,yy),0,1); g=g*g*(3-2*g); sv(np.dstack([g*0+1]*3+[g]),'glow')
Image.open('assets/plates/s01/vel_a.jpg').convert('RGB').resize((3840,2160),Image.LANCZOS).save(P+'vellum.png')
# sleeve.png: the upper part of the arm he holds out, with a round end at the elbow (the cut end of armR_v3 stood out behind the forearm like a second elbow)
A=np.asarray(Image.open('assets/cut/fool/motley/armR_v3.png').convert('RGBA')).astype('f4')/255; H_,W_=A.shape[:2]; yy,xx=np.mgrid[:H_,:W_].astype('f4'); s0,s1=np.array([82.,71]),np.array([189.,373]); d=s1-s0; u=np.clip(((xx-s0[0])*d[0]+(yy-s0[1])*d[1])/(d@d),0,1); di=(98-24*u)-np.hypot(xx-s0[0]-u*d[0],yy-s0[1]-u*d[1])          # how far inside a form that runs from the shoulder to the elbow
own=cv2.distanceTransform((A[...,3]>.5).astype('u1'),cv2.DIST_L2,5); a=A.copy(); a[...,3]*=np.clip(di+.5,0,1); line=np.exp(-((di-7)/3.)**2)*.75*(own>6); a[...,:3]=a[...,:3]*(1-line[...,None])+np.array([.24,.13,.08])*line[...,None]; sv(a,'sleeve')
