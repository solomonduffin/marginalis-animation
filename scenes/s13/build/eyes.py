"""Two looks the shared Fool does not have: gold ring eyes turned up to the Compass, plain eyes turned down to his work. Made only from his own painted eyes."""
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as nd
D='assets/cut/fool/motley/'; O='assets/cut/s13/fool13/'
def L(n): return np.array(Image.open(D+n+'.png').convert('RGBA')).astype(np.float32)
def make(base,iris,r,out,shift):
    B=L(base); I=L(iris); lab,n=nd.label(B[...,3]>90); o=B.copy(); hh,ww=B.shape[:2]; yy,xx=np.mgrid[:hh,:ww]
    li,_=nd.label(I[...,3]>90)
    for c in range(1,n+1):
        m=lab==c
        if m.sum()<900: continue
        ys,xs=np.where(m); cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2; w,h=np.ptp(xs),np.ptp(ys)
        inn=nd.binary_erosion(nd.binary_fill_holes(m),iterations=max(5,int(h*.075)))       # the opening inside the ink line
        lum=B[...,:3].mean(2); lite=B[...,:3][inn&(lum>np.percentile(lum[inn],70))]; col=np.median(lite,0)
        rs=np.random.default_rng(c); noise=cv2.GaussianBlur(rs.normal(0,1,(hh,ww)).astype(np.float32),(0,0),2.2)*28
        o[inn,:3]=np.clip(col+noise[inn,None],0,255)
        # the iris: a disc out of the same painter's eye, moved
        k=[j for j in range(1,li.max()+1) if (li==j).sum()>900]; j=min(k,key=lambda j:abs(np.where(li==j)[1].mean()-cx)); y2,x2=np.where(li==j); ix,iy=(x2.min()+x2.max())/2,(y2.min()+y2.max())/2
        dx,dy=shift[0]*w,shift[1]*h; mp=lambda a:cv2.warpAffine(a,np.float32([[1,0,cx+dx-ix],[0,1,cy+dy-iy]]),(ww,hh),flags=cv2.INTER_CUBIC)
        J=mp(I); d=np.hypot(xx-cx-dx,yy-cy-dy); a=np.clip(r-d,0,1)*cv2.GaussianBlur(inn.astype(np.float32),(0,0),.8); o[...,:3]=o[...,:3]*(1-a[...,None])+np.clip(J[...,:3],0,255)*a[...,None]
    Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(O+out)
make('eyes_goldwide','eyes_gold',54,'eyes_goldup.png',(-.17,-.24))
make('eyes_wide','eyes_wide',50,'eyes_downside.png',(-.17,.20))
make('eyes_goldwide','eyes_gold',54,'eyes_goldside.png',(-.22,.07)) # at the Compass in front of him (13.9-14.9)
