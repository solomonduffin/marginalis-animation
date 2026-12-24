"""the banderole (speech scroll) for the angels' and demons' quarrel: script lines from the same page of Getty Ms. Ludwig XIV 9, about pride; and a sky with a hole in the stars for the trumpet gag"""
import sys; sys.path.insert(0,'scenes/s10')
import numpy as np,cv2; from bake import src,save,noise,fbm,O,C; from PIL import Image
im=src(); ox,oy=1000,3450; H=150; L=[(900,2800,105),(900,2810,158),(910,2790,222),(900,2730,296),(130,2790,362),(130,2740,432)]; seg=[]
for x0,x1,cy in L:
    y=oy+cy*2-H//2; a=im[y:y+H,ox+x0:ox+x1].astype(np.float32); bg=cv2.GaussianBlur(cv2.dilate(a,np.ones((25,25),np.uint8)),(0,0),18); r=np.clip(a/np.maximum(bg,1),0,1).min(-1); ink=np.clip((.86-r)/.42,0,1); fy=np.clip(np.minimum(np.arange(H),H-1-np.arange(H))/22,0,1)[:,None]; seg.append(ink*fy)
ink=np.concatenate([np.pad(s,((0,0),(35,35))) for s in seg],1); w=ink.shape[1]; T=196; ink=np.pad(ink,((23,23),(0,0)))
ve=np.asarray(Image.open('assets/cut/page/vellum.png').convert('RGB')).astype(np.float32); row=np.concatenate([ve[500:500+T,300:3900],ve[900:900+T,300:3900][:,::-1],ve[1500:1500+T,300:3900],ve[1900:1900+T,300:3900][:,::-1]],1)[:,:w]; lo=cv2.GaussianBlur(row,(0,0),25); row=lo+(row-lo)*2.2
col=row*1.06; col=col*(1-ink[...,None])+np.array([52,30,22.])*ink[...,None]
yy=np.arange(T)[:,None].astype(np.float32); n1=noise(1,w,40,1)[0]*5+noise(1,w,7,2)[0]*2; n2=noise(1,w,40,3)[0]*5+noise(1,w,7,4)[0]*2; d=np.minimum(yy-n1[None]-1,T-2-yy-n2[None]); al=np.clip(d,0,1); col*=(1-.62*np.exp(-((d-5)/2.0)**2))[...,None]; col=col*(1-.20*np.clip(1-d/16,0,1)[...,None]); red=np.exp(-((d-12)/1.6)**2)[...,None]; col=col*(1-red*.75)+np.array([176,42,28.])*red*.75
print(w); save(np.dstack([col,al*255]),C+'scroll.png')
back=row*np.array([.80,.74,.70]); back*=(1-.62*np.exp(-((d-5)/2.0)**2))[...,None]; save(np.dstack([back,al*255]),C+'scroll_back.png')
# sky with an empty field for the trumpet's stars
s=np.asarray(Image.open(O+'sky.jpg')).astype(np.float32); b=np.load(O+'_blue.npy').astype(np.float32); h,w=s.shape[:2]; y,x=np.mgrid[0:h,0:w]
cx,cy,rx,ry=(1200/2880+.5)*0+w*.5+430*1.5,h*.5-190*1.5,560*1.5,330*1.5; m=np.clip((1-np.sqrt(((x-cx)/rx)**2+((y-cy)/ry)**2))*9,0,1)[...,None]
save(s*(1-m)+b*m,O+'sky2.jpg')
