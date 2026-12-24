"""a real cape: one piece of the robe's own red cloth, folds fanning out from the shoulder, ermine along the hem and one edge. python scenes/s09/cape.py"""
import cv2,numpy as np
rb=cv2.imread('assets/cut/fool/motley/robe.png',-1)[...,:3].astype(np.float32); k=2.568; rng=np.random.default_rng(4)
cl=rb[int(165*k):int(520*k),int(92*k):int(292*k)]; er=rb[int(846*k):int(935*k),int(108*k):int(182*k)]
W,H=1300,2500; y,x=np.mgrid[0:H,0:W].astype(np.float32); v=y/(H-60); xc=W*.47+60*np.sin(v*2.6)*v; hw=(125+455*np.clip(v,0,1)**.85)*(1+.03*np.sin(v*9)); u=(x-xc)/hw                 # u -1..1 across, v 0..1 down
fold=np.sin(u*8.5+.6*np.sin(v*3))*.5+np.sin(u*17+1.3)*.25; hem=.985+.020*np.sin(u*8.5+1.9)+.008*np.sin(u*21)
C=cv2.remap(cl,((u*.5+.5)*(cl.shape[1]-2)).astype('f4'),(np.clip(v,0,1)*(cl.shape[0]-2)).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
C=C*(1+.26*fold*np.clip(v*2,0,1))[...,None]; C*=(1-.35*np.clip(.10-v,0,.1)*10)[...,None]
E=cv2.resize(er,None,fx=.95,fy=.95); tile=np.vstack([np.hstack([E,E[:,::-1]]),np.hstack([E[::-1],E[::-1,::-1]])]); th,tw=tile.shape[:2]
def ermine(a,b): return cv2.remap(tile,(np.mod(a,tw-1)).astype('f4'),(np.mod(b,th-1)).astype('f4'),cv2.INTER_LINEAR)
eh=hem-.115; ev=np.clip((v-eh)*(H-60),-4,4)/8+.5; side=np.clip((u-.86+.012*np.sin(v*40))*hw,-3,3)/6+.5; side*=np.clip((v-.03)*30,0,1)
M=ermine(u*560+300,(v-eh)*(H-60)+20)*(1+.16*fold)[...,None]; N=ermine((u-.86)*hw*1.1+40,y)*(1+.10*np.sin(v*23))[...,None]
C=C*(1-side[...,None])+N*side[...,None]; C=C*(1-ev[...,None])+M*ev[...,None]
for d in((v-eh)*(H-60),(u-.86)*hw): C*=(1-.55*np.exp(-(d/5.)**2)*((v<hem)&(v>.03)))[...,None]                    # drawn line where fur meets cloth
dist=np.minimum((1-np.abs(u))*hw,(hem-v)*(H-60)); dist=np.minimum(dist,y-6); a=np.clip(dist+.5,0,1); rim=np.clip(1-dist/9.,0,1)**.7; C=C*(1-rim[...,None]*.8)+np.array([150,186,212.])*rim[...,None]*.8; ink=np.exp(-((dist-13)/4.)**2)*.5; C*=(1-ink)[...,None]
cv2.imwrite('assets/cut/s09/cape.png',np.dstack([C.clip(0,255),a*255]).astype(np.uint8))
