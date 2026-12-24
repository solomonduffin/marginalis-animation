"""Round 1 of repairs: the long painted arm of the acorn child in one piece from its thin shoulder to the big hand, chipped like the wall, in five states -> assets/cut/s04/c1_arm*.png (shoulder at x=20, middle of the picture's height)."""
import numpy as np,cv2; cv2.setNumThreads(4)
C='assets/cut/s04/'; G=[cv2.imread(C+f'grab{i}.png',-1).astype(np.float32)/255 for i in(0,1)]; YC=226.; HX=700; r=np.random.RandomState(4)
def blot(h,w,s,seed): q=np.random.RandomState(seed).rand(h//s+3,w//s+3).astype(np.float32); return cv2.resize(q,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)[:h,:w]
def arm(n,src,bend,name,hand=1.):
    """n = length of the arm in px without the hand"""
    s=G[src].copy(); s[...,:3]*=s[...,3:]; H,hw=620,int(300*hand); W=20+n+hw+20; y,x=np.mgrid[0:H,0:W].astype(np.float32); u=np.clip((x-20)/n,0,1); w=.34+.66*u*u*(3-2*u); w=np.where(x>20+n,hand,w*(1+(hand-1)*u)); b=bend*np.sin(np.pi*np.clip((x-20)/(n+hw),0,1)); yy=(y-H/2-b)/w+YC
    xx=np.where(x<=20+n,HX-(20+n-x),HX+(x-20-n)/hand); xx=np.where(xx<10,10+np.mod(xx-10,600),xx); o=cv2.remap(s,xx.astype(np.float32),yy.astype(np.float32),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderValue=(0,0,0,0)); o[:,:20]=0
    q=.55*blot(H,W,9,1)+.45*blot(H,W,3,2); k=np.clip((q-.24)/.05,0,1); k=np.clip(k+np.clip((x-20-n+40)/160,0,.35),0,1); o*=k[...,None]; a=o[...,3:]; o[...,:3]=np.where(a>1e-3,o[...,:3]/np.maximum(a,1e-3),0); cv2.imwrite(C+f'c1_{name}.png',(np.clip(o,0,1)*255+.5).astype(np.uint8)); print(name,W,H)
arm(180,0,-30,'arm_a',.7); arm(330,0,-46,'arm_b',.9); arm(470,1,34,'arm_hold'); arm(590,1,-6,'arm_long'); arm(440,0,-40,'arm_open')
