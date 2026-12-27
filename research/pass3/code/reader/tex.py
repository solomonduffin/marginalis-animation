"""Leaf picture: gold inlay from Durer's knots (research/raw/s14/durer_knot*.jpg, CC0), border lines, and the atlas of dot pictures (punched holes)."""
import cv2,numpy as np
from PIL import Image
W='out/check/reader/w/'; LW,LH=1024,2560     # leaf 1 : 2.5
NX,NY=15,20                                   # holes: field in the lower part of the leaf
def side(v): return .5-.050*np.sin(np.pi*v)**1.0          # half width of the leaf at height v 0..1 (a stretched skin: the sides curve in)
def endc(u): return .016*np.sin(np.pi*u)                    # the ends curve in as well
yy,xx=np.mgrid[0:LH,0:LW]; u=(xx+.5)/LW; v=(yy+.5)/LH; hw=side(v); dx=(hw-np.abs(u-.5))*LW; e=endc(np.clip((u-.5)/(2*hw)+.5,0,1)); dy=(np.minimum(v,1-v)-e)*LH; d=np.minimum(dx,dy)
bord=np.clip(3.2-np.abs(d-20),0,1)*0+((d>14)&(d<26))*1.+((d>38)&(d<43))*1.
def disc(k,cx,cy,r):
    a=cv2.imread(f'research/raw/s14/durer_knot{k}.jpg',0).astype('f4'); h,w=a.shape
    b=(cv2.GaussianBlur(a,(0,0),9)<110).astype('u1'); n,l,s,c=cv2.connectedComponentsWithStats(b); j=1+s[1:,4].argmax(); x0,y0,ww,hh=s[j][:4]; m=l==j; ys,xs=np.nonzero(m); prof=m.sum(1); x_=(xs.min()+xs.max())/2; y_=(np.nonzero(prof>30)[0][[0,-1]]).mean(); R=(xs.max()-xs.min())/2
    M=np.array([[R/r,0,x_-cx*R/r],[0,R/r,y_-cy*R/r]],'f4'); o=cv2.warpAffine(a,M,(LW,LH),flags=cv2.INTER_AREA|cv2.WARP_INVERSE_MAP,borderValue=0); q=np.hypot(xx-cx,yy-cy); g=np.clip((o-95)/70,0,1); g[q>r*.985]=0
    core=q<r*.20; g[core]=0            # the middle of the knot, where the print carries a shield, stays open
    g=np.maximum(g,((np.abs(q-r*1.02)<4)|(np.abs(q-r*.215)<4))*1.); return g,q
for k in(1,2,5):
    cx,cy,r=LW/2,LH*.235,LW*.405; g,q=disc(k,cx,cy,r); G=np.maximum(g,bord)
    y0=LH*.44; G=np.maximum(G,((np.abs(yy-y0)<3.5)&(d>38))*1.); G=np.maximum(G,((np.abs(yy-LH*.955)<3)&(d>38))*0.)
    Image.fromarray((G*255).astype('u1')).save(W+f'gold{k}.png')
# the hole in the middle of the disc: alpha of the leaf shape (1 = metal)
A=(d>0)*1.; A[np.hypot(xx-LW/2,yy-LH*.235)<LW*.405*.20]=0; Image.fromarray((cv2.GaussianBlur(A.astype('f4'),(0,0),1.)*255).astype('u1')).save(W+'shape.png')
# dot pictures
def pic(f,flip=False,pad=1,thr=None):
    im=Image.open(f).convert('RGBA'); a=np.asarray(im).astype('f4')/255; ys,xs=np.nonzero(a[...,3]>.5); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; h,w=a.shape[:2]; s=min((NX-2*pad)/w,(NY-2*pad)/h); tw,th=max(1,round(w*s)),max(1,round(h*s)); al=cv2.resize(a[...,3],(tw,th),interpolation=cv2.INTER_AREA); lu=cv2.resize(a[...,:3].mean(2)*a[...,3],(tw,th),interpolation=cv2.INTER_AREA)/np.maximum(al,.05)
    o=np.zeros((NY,NX),'f4'); y=NY-pad-th; x=(NX-tw)//2; q=np.clip((al-.25)/.5,0,1)*(.72+.42*(lu-lu.min())/(np.ptp(lu)+1e-3)); o[y:y+th,x:x+tw]=q[:,::-1] if flip else q; return np.clip(o,0,1)
rng=np.random.default_rng(5); T=[]
for k in range(3):                             # resting patterns: ordered, like a loom card
    a=np.zeros((NY,NX),'f4')
    for j in range(NY):
        run=rng.random((NX+1)//2)<(.62 if j%4 else .0); row=np.r_[run[::-1],run[1:]] if NX%2 else np.r_[run[::-1],run]; a[j]=row*.62
    T.append(a)
K='assets/cut/s02/'
T+=[pic(K+'tree_round.png'),pic(K+'sheep1.png'),pic(K+'house.png'),pic('assets/plates/s02/castle.png'),pic(K+'tree_flora3.png'),pic(K+'pig.png'),pic(K+'swan1.png'),pic(K+'whitehorse.png')]
At=np.concatenate(T,1); Image.fromarray((At*255).astype('u1')).save(W+'atlas.png'); print(At.shape)
g=cv2.resize(np.asarray(Image.open(W+'gold1.png')),(256,640),interpolation=cv2.INTER_AREA); s=cv2.resize(np.asarray(Image.open(W+'shape.png')),(256,640)); big=cv2.resize((At*255).astype('u1'),None,fx=11,fy=11,interpolation=cv2.INTER_NEAREST); S=np.zeros((640,512+big.shape[1]),'u1'); S[:,:256]=g; S[:,256:512]=s; S[:big.shape[0],512:]=big; cv2.imwrite('out/check/reader/tex.jpg',S)
# whole discs for the other design
LW=LH=1600; yy,xx=np.mgrid[0:LH,0:LW]
for k in(1,2,5):
    g,q=disc(k,800,800,770); g=np.maximum(g,((q>742)&(q<790))*1.*(np.abs(q-766)>9)); al=((q<796)&(q>176))*1.
    Image.fromarray(np.dstack([(g*255).astype('u1'),(cv2.GaussianBlur(al.astype('f4'),(0,0),1)*255).astype('u1'),np.zeros((LH,LW),'u1')])).save(W+f'disc{k}.png')
