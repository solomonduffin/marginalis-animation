import sys; sys.path[:0]=['tools/fool']
from common import *
I=card('deck_knave_nooses')
def lines(I,r=9,sig=1.0):
    L=cv2.cvtColor(I,cv2.COLOR_RGB2LAB).astype(np.float32); l=cv2.GaussianBlur(L[...,0],(0,0),sig)
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2); cl=cv2.morphologyEx(l,cv2.MORPH_CLOSE,k); bh=cl-l
    # coherence
    g=cv2.GaussianBlur(l,(0,0),1.5); gx=cv2.Sobel(g,cv2.CV_32F,1,0); gy=cv2.Sobel(g,cv2.CV_32F,0,1); s=5
    a,b,c=[cv2.GaussianBlur(v,(0,0),s) for v in(gx*gx,gx*gy,gy*gy)]; co=np.sqrt((a-c)**2+4*b*b)/(a+c+20)
    blue=np.clip((132-L[...,2])/14,0,1); blue=cv2.GaussianBlur(blue,(0,0),6)
    dark=np.clip((95-l)/35,0,1)
    d=np.clip((bh-9)/30,0,1); d2=np.clip((bh-16)/34,0,1)*np.clip((co-.45)/.25,0,1)*np.clip((88-l)/22,0,1)
    return d*(1-blue)+d2*blue,blue,co,l
d,blue,co,l=lines(I)
o=np.array([238,227,203.])*(1-d[...,None])+np.array([84,60,44.])*d[...,None]
Image.fromarray(o[380:2200,480:1960].astype(np.uint8)).save('out/frames/_s17/ink1.png')
