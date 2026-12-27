import numpy as np,cv2
from PIL import Image
r=np.random.RandomState(4)
def slab(src,poly,out):
    im=np.asarray(Image.open(src).convert('RGB')).copy(); h,w=im.shape[:2]; P=[]
    for i in range(len(poly)):
        a,b=np.array(poly[i],float),np.array(poly[(i+1)%len(poly)],float); n=max(1,int(np.hypot(*(b-a))/9)); d=(b-a)/max(1,np.hypot(*(b-a))); q=0
        for j in range(n): q=q*.8+r.normal(0,3.4); P.append(a+(b-a)*j/n+np.array([-d[1],d[0]])*q)
    pad=40; M=np.zeros((h+2*pad,w+2*pad),'u1'); cv2.fillPoly(M,[np.int32(np.array(P)+pad)],255); big=cv2.copyMakeBorder(im,pad,pad,pad,pad,cv2.BORDER_REPLICATE).astype(float)
    k=cv2.dilate(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23))); n=cv2.GaussianBlur(r.normal(0,1,M.shape).astype('f4'),(0,0),5); n/=n.std(); d=cv2.distanceTransform(k,cv2.DIST_L2,3); A=(d>3+3*n)&(k>0); inn=cv2.GaussianBlur(M,(0,0),.8)/255.
    pap=np.array([222,200,160])*(.86+.05*n[...,None]); rgb=big*inn[...,None]+pap*(1-inn[...,None]); a=cv2.GaussianBlur((A*255).astype('u1'),(0,0),.8); o=np.dstack([np.clip(rgb,0,255),a]).astype('u1'); ys,xs=np.where(a>0); o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]; Image.fromarray(o,'RGBA').save(out); print(out,o.shape)
O='out/check/chaos/'
slab(O+'s02_0.5.png',[(0,60),(330,20),(700,60),(930,0),(1010,190),(960,330),(1090,520),(1020,760),(1130,1000),(700,1080),(300,1010),(0,1070)],O+'a_slabL.png')
slab(O+'s02_0.5.png',[(1040,0),(1500,40),(1920,10),(1920,1070),(1500,1030),(1170,1080),(1060,800),(1140,560),(1010,350),(1080,180)],O+'a_slabR.png')
