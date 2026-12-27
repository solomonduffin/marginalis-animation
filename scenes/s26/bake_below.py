"""the good valley from straight above, a piece of the painted land of s15 with castle, crooked house, sheep and swans of s02 on it -> assets/plates/s26/below.jpg"""
import cv2,numpy as np
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
K='assets/cut/s02/'; V=K+'v2/'
a=Image.open('assets/plates/s15/land.jpg').convert('RGB').crop((300,3300,5820,6700)).resize((3680,2267),Image.LANCZOS)      # 1.5 : 1
q=np.asarray(a).astype(np.float32)/255; l=q.mean(-1,keepdims=True); q=l+(q-l)*1.06; q=np.clip(q*np.array((1.04,1.04,.94)),0,1); a=Image.fromarray((q*255).astype(np.uint8)).convert('RGBA')
def put(f,x,y,h,flip=False,sh=.45,tint=(1,1,1)):
    b=Image.open(f).convert('RGBA'); b=b.resize((max(1,round(b.width*h/b.height)),h),Image.LANCZOS); b=b.transpose(Image.FLIP_LEFT_RIGHT) if flip else b; c=np.asarray(b).astype(np.float32); c[...,:3]*=np.array(tint); s=np.zeros_like(c); s[...,3]=cv2.GaussianBlur(c[...,3],(0,0),max(1.5,h*.025))*sh; s[...,:3]=(20,24,18)
    X,Y=int(x-b.width/2),int(y-h); a.alpha_composite(Image.fromarray(s.astype(np.uint8)),(X+int(h*.10),Y+int(h*.05))); a.alpha_composite(Image.fromarray(c.clip(0,255).astype(np.uint8)),(X,Y))
def castle():
    b=np.asarray(Image.open('assets/cut/s15/p_castle.png').convert('RGBA')).astype(np.float32); h,w=b.shape[:2]; x=np.linspace(-1,1,w); lim=h*(.86+.12*np.sqrt(np.clip(1-x*x,0,1)))+h*.012*np.sin(x*31)+h*.01*np.sin(x*77); b[...,3]*=np.clip((lim[None]-np.arange(h)[:,None])/(h*.035),0,1); Image.fromarray(b.astype(np.uint8)).save('assets/cut/s26/castle_.png'); put('assets/cut/s26/castle_.png',2415,640,500,tint=(1.03,1.,.95),sh=.3)
if __name__=='__main__':
    import sys
    U=1.5; T=lambda n,x,y,h,**k:put(n,x*U,y*U,round(h*U),**k)
    for i,(x,y,h) in enumerate(((1515,125,120),(672,1150,130),(327,1062,110),(2040,1215,125),(2130,1345,130),(2215,112,130),(492,880,100),(982,108,100),(780,1512,120))): T(K+'tree_round'+'.png',x,y,h*(1.,.92,1.08)[i%3],flip=i%2==1,tint=(.95,1.,.9))
    castle(); [T(K+'tree_round.png',x,y,h,flip=h%2==0,tint=(.95,1.,.9)) for x,y,h in((1435,432,52),(1500,444,60),(1572,440,49),(1650,446,57),(1722,440,50),(1788,430,62))]; T('assets/plates/s02/house_done.png',455,1330,215); T('assets/cut/s15/p_barn_may.png',2230,760,170,tint=(1.25,1.1,.88))
    for i,(x,y) in enumerate(((930,1300),(1010,1275),(1085,1335),(985,1385),(1165,1290))): T(V+f'sheep{1+i%3}.png',x,y,44,flip=i in(1,3))
    T(V+'lamb1.png',1040,1390,28); T(V+'swan1.png',1560,1040,46); T(V+'swan2.png',1625,1085,40)
    a.convert('RGB').save('assets/plates/s26/below.jpg',quality=93); print(a.size); b=a.convert('RGB'); b.thumbnail((1500,1000)); b.save(sys.argv[1]) if len(sys.argv)>1 else None
