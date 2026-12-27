"""s26, round 4: python -m kit.gpuq cpu "s26 bake r4" -- .venv/Scripts/python.exe scenes/s26/bake_r4.py
assets/plates/s26/page09.png  the page of page.jpg with the last picture of s09 in its frame, the king taken out: the pieces of the burst are cut from it, so hands, head and column of light are torn to pieces with the page
assets/cut/s26/sh_NN sb_NN shards.json   those pieces (bake_page.shards on that page)
assets/cut/s26/six_wing2.png  the winged eye of s10 without the loose tail under it"""
import os,sys; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=[R,'scenes/s26']
import cv2,numpy as np,bake_page as B
cv2.setNumThreads(4); K=B.K
a=cv2.imread('assets/plates/s26/page.jpg').astype(np.float32); q=cv2.imread('assets/cut/s26/s09end.png',-1); h,w=q.shape[:2]; f=w/1000.
c=q[...,:3].copy(); hs=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[(np.array([(190,195),(330,200),(345,165),(400,165),(445,195),(450,270),(455,400),(470,425),(340,430),(330,330),(290,310),(190,305)],float)*f).astype(np.int32)],255)
s=cv2.resize(c,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); sm=cv2.resize(m,(s.shape[1],s.shape[0])); s=cv2.inpaint(s,(sm>10).astype(np.uint8),6,cv2.INPAINT_TELEA); s=cv2.resize(s,(w,h),interpolation=cv2.INTER_CUBIC).astype(np.float32); mm=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),6)[...,None]
g=np.random.default_rng(2).random((h,w,1)).astype(np.float32); hat=(np.sin((np.mgrid[0:h,0:w][0]*.9+np.mgrid[0:h,0:w][1]*.5)*.45)>.45)[...,None]; s=s*(.86+.2*g)*(1-.35*hat); c=c*(1-mm)+s*mm
W=int(1680*K); H=int(W*h/w); c=cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA); al=cv2.resize(q[...,3].astype(np.float32)/255,(W,H))[...,None]; x=int((5+1650)*K-W/2); y=int((-84-80+1160)*K-H/2); a[y:y+H,x:x+W]=a[y:y+H,x:x+W]*(1-al)+c*al; cv2.imwrite('assets/plates/s26/page09.png',a.clip(0,255).astype(np.uint8))
im=cv2.imread; cv2.imread=lambda p,*k:im('assets/plates/s26/page09.png' if p.endswith('page.jpg') else p,*k); B.shards(); cv2.imread=im
e=im('assets/cut/s10/six_wing.png',-1); h,w=e.shape[:2]; P=np.array([(374,234),(418,232),(424,262),(434,280),(428,330),(428,445),(370,445),(353,330),(350,297),(372,262)],float)*w/800; t=np.zeros((h,w),np.uint8); cv2.fillPoly(t,[P.astype(np.int32)],255); e[...,3]=(e[...,3]*(1-cv2.GaussianBlur(t,(0,0),1.2)/255.)).astype(np.uint8); cv2.imwrite('assets/cut/s26/six_wing2.png',e)
v=np.full((h,w,3),(90,60,60),np.float32); A=e[...,3:]/255.; v=v*(1-A)+e[...,:3]*A; cv2.imwrite('out/check/s26r4/eye.jpg',cv2.resize(v,(900,int(900*h/w)))); cv2.imwrite('out/check/s26r4/page09.jpg',cv2.resize(a[y-60:y+H+60,x-60:x+W+60],(1400,int(1400*(H+120)/(W+120)))))
