"""Two repairs. The back wall darkens before the pier instead of ending in a ruled edge; the eye in the leg of the compass is worn like the metal round it. Keeps the originals as *_src.png."""
from bakelib import *
def once(p):
    q=p[:-4]+'_src.png'
    if not os.path.exists(q): cv2.imwrite(q,cv2.imread(p,-1))
    return cv2.imread(q,-1).astype(np.float32)/255
for f in('inner_c','inner_a'):      # the lit back wall falls into shadow before the pier, in the shape of hanging plants, instead of stopping at a ruled line
    im=once(P+f+'.png'); h,w=im.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); n=noise(h,w,150,3,4); d_=(noise(h,w,150,3,4)-.5)*330; m=np.where(xx<1712,ss(1709-430,1709-40,xx+d_),ss(1712+470,1712+70,xx-d_*1.2))*ss(760,1010,yy+(n-.5)*120); im[...,:3]*=(1-.90*m)[...,None]; cv2.imwrite(P+f+'.png',(im.clip(0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,2]); print(f,im.shape)
for f in('right_c','right_a'):      # and the pier itself comes out of that shadow slowly, in the same ragged shape
    im=once(P+f+'.png'); h,w=im.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); n=noise(h,w,120,7,4); n2=noise(h,w,28,9,3); m=ss(1708+430,1708+60,xx+(n-.5)*420+(n2-.5)*90)*ss(900,1130,yy+(n-.5)*160); im[...,:3]*=(1-.93*m)[...,None]; cv2.imwrite(P+f+'.png',(im.clip(0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,2]); print(f,im.shape)
for i in range(4):
    im=once(C+f'eye{i}.png'); h,w=im.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); r=np.hypot(xx-200,yy-200); a=im[...,3]; g=noise(h,w,9,5,3); g2=noise(h,w,60,8,2); scr=np.zeros((h,w),np.float32); R2=np.random.RandomState(3)
    for _ in range(26): x,y=R2.uniform(20,380,2); q=R2.uniform(-.5,.5)+.7; l=R2.uniform(14,60); cv2.line(scr,(int(x),int(y)),(int(x+l*math.cos(q)),int(y+l*math.sin(q))),float(R2.uniform(.3,1)),1,cv2.LINE_AA)
    k=(.62+.50*g)*(.80+.40*g2)*(1-.55*ss(118,158,r+(g2-.5)*40)); c=im[...,:3]*k[...,None]; c=c+scr[...,None]*np.array([.10,.24,.34],np.float32)*(.5 if i<3 else .2); c*=(1-.75*ss(152,163,r+(g-.5)*10))[...,None]
    im[...,:3]=c; im[...,3]=a*ss(168,160,r+(g2-.5)*22); cv2.imwrite(C+f'eye{i}.png',(im.clip(0,1)*255+.5).astype(np.uint8))
