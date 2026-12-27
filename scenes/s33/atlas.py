"""The pictures of holes, 15 x 20, side by side: 0 to 2 at rest, then what it reads (things.py, pic), 12 = the Fool. python scenes/s33/atlas.py"""
import sys; sys.path.insert(0,'scenes/s33'); import cv2,numpy as np; from PIL import Image; from things import *
NX,NY=15,20
def pic(f,pad=0,crop=None):
    a=np.asarray(Image.open(f).convert('RGBA')).astype('f4')/255
    if crop: a=cv2.resize(a[:,crop[0]:crop[1]],None,fx=crop[2],fy=1.)
    ys,xs=np.nonzero(a[...,3]>.5); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; h,w=a.shape[:2]; s=min((NX-2*pad)/w,(NY-1)/h); tw,th=max(1,round(w*s)),max(1,round(h*s)); al=cv2.resize(a[...,3],(tw,th),interpolation=cv2.INTER_AREA); lu=cv2.resize(a[...,:3].mean(2)*a[...,3],(tw,th),interpolation=cv2.INTER_AREA)/np.maximum(al,.05)
    o=np.zeros((NY,NX),'f4'); y=(NY-th)//2 if th<NY-4 else NY-th; x=(NX-tw)//2; q=np.clip((al-.25)/.5,0,1)*(.60+.50*(lu-lu.min())/(np.ptp(lu)+1e-3)); o[y:y+th,x:x+tw]=q; return np.clip(o,0,1)
rng=np.random.default_rng(5); T=[]
for k in range(3):
    a=np.zeros((NY,NX),'f4')
    for j in range(NY): run=rng.random((NX+1)//2)<(.62 if j%4 else .0); a[j]=np.r_[run[::-1],run[1:]]*.62
    T.append(a)
by={o['pic']:o['f'] for o in ALL[::-1]}; T+=[pic(by[i]) for i in range(3,12)]+[pic('assets/plates/s33/fool_dot.png',crop=(150,420,1.45))]
At=np.concatenate(T,1); Image.fromarray((At*255).astype('u1')).save('assets/plates/s33/w/atlas.png'); cv2.imwrite('out/frames/s33_atlas.png',cv2.resize((At*255).astype('u1'),None,fx=9,fy=9,interpolation=cv2.INTER_NEAREST)); print(At.shape)
