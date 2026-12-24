"""The little angel's open hand closing on nothing: three folded states bent out of the painted hand itself (hand_offer.png), fingers and thumb as two paper pieces.
Run from the project root. Writes parts/hand_offer_1..3.png, same canvas offset for all, and their pivots into parts.json."""
import json,math,numpy as np,cv2
from PIL import Image,ImageDraw
D='assets/cut/s13/parts/'; K=4; P=60
im=np.asarray(Image.open(D+'hand_offer.png').convert('RGBA')).astype(np.float32); im=np.pad(im,((P,P),(P,P),(0,0))); H,W=im.shape[:2]
def mask(poly,soft=1.2):
    m=Image.new('L',(W*K,H*K),0); ImageDraw.Draw(m).polygon([((x+P)*K,(y+P)*K) for x,y in poly],fill=255); return cv2.GaussianBlur(np.asarray(m.resize((W,H),Image.LANCZOS)).astype(np.float32)/255,(0,0),soft)
THUMB=[(58,-4),(100,2),(136,18),(172,40),(172,62),(150,58),(124,50),(100,40),(60,22)]   # the thumb and its root
tm=mask(THUMB)
def bend(img,bones):
    """bones: list of (px,py, radius of the soft joint, angle, direction): everything beyond the joint (along -direction) turns about it, one joint after the other from the root to the tip"""
    yy,xx=np.mgrid[0:H*2,0:W*2].astype(np.float32); X,Y=xx/2.,yy/2.   # output at double size, inverse map
    # forward warp of a fine grid, then invert by drawing quads
    gx,gy=np.meshgrid(np.arange(0,W+1,3,dtype=np.float32),np.arange(0,H+1,3,dtype=np.float32)); fx,fy=gx.copy(),gy.copy(); done=[]
    M=np.eye(3)
    ws=[1/(1+np.exp(-((gx-(jx+P))*dx+(gy-(jy+P))*dy)/r)) for jx,jy,r,a,(dx,dy) in bones]
    ang=np.zeros_like(gx)
    Ms=[np.eye(3)]
    for (jx,jy,r,a,d) in bones:
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); q=np.array([[c,-s,(jx+P)-c*(jx+P)+s*(jy+P)],[s,c,(jy+P)-s*(jx+P)-c*(jy+P)],[0,0,1]]); Ms.append(Ms[-1]@q)
    w=[1-ws[0]]+[ws[i]*(1-(ws[i+1] if i+1<len(ws) else 0)) for i in range(len(ws))]; tot=sum(w)
    fx=sum(k*(m[0,0]*gx+m[0,1]*gy+m[0,2]) for k,m in zip(w,Ms))/tot; fy=sum(k*(m[1,0]*gx+m[1,1]*gy+m[1,2]) for k,m in zip(w,Ms))/tot
    out=np.zeros((H*2,W*2,4),np.float32); pm=img.copy(); pm[...,:3]*=pm[...,3:]/255
    n,mm=gx.shape
    for i in range(n-1):
        for j in range(mm-1):
            x0,y0=int(gx[i,j]),int(gy[i,j]); 
            if pm[max(0,y0-1):y0+5,max(0,x0-1):x0+5,3].max()<=0: continue
            for tri in(((i,j),(i,j+1),(i+1,j)),((i+1,j+1),(i+1,j),(i,j+1))):
                s=np.float32([[gx[t],gy[t]] for t in tri]); d=np.float32([[fx[t]*2,fy[t]*2] for t in tri]); bx0,by0=np.floor(d.min(0)-1).astype(int); bx1,by1=np.ceil(d.max(0)+2).astype(int); bx0,by0=max(bx0,0),max(by0,0); bx1,by1=min(bx1,W*2),min(by1,H*2)
                if bx1<=bx0 or by1<=by0: continue
                A=cv2.getAffineTransform(s,d-np.float32([bx0,by0])); t=cv2.warpAffine(pm,A,(bx1-bx0,by1-by0),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); m=np.zeros((by1-by0,bx1-bx0),np.uint8); cc=(d-np.float32([bx0,by0])); ce=cc.mean(0); cv2.fillConvexPoly(m,np.round((ce+(cc-ce)*1.12)*16).astype(np.int32),255,shift=4); m=m>0; b=out[by0:by1,bx0:bx1]; m&=t[...,3]>=b[...,3]-2; b[m]=t[m]
    return np.clip(out,0,255)
fing=im.copy(); fing[...,3]*=1-mask([(58,-4),(100,2),(136,18),(146,26),(138,52),(124,50),(100,40),(60,22)]); th=im.copy(); th[...,3]*=tm
J=json.load(open(D+'parts.json')); pv=J['hand_offer']['piv']
f1,f2,f3=(-.80,.60),(-.94,-.34),(-.62,-.78)     # which way each joint of the fingers looks
for n,(a,b,c,t1,t2) in enumerate(((16,20,18,-4,-6),(32,42,26,-8,-11),(48,62,34,-14,-18)),1):
    F=bend(fing,[(92,88,7,a,(-1,.1)),(44,72,6,b,(-.8,-.5)),(20,42,5,c,(-.45,-.9))]); T=bend(th,[(148,48,8,t1,(-1,-.4)),(104,30,6,t2,(-1,-.3))])
    # a soft painted shadow of the thumb on the fingers, then the thumb
    sh=cv2.GaussianBlur(np.roll(np.roll(T[...,3],6,0),-3,1),(0,0),5)/255*.5; sh*=1/(1+np.exp((np.arange(W*2)[None]-(P+92)*2)/14.)); F[...,:3]*=1-sh[...,None]*np.array([.8,.95,1.]); A=T[...,3:]/255
    if n>1: # the hollow of the hand lies in shadow
        c=cv2.morphologyEx((np.maximum(F[...,3],T[...,3])>40).astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61))) if n==3 else None
        if c is not None: a=cv2.GaussianBlur(cv2.erode(c,np.ones((7,7),np.uint8)).astype(np.float32),(0,0),1.5)[...,None]; g=cv2.GaussianBlur(np.random.RandomState(3).normal(0,1,(H*2,W*2)).astype(np.float32),(0,0),1.6)[...,None]*26; base=np.concatenate([np.clip(np.array([92,50,26],np.float32)+g,0,255)*a,255*a],-1); fa=F[...,3:]/255; F=base*(1-fa)+F
    O=F*(1-A)+T; al=O[...,3:]; O[...,:3]=np.where(al>0,O[...,:3]*255/np.maximum(al,1),0)
    ys,xs=np.where(al[...,0]>2); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; o=np.clip(O[y0:y1,x0:x1],0,255).astype(np.uint8); Image.fromarray(o,'RGBA').save(D+f'hand_offer_{n}.png'); J[f'hand_offer_{n}']=dict(piv=[(pv[0]+P)*2-float(x0),(pv[1]+P)*2-float(y0)],size=[int(x1-x0),int(y1-y0)],k=.5); print(n,o.shape,J[f'hand_offer_{n}'])
json.dump(J,open(D+'parts.json','w'))
