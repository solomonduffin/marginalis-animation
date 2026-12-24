"""Round 2 of repairs (24 Dec). blocks.png: three stones of the tower itself on a board, for the sling of the wheel; stone_grey.png: the stone of the carriers in the grey of the tower; halo_saw.png: the teeth of the halo raked like those of a saw.
    .venv/Scripts/python.exe scenes/s07/bake_c2.py"""
import os,sys,math,numpy as np,cv2; sys.path[:0]=['scenes/s07']
from lib import quilt
C='assets/cut/s07/'
def blocks():
    w=cv2.imread('assets/plates/s07/wall0.png',-1)[...,:3].astype(np.float32); W,H=420,400; o=np.zeros((H,W,4),np.float32); L=cv2.cvtColor(np.uint8(w[:700]),cv2.COLOR_BGR2GRAY); m=np.abs(cv2.GaussianBlur(np.float32(L),(0,0),1.5)-np.median(L)); bx=cv2.boxFilter((m>26).astype(np.float32),-1,(80,56)); PT=[]
    for y in range(40,640,20):
        for x in range(250,760,20):
            if bx[y,x]<.012: PT.append(w[y-26:y+26,x-38:x+38].copy())
    print(len(PT),'clean patches')
    def stone(x0,y0,x1,y1,sx,sy,b):
        h,wd=y1-y0,x1-x0; t=quilt(h,wd,PT,sx).astype(np.float32)*b; yy,xx=np.mgrid[:h,:wd].astype(np.float32); wob=lambda n,k:2.2*np.sin(np.arange(n)/23.+k)+1.2*np.sin(np.arange(n)/7.+k*3)
        d=np.minimum(np.minimum(xx-wob(h,1)[:,None]-3,wd-4-xx-wob(h,2)[:,None]),np.minimum(yy-wob(wd,3)[None]-3,h-4-yy-wob(wd,4)[None])); a=np.clip(d,0,1)
        lit=np.clip(1-(yy/ (h*.16)),0,1)*.35-np.clip((yy-h*.8)/(h*.2),0,1)*.35-np.clip((xx-wd*.88)/(wd*.12),0,1)*.25; t=np.clip(t*(1+lit[...,None]),0,255); ink=np.clip(1-(d-3.2)/1.4,0,1)[...,None]; t=t*(1-ink*.85)+np.array([22,24,30.])*ink*.85
        q=o[y0:y1,x0:x1]; q[...,:3]=q[...,:3]*(1-a[...,None])+t*a[...,None]; q[...,3]=np.maximum(q[...,3],a*255)
    stone(28,196,214,352,300,20,1.12); stone(206,200,394,352,560,170,1.02); stone(104,48,316,206,330,180,1.18)
    bm=cv2.imread(C+'beam.png',-1); bm=cv2.rotate(bm,cv2.ROTATE_90_CLOCKWISE); bh=44; L=int(bm.shape[1]*bh/bm.shape[0]); bm=cv2.resize(bm,(max(L,W),bh),interpolation=cv2.INTER_AREA)[:, :W].astype(np.float32); bm[:,:3,3]=0; a=bm[...,3:]/255; q=o[338:338+bh]; q[...,:3]=q[...,:3]*(1-a)+bm[...,:3]*a; q[...,3]=np.maximum(q[...,3],bm[...,3])
    cv2.imwrite(C+'blocks.png',np.clip(o,0,255).astype(np.uint8))
def grey():
    a=cv2.imread('assets/cut/cast/wrk_hod/load.png',-1); g=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32); w=cv2.imread('assets/plates/s07/wall0.png',-1)[...,:3].reshape(-1,3).mean(0); m=g[a[...,3]>200].mean(); a[...,:3]=np.clip(g[...,None]/m*w*1.25,0,255).astype(np.uint8); cv2.imwrite(C+'stone_grey.png',a)
def saw():
    a=cv2.imread(C+'halo.png',-1); h,w=a.shape[:2]; yy,xx=np.mgrid[:h,:w].astype(np.float32); x,y=xx-(w-1)/2,yy-(h-1)/2; r=np.hypot(x,y); R0,R1=462.,592.; u=np.clip((r-R0)/(R1-R0),0,1.2); th=np.arctan2(y,x)-math.radians(7.5)*u     # the outer end of every tooth is pushed on: steep in front, long behind
    X=(w-1)/2+r*np.cos(th); Y=(h-1)/2+r*np.sin(th); cv2.imwrite(C+'halo_saw.png',cv2.remap(a,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LANCZOS4))
if __name__=='__main__': blocks(); grey(); saw()
def sky():
    """the torn upper edge of the red cloth goes down behind the clouds of the throne: nobody could say what the red spikes were"""
    a=cv2.imread('assets/plates/s07/sky.jpg').astype(np.float32); H,W=a.shape[:2]; k=W/900.; red=(a[...,2]>1.9*a[...,1]); red=cv2.medianBlur(red.astype(np.uint8)*255,21)>0; y0,y1=int(215*k),int(345*k); b=np.array([y0+np.argmax(red[y0:y1+80,x]) if red[y0:y1+80,x].any() else y1 for x in range(W)],np.float32)-9
    B=342*k+5*np.sin(np.arange(W)/37.)+3*np.sin(np.arange(W)/11.); T=150*k; yy,xx=np.mgrid[:H,:W].astype(np.float32); my=np.where(yy<T,yy,np.where(yy<B,T+(yy-T)*(b-T)/(B-T),yy)); o=cv2.remap(a,xx,my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); sh=np.clip(1-(yy-B)/26.,0,1)*(yy>=B)*.6; cv2.imwrite('assets/plates/s07/sky_c2.jpg',np.clip(o*(1-sh[...,None]),0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
if __name__=='__main__': sky()
