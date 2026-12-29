"""s16, last order: the eyes for the close view, with whites (his own drawing, firm_face.py), and the face that lets go: the brows sunk, the lids a third down.
python scenes/s16/near_face.py   -> assets/cut/s16/firm/eyes_n*.png, eyes_soft.png, brows_let.png"""
import numpy as np,cv2
from PIL import Image
O='assets/cut/s16/firm/'; M='assets/cut/fool/motley/'; INK=(52,30,20); rd=lambda p:np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)
over=lambda b,c,a:np.dstack([(c*a[...,None]+b[...,:3]*b[...,3:]/255.*(1-a[...,None]))/np.maximum(a+b[...,3]/255.*(1-a),1e-3)[...,None],(a+b[...,3]/255.*(1-a))*255])
save=lambda a,n:Image.fromarray(a.clip(0,255).astype(np.uint8)).save(O+n)
def eye(n):
    l=rd(O+f'eyes_{n}.png'); w=rd(M+f'eyes_{n}.png'); m=cv2.morphologyEx((w[...,3]>90).astype(np.uint8)*255,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); m=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),np.uint8)),(0,0),1.)/255.
    b=np.dstack([np.zeros_like(l[...,:3])+(252,246,232),m*255]); return over(b,l[...,:3],l[...,3]/255.),l,m
for n in('down','up'): save(eye(n)[0],f'eyes_n{n}.png')
a,l,m=eye('left'); h,w=m.shape; lid=np.zeros((h,w),np.float32); ln=np.zeros((h,w),np.uint8)
for x0,x1 in((0,290),(290,w)):
    X=[x for x in range(x0,x1) if (m[:,x]>.5).sum()>6]; t=np.array([np.nonzero(m[:,x]>.5)[0].min() for x in X],float); b=np.array([np.nonzero(m[:,x]>.5)[0].max() for x in X],float); y=t+.25*(b-t)+5; y=cv2.GaussianBlur(y[None],(0,0),9)[0]
    for x,p,q in zip(X,t,y): lid[int(p)+4:int(q),x]=1
    cv2.polylines(ln,[np.stack([X,y],1).round().astype(np.int32)],False,255,15,cv2.LINE_AA)
top=(l[...,3]/255.)*0; a=over(a,np.zeros((h,w,3))+(226,208,176),cv2.GaussianBlur(lid,(0,0),1.)); y_=np.arange(h)[:,None]; thin=cv2.erode(l[...,3],np.ones((5,5),np.uint8))/255.; up=thin*(y_<165)*(cv2.dilate(lid,np.ones((3,3),np.uint8))<.5); a=over(a,np.zeros((h,w,3))+INK,up); a=over(a,np.zeros((h,w,3))+INK,cv2.GaussianBlur(ln/255.,(0,0),.9)); save(a,'eyes_soft.png')
b=rd(O+'brows_calm.png'); h,w=b.shape[:2]; o=np.zeros_like(b)
for x0,x1,an in((0,290,9),(290,w,-9)):      # sunk, the inner ends a little higher than the outer: tender, not tired
    q=b.copy(); q[:,:x0]=0; q[:,x1:]=0; ys,xs=np.nonzero(q[...,3]>90); A=cv2.getRotationMatrix2D((float(xs.mean()),float(ys.mean())),an,1.); A[1,2]+=6; o=np.maximum(o,cv2.warpAffine(q,A.astype(np.float32),(w,h)))
save(o,'brows_let.png')
