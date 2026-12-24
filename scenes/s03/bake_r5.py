"""round 5: the brass shoulder pin, cut out of the Fool's own sleeve (assets/cut/fool/motley/armL.png, read only), ringed with ink and polished. It is laid over the small one in this scene.
python scenes/s03/bake_r5.py  -> assets/cut/s03/p_pin.png"""
import numpy as np, cv2
from PIL import Image
a=np.asarray(Image.open('assets/cut/fool/motley/armL.png').convert('RGBA')).astype(np.float32)[82-28:82+28,265-28:265+28]; K=4; N=56*K+40
b=cv2.resize(a[...,:3],None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC).clip(0,255)/255; Y,X=np.mgrid[0:N,0:N].astype(np.float32); c=(N-1)/2; r=np.hypot(X-c,Y-c)/K
o=np.zeros((N,N,3),np.float32)+np.array([.10,.055,.03],np.float32); in_=np.zeros((N,N,3),np.float32); in_[20:20+56*K,20:20+56*K]=b
l=in_@np.array([.3,.59,.11],np.float32); l=np.clip((l-.10)/.62,0,1)**.8; lo,mi,hi=[np.array(v,np.float32) for v in((.30,.15,.03),(.93,.64,.17),(1.,.93,.66))]
col=np.where(l[...,None]<.55,lo+(mi-lo)*(l/.55)[...,None],mi+(hi-mi)*((l-.55)/.45).clip(0,1)[...,None])
dome=np.clip(1-((X-c)/K*-.6+(Y-c)/K*-.8+r*.55)/-22,0,1.6); u=((c-X)*.5+(c-Y)*.85)/K/24.5; col=col*(.92+.38*u)[...,None]                 # light from the upper left, as on the rest of him
hl=np.exp(-(((X-c)/K+7)**2+((Y-c)/K+10)**2)/22.); col=col+(np.array([1.,.97,.84],np.float32)-col)*(hl*.95)[...,None]
m=np.clip((23.6-r)*K/2,0,1); o=o*(1-m[...,None])+col*m[...,None]; al=np.clip((28.5-r)*K/2,0,1)
Image.fromarray((np.dstack([o.clip(0,1),al])*255+.5).astype(np.uint8)).save('assets/cut/s03/p_pin.png'); print('p_pin',N)
