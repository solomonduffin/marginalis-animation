"""s18: paints the readable writing out of two small puppets (assets/cut/s18/mini only): the paper strip on the red one's robe, the prayer and the sign on the lantern ghost. Run once, after mini.py."""
import cv2,glob,sys,numpy as np
D='assets/cut/s18/mini/'
def clean(f,polys,thr,grow,k):
    """inside the polygons: pixels clearly darker than their surroundings are filled from around them, then the paper's own grain goes back on"""
    a=cv2.imread(f,-1); h,w=a.shape[:2]; m=np.zeros((h,w),np.uint8)
    for P in polys: cv2.fillPoly(m,[np.int32(np.array(P)*np.array([w,h]))],255)
    g=a[...,:3].max(-1).astype(np.uint8); g=np.where(a[...,3]>128,g,255).astype(np.uint8); base=cv2.morphologyEx(g,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))); ink=((base.astype(int)-g)>thr)&(m>0); ink=cv2.dilate(ink.astype(np.uint8),np.ones((grow,grow),np.uint8))&(m>0)
    al=(a[...,3]>200).astype(np.uint8); src=a[...,:3].copy(); bg=cv2.blur(src.astype(np.float32)*al[...,None],(61,61))/np.maximum(cv2.blur(al.astype(np.float32),(61,61)),1e-3)[...,None]; src[al==0]=bg[al==0].clip(0,255); ink&=cv2.erode(al,np.ones((5,5),np.uint8))
    o=cv2.inpaint(src,ink,4,cv2.INPAINT_TELEA).astype(np.float32); n=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,(h,w)),(0,0),.8); o+=(n/n.std()*3.2*ink)[...,None]; a[...,:3]=np.where(ink[...,None]>0,o,a[...,:3]).clip(0,255); cv2.imwrite(f,a); return int(ink.sum())
if __name__=='__main__':
    print('robe',clean(D+'oni/robe.png',[[(.545,.625),(.70,.625),(.72,.86),(.52,.86)]],22,5,41))
    for f in sorted(glob.glob(D+'lantern/body*.png')): print(f,clean(f,[[(.02,.10),(.33,.10),(.305,.18),(.215,.30),(.175,.40),(.02,.40)],[(-.01,.40),(.172,.40),(.205,.70),(.225,.84),(-.01,.84)],[(.78,.28),(.93,.28),(.93,.372),(.78,.372)]],20,5,45))
