"""the calendar ring: the red ownership stamp, the blurred patch beside it and a mark like an H are covered with turned pieces of the same ring. Runs once, after letters.py; the picture before is in assets/cut/s09/lettered2/d_band_r1.png"""
import cv2,numpy as np,os,shutil,sys
p='assets/cut/s09/d_band.png'; b='assets/cut/s09/lettered2/d_band_r1.png'
if not os.path.exists(b): shutil.copy(p,b)
a=cv2.imread(b,-1).astype(np.float32); H,W=a.shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); dx,dy=xx-W/2,yy-H/2; r=np.hypot(dx,dy); f=np.degrees(np.arctan2(dy,dx)); o=a.copy()
def patch(f0,f1,turn,r0,r1,ff=.35,rf=2.5):
    """the ring between f0 and f1 gets what lies `turn` degrees further on"""
    M=cv2.getRotationMatrix2D((W/2,H/2),turn,1); s=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC); k=np.clip((f-f0)/ff,0,1)*np.clip((f1-f)/ff,0,1)*np.clip((r-r0)/rf,0,1)*np.clip((r1-r)/rf,0,1); o[:]=o*(1-k[...,None])+s*k[...,None]
patch(40.3,46.9,6.8,690,762); patch(35.6,40.65,12.2,690,762); patch(51.7,53.5,2.0,767,796)
cv2.imwrite(p,o.clip(0,255).astype(np.uint8)); c=o[1600:2090,1520:2008]; cv2.imwrite(sys.argv[1],cv2.resize(np.where(c[...,3:]>30,c[...,:3],90).astype(np.uint8),None,fx=1.6,fy=1.6))
