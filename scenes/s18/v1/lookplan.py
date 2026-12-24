"""quick CPU picture of the planned border with a grid. python scenes/s18/lookplan.py out.jpg [seed]"""
import sys,os; sys.path[:0]=['.','scenes/s18']
import cv2; cv2.setNumThreads(4)
import numpy as np, layout as L, time
from PIL import Image
if len(sys.argv)>2: L.SEED=int(sys.argv[2])
t=time.time(); V=L.border(); print('plan',round(time.time()-t,1),'s G',V.G)
k=.6; W,H=int(3300*k),int(2320*k); ox,oy=1650,1080
im=np.full((H,W,3),(200,221,232),np.uint8); at=cv2.imread('assets/cut/page/atlas.png',-1).astype(np.float32); at[...,:3]*=at[...,3:]/255
col=dict(green=(90,130,60),blue=(170,90,40),ink=(40,40,40))
P=lambda p:np.int32(np.round((np.asarray(p,float)+[ox,oy])*k))
for l in(0,1):
    for r in V.rib:
        if r['l']==l: cv2.polylines(im,[P(r['p'])],False,col.get(r['tex'],(90,90,90)),max(1,int(r['w'].max()*2.6*k)),cv2.LINE_AA)
for a in V.arr:
    b=at[int(a[7]):int(a[7]+a[9]),int(a[6]):int(a[6]+a[8])]; X=np.array([[a[2],a[4],a[0]+ox],[a[3],a[5],a[1]+oy]])*k
    c=X@np.array([[0,a[8],0,a[8]],[0,0,a[9],a[9]],[1,1,1,1.]]); x0,y0=np.floor(c.min(1)).astype(int)-1; x1,y1=np.ceil(c.max(1)).astype(int)+2; X[:,2]-=(x0,y0)
    w=cv2.warpAffine(b,X,(x1-x0,y1-y0),flags=cv2.INTER_AREA); x0c,y0c=max(x0,0),max(y0,0); w=w[y0c-y0:,x0c-x0:][:H-y0c,:W-x0c]
    if w.size: d=im[y0c:y0c+w.shape[0],x0c:x0c+w.shape[1]]; d[:]=np.clip(w[...,:3]+d*(1-w[...,3:]/255),0,255)
cv2.rectangle(im,tuple(P((-960,-540))),tuple(P((960,540))),(60,90,120),3)
for x in range(-1600,1601,200): cv2.line(im,tuple(P((x,-1080))),tuple(P((x,1240))),(170,120,200) if x else (0,0,255),1); cv2.putText(im,str(x),tuple(P((x+4,-1050))),0,.5,(0,0,200),1)
for y in range(-1000,1201,200): cv2.line(im,tuple(P((-1650,y))),tuple(P((1650,y))),(170,120,200) if y else (0,0,255),1); cv2.putText(im,str(y),tuple(P((-1645,y-4))),0,.5,(0,0,200),1)
for i,p in enumerate(V.perches): cv2.circle(im,tuple(P((p['x'],p['y']))),7,(255,0,255) if p['kind']=='scroll' else (255,200,0),-1); cv2.putText(im,f"{i}:{p['k']:.2f}",tuple(P((p['x']+10,p['y']))),0,.55,(0,0,160),2)
for b in list(L.HERO)+list(L.ROOMS): cv2.rectangle(im,tuple(P(b[:2])),tuple(P(b[2:])),(0,0,255),2)
Image.fromarray(im[...,::-1]).save(sys.argv[1],quality=88)
