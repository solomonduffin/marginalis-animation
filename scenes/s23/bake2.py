"""Step 2: holes painted shut with the painting's own strokes, birds out, canvas widened. -> work/empty4.png"""
import cv2,numpy as np,sys,time,json
sys.path.insert(0,'scenes/s23'); from bake1 import *; import pm
t0=time.time(); base=c.copy(); lm=cv2.imread(W+'empty1.png')
call('cut',dict(src=W+'canvas.png',out=RAW+'paddle.png',border=0,keep=1,box=[362,968,448,1212],pos=[[400,1020]]))
allm=np.zeros((H,Wd),np.float32)
for n in('red','rflail','blue','bflail','pigA','pigB','pigC','pigD','womR','basket','womL','paddle'): allm=np.maximum(allm,alpha(n))
hole=cv2.dilate((allm>.3).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(21,21)))
pad=cv2.dilate((alpha('paddle')>.3).astype(np.uint8),np.ones((17,17),np.uint8)); lm=fill(lm,pad.astype(np.float32),3,'paddle')
# rough fill without the grey fog and the coloured stains: in the yard, large tones come only from yard pixels
yard=poly([(1015,1000),(1580,975),(1950,1075),(2180,1070),(2190,1420),(2290,1560),(2440,1680),(2950,1690),(2950,1772),(200,1772),(200,1690),(560,1620),(700,1300),(1000,1130)])>0
ring=np.zeros((H,Wd),np.uint8); cv2.ellipse(ring,(1331,1543),(580,238),0,0,360,2,-1); cv2.ellipse(ring,(1333,1515),(325,98),0,0,360,3,-1)
known=(yard&(hole==0)&(ring!=2)).astype(np.float32)
def spread(img,known,where,sig=(14,30,60,120,240)):
    o=np.zeros_like(img,np.float32); w=np.zeros((H,Wd),np.float32); I=img.astype(np.float32)*known[...,None]
    for s in sig:
        k=cv2.GaussianBlur(known,(0,0),s); q=cv2.GaussianBlur(I,(0,0),s)/np.maximum(k,1e-5)[...,None]; a=np.clip(k*3,0,1)*(1-w); o+=q*a[...,None]; w+=a
    return o/np.maximum(w,1e-4)[...,None]
flat=spread(base,known,None); g1=yard&(hole>0)&(ring!=2); rk=((ring==2)&(hole==0)).astype(np.float32); rflat=spread(base,rk,None); g2=(ring==2)&(hole>0)
sm=cv2.GaussianBlur(g1.astype(np.float32),(0,0),3)[...,None]; lm=(lm*(1-sm)+flat*sm).astype(np.uint8); hf=lm.astype(np.float32)-cv2.GaussianBlur(lm,(0,0),25); lm=np.where(g2[...,None],np.clip(rflat+hf,0,255),lm).astype(np.uint8)
cv2.imwrite('out/tmp_s23/rough.jpg',cv2.resize(lm,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
lab=np.zeros((H,Wd),np.int32); lab[yard]=1; lab[(ring==2)&yard]=2; pile=poly([(1650,1200),(1790,1025),(2030,1130),(1880,1320),(1660,1270)])>0; lab[pile]=3
inside=np.zeros((H,Wd),np.uint8); inside[352:1766,212:2944]=1; inside[232:352,1600:2944]=1
out=pm.fill(base,hole,init=lm,src=inside,lab=lab); print('pm',round(time.time()-t0,1))
cv2.imwrite(W+'empty2.png',out); cv2.imwrite('out/tmp_s23/empty2.jpg',cv2.resize(out,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
