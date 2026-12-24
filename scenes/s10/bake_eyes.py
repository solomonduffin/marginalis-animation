"""s10: the great devil before the lens gets eyes that can look: at us, past us, at us again with the grin; and the sky after the horn, without one star (a breath of darker blue where the gold was).
python scenes/s10/bake_eyes.py -> assets/cut/s10/lens_us.png, lens_past.png, lens_us_grin.png, assets/plates/s10/sky0.jpg"""
import numpy as np,cv2,math
from PIL import Image
C='assets/cut/s10/'; P='assets/plates/s10/'
def eyes(src,dst,dx,dy=0.):
    a=np.asarray(Image.open(C+src+'.png').convert('RGBA')).astype(np.float32); a[...,:3]*=a[...,3:]/255; a=cv2.resize(a,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); h,w=a.shape[:2]; k=4.
    for (cx,cy),lid,col in (((156.,473.),((133.,463.5),(180.,484.5)),(246,206,96)),((281.5,472.),((259.,481.5),(304.,459.5)),(246,206,96))):
        m=np.zeros((h,w),np.uint8); cv2.ellipse(m,(int(cx*k),int((cy+2)*k)),(int(23*k),int(17*k)),0,0,360,255,-1,cv2.LINE_AA); (x0,y0),(x1,y1)=lid; s=(y1-y0)/(x1-x0); X,Y=np.meshgrid(np.arange(w)/k,np.arange(h)/k); under=np.clip((Y-(y0+s*(X-x0)))*2.,0,1); M=(m/255.*under)[...,None]
        inner=np.zeros((h,w),np.uint8); cv2.ellipse(inner,(int(cx*k),int((cy+2)*k)),(int(20*k),int(14.5*k)),0,0,360,255,-1,cv2.LINE_AA); N=(inner/255.*np.clip((Y-(y0+s*(X-x0))-2.5)*2.,0,1))[...,None]
        e=np.zeros((h,w,3),np.float32)+np.array(col,np.float32); d=np.hypot(X-(cx+dx),Y-(cy+4.5+dy))[...,None]; e=e*(.80+.2*np.clip((Y-cy+8)/14,0,1))[...,None]; e=np.where(d<9.6,np.array((205,52,20.)),e); e=np.where(d<5.2,np.array((14,8,10.)),e); g=np.hypot(X-(cx+dx-2.6),Y-(cy+1.8+dy))[...,None]; e=np.where(g<1.5,np.array((255,250,235.)),e); e=cv2.GaussianBlur(e.astype(np.float32),(0,0),1.6)
        a[...,:3]=a[...,:3]*(1-M)+np.array((16,10,12.))*M; a[...,:3]=a[...,:3]*(1-N)+e*N
    a=cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); a[...,:3]/=np.maximum(a[...,3:],1)/255; Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(C+dst+'.png'); print(dst,a.shape)
def sky():
    s=np.asarray(Image.open(P+'sky.jpg').convert('RGB')).astype(np.float32); b=np.load(P+'_blue.npy').astype(np.float32); d=np.abs(s-b).sum(2); m=np.clip((cv2.GaussianBlur(d,(0,0),2)-60)/60,0,1)[...,None]; Image.fromarray(np.clip(b*(1-.17*m),0,255).astype(np.uint8)).save(P+'sky0.jpg',quality=95); print('sky0',b.mean((0,1)))
eyes('lens_wait','lens_us',0); eyes('lens_wait','lens_past',-10.5,-1.); eyes('lens_grin','lens_us_grin',0); sky()
