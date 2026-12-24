"""Eight single trees out of the Phebus field-and-forest page (Getty Ms. 27, fol. 56v)."""
import cv2, numpy as np; cv2.setNumThreads(4)
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
O='assets/cut/s06/'; im=np.asarray(Image.open('research/raw/landscapes/phebus_field_forest.jpg').convert('RGB'))[1660:2260,620:2780].copy()
hsv=cv2.cvtColor(im,cv2.COLOR_RGB2HSV); H,Sa,V=[hsv[...,i].astype(int) for i in range(3)]; R,G,B=[im[...,i].astype(int) for i in range(3)]
leaf=(H>18)&(H<42)&(Sa>85)&(V>95)&(R>B+45); green=(H>40)&(H<92)&(Sa>60)&(V>70)&(G>B+8); trunk=(V>118)&(Sa<75)&(R>B-2)
# name: crown (cx,cy,rx,ry, stem x), trunk box
T=dict(b=(362,205,98,178,(300,335,392,566)),c=(522,205,92,178,(486,332,566,556)),d=(672,218,92,172,(634,352,716,536)),e=(1424,222,104,198,(1390,392,1462,548)),f=(1586,238,102,184,(1542,384,1612,548)),g=(1752,235,92,186,(1716,396,1782,562)),h=(1938,275,88,170,(1896,410,1962,590)),a=(130,208,118,176,(104,340,196,580)))
n,lab,st,ce=cv2.connectedComponentsWithStats(cv2.morphologyEx(leaf.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)),connectivity=4)
yy,xx=np.mgrid[:im.shape[0],:im.shape[1]]
for k,(cx,cy,rx,ry,tb) in T.items():
    d=(np.abs((xx-cx)/rx)**2.6+np.abs((yy-cy)/ry)**2.6); core=d<1
    keep=(core&(green|leaf|((d<.62)&(yy>cy-ry*.2))))
    for i in range(1,n):                         # whole leaves only: in if the middle is in
        if st[i,4]<60 or st[i,4]>6000: continue
        x,y=ce[i]; ins=abs((x-cx)/rx)**2.6+abs((y-cy)/ry)**2.6; m=lab==i
        if .62<ins<1.12: keep|=cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0
        elif 1.12<=ins<2.2: keep&=~(cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0)
    x0,y0,x1,y1=tb; keep&=~((yy>y0+45)&((xx<x0)|(xx>x1)))|(yy<cy+ry*.92)
    tm=np.zeros_like(keep); tm[y0:y1,x0:x1]=trunk[y0:y1,x0:x1]; tm=cv2.morphologyEx(tm.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); q,l2,s2,_=cv2.connectedComponentsWithStats(tm); 
    if q>1: tm=(l2==1+int(np.argmax(s2[1:,4])))
    sky=((H>92)&(H<130)&(Sa>45))|((V<78)&(yy<cy-ry*.35)); keep&=~(cv2.morphologyEx(sky.astype(np.uint8),cv2.MORPH_OPEN,np.ones((4,4),np.uint8))>0)&(yy<cy-ry*.1)|(yy>=cy-ry*.1)
    keep=keep|tm; keep=cv2.morphologyEx(keep.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))); q,l2,s2,_=cv2.connectedComponentsWithStats(keep); keep=(l2==1+int(np.argmax(s2[1:,4]))).astype(np.uint8)
    keep=1-keep; q,l2,s2,_=cv2.connectedComponentsWithStats(keep); 
    for i in range(1,q):
        if s2[i,4]<900: keep[l2==i]=0
    keep=1-keep; a=cv2.GaussianBlur(keep.astype(np.float32),(0,0),1.3); a=np.clip((a-.42)/.3,0,1)
    ys,xs=np.where(a>0); Y0,Y1,X0,X1=ys.min()-4,ys.max()+5,xs.min()-4,xs.max()+5; Y0=max(Y0,0); X0=max(X0,0)
    c=im.astype(np.float32); c=np.clip((c-14)*1.27,0,255); c[...,2]*=.96; e=1-np.clip(cv2.GaussianBlur(keep.astype(np.float32),(0,0),3.)*2-1,0,1); e=np.where(tm>0,e*.35,e*.5)[...,None]; c=c*(1-e)+np.array([26,44,30])*e     # an ink edge
    out=np.dstack([c,a*255]).clip(0,255).astype(np.uint8)[Y0:Y1,X0:X1]; Image.fromarray(out).save(O+f'ph_{k}.png'); print(k,out.shape)
S=Image.new('RGB',(1900,640),(98,128,96)); x=10
for k in 'abcdefgh': i=Image.open(O+f'ph_{k}.png'); S.paste(i,(x,630-i.height),i); x+=i.width+10
S.save('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s06/trees.png')
