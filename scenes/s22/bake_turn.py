"""s22, version 4: the woman's head turns a little to her right and left (the painter's own face, its features moved round the head, the outline stays).
Mouth shut, no other expression. Reads woman/body5, writes only woman/body6_l and woman/body6_r (toward the left or right edge of the picture)."""
import cv2,numpy as np,json
D='assets/cut/s22/'; a=cv2.imread(D+'woman/body5.png',-1).astype(np.float32); ox,oy=json.load(open(D+'parts5.json'))['woman/body5']; h,w=a.shape[:2]
Y,X=np.mgrid[0:h,0:w].astype(np.float32); x,y=X+ox,Y+oy
def turn(d,dy=1.5):
    r=((x-1158)/25.)**2+((y-363)/37.)**2; k=np.clip(1-r,0,1)**.75; b=a.copy(); b[...,:3]*=b[...,3:]/255
    q=cv2.remap(b,X-d*k,Y-dy*k,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    s=np.clip((x-1158)/22.*np.sign(d),-1,1)*np.clip(1.15-r,0,1); q[...,:3]*=(1+.16*np.minimum(s,0))[...,None]       # the cheek that turns away lies a little in shadow
    al=np.clip(q[...,3:],1,255); q[...,:3]=q[...,:3]/al*255; return np.clip(q,0,255).astype(np.uint8)
if __name__=='__main__':
    cv2.imwrite(D+'woman/body6_l.png',turn(-8.)); cv2.imwrite(D+'woman/body6_r.png',turn(7.))
