"""The Compass as a solid thing for the solid Fool: carved out of its own cut-outs (assets/cut/fool/compass), nearly shut, hanging by its joint. -> assets/plates/s37/rig/parts/compass.npz + .png
Unit: his height = 1. Origin = the joint, z down along the legs. python scenes/s37/rig/build_compass.py"""
import sys,numpy as np; sys.path[:0]=['.','out/check/solid']
from PIL import Image; from geo import poisson,march,vnormals; from scipy import ndimage as nd
O='assets/plates/s37/rig/parts/'; C='assets/cut/fool/compass/'; LEN=.20; H=1000; k=H/2660.
W=700; cx,cy=350,90; im=Image.new('RGBA',(W,H+160))
def put(n,piv,rot):
    a=Image.open(C+n).convert('RGBA'); r=np.radians(rot); c,s=np.cos(r)*k,np.sin(r)*k; A=np.array([[c,-s,cx],[s,c,cy],[0,0,1.]])@np.array([[1,0,-piv[0]],[0,1,-piv[1]],[0,0,1.]]); I=np.linalg.inv(A); a=a.reduce(2); I=np.diag([.5,.5,1])@I; im.alpha_composite(a.transform(im.size,Image.AFFINE,tuple(I[:2].ravel()),Image.BICUBIC))
put('legA.png',(871,52),float(sys.argv[1]) if len(sys.argv)>1 else -13); put('legB.png',(78,-52),float(sys.argv[2]) if len(sys.argv)>2 else 13); b=np.asarray(im).copy(); lb=Image.new('RGBA',im.size); im0=im; im=lb; put('legB.png',(78,-52),float(sys.argv[2]) if len(sys.argv)>2 else 13); q=np.asarray(im)[...,3]>128; e=np.array([np.where(r)[0].max() if r.any() else W for r in q]); b[np.arange(W)[None]>e[:,None]]=0; im=Image.fromarray(b); put('joint.png',(144,129),0)
im.save(O+'compass.png'); a=np.asarray(im).astype(np.float32); m=a[...,3]>128; lab,n=nd.label(m); m=lab==1+np.argmax(nd.sum(m,lab,range(1,n+1))); u=np.sqrt(poisson(m[::2,::2])); u=np.minimum(nd.zoom(u,2,order=1)[:m.shape[0],:m.shape[1]]*2,26); h=u*.9*m
s=LEN/H; st=3; X=np.arange(0,W,st); Z=np.arange(0,m.shape[0],st); Y=np.arange(-36,37,st); hh=nd.gaussian_filter(h,1.2)[::st,::st].T; F=np.abs(Y)[None,:,None]-hh[:,None,:]; F=np.where(hh[:,None,:]<.5,np.maximum(F,2.),F); g=[X.astype(float),Y.astype(float),Z.astype(float)]; V,T=march(nd.gaussian_filter(F.astype(np.float32),.6),g)
uv=np.stack([V[:,0]/W,1-V[:,2]/m.shape[0]],1); V=np.stack([(V[:,0]-cx)*s,V[:,1]*s,-(V[:,2]-cy)*s],1); n=vnormals(V,T); 
if (n*(V-V.mean(0)))[:,1].mean()<0: T=T[:,::-1]
c=np.tile(np.array([[.8,.6,.25]],np.float32),(len(V),1)); np.savez(O+'compass.npz',V=V.astype(np.float32),F=T.astype(np.int32),U=uv.astype(np.float32),C=c,GL=np.ones(len(V),np.float32)); print(V.min(0),V.max(0),len(V))
