"""NOT IN USE (order of the director, 06:00: only the worst point). The painter's neck: painter_torso.png, her body without the stub of neck that showed behind the head; collar.png, a standing collar of linen that hides where head and body meet (pixels of the torso picture, origin at (470,20))."""
import sys; sys.path[:0]=['scenes/s06','.']; import bake_paint as B; from bake_paint import *
from PIL import ImageDraw
a=rgba('assets/cut/cast/painter_rig/torso.png'); H,W=a.shape[:2]; g=Image.new('L',(W,H),0); ImageDraw.Draw(g).polygon([(500,-5),(720,-5),(720,70),(640,84),(560,74),(508,58),(498,40)],fill=255); m=cv2.GaussianBlur(np.asarray(g).astype(np.float32)/255,(0,0),2); a[...,3]*=1-m; sv(a,'opt/painter_torso')
Q=3; w,h=270*Q,160*Q; im=np.zeros((h,w,4),np.float32); q=lambda L:[((x-470)*Q,(y-20)*Q) for x,y in L]
TOP,_=curve(q([(486,44),(506,62),(540,80),(582,90),(628,92),(668,85),(700,72),(722,56)]),300); LOW,_=curve(q([(488,92),(514,118),(556,142),(604,154),(648,152),(686,137),(712,112),(728,84)]),300); u=np.linspace(0,1,300); TOP[:,1]+=Q*2.2*np.sin(u*2*np.pi*8.5)
g=Image.new('L',(w,h),0); ImageDraw.Draw(g).polygon([tuple(p) for p in np.concatenate([TOP,LOW[::-1]])],fill=255); al=cv2.GaussianBlur(np.asarray(g).astype(np.float32),(0,0),1.6); base=np.array([206,212,210],np.float32)*(1+.028*noise((h,w),1.6,2)+.03*noise((h,w),9,3))[...,None]; yy,xx=np.mgrid[:h,:w]
base*=(1-.30*np.clip((xx/w-.62)/.38,0,1)-.12*np.clip((.14-xx/w)/.14,0,1))[...,None]; im[...,:3]=base; im[...,3]=al
r=np.random.RandomState(4)
for i in range(19):      # the folds: blue-grey washes, then thin pen strokes, as on her sleeves
    k=int(8+i*15.6+r.uniform(-2,2)); A,D=TOP[k],LOW[min(299,k+r.randint(-6,7))]; M_=(A+D)/2+np.array([r.uniform(-7,7),0]); stroke(im,[A+(D-A)*.05,M_,A+(D-A)*r.uniform(.72,.97)],r.uniform(6,10),(140,154,164),seed=i,alpha=.55,dry=.5,hairs=5,taper=(.3,.5))
    if i%2: stroke(im,[A+(D-A)*.02+[9,0],M_+[9,0],A+(D-A)*r.uniform(.5,.8)+[7,0]],r.uniform(4,6),(240,240,232),seed=i+50,alpha=.8,dry=.4,hairs=4,taper=(.2,.5))
    if i%3!=1: stroke(im,[A,A+(D-A)*.3+[r.uniform(-3,3),0],A+(D-A)*r.uniform(.4,.7)],2.6,(52,50,56),seed=i+90,alpha=.85,dry=.4,hairs=2,taper=(.1,.6))
stroke(im,[tuple(p) for p in TOP[::12]],4.2,(46,44,50),seed=7,alpha=.92,dry=.08,hairs=3,taper=(.05,.08)); stroke(im,[tuple(p) for p in LOW[::20]],5.2,(34,34,44),seed=8,alpha=.95,dry=.05,hairs=3,taper=(.05,.08)); stroke(im,[tuple(p-np.array([0,15])) for p in LOW[8:-8:20]],2.8,(196,150,62),seed=9,alpha=.85,dry=.2,hairs=3)
im[...,3]=np.minimum(im[...,3],cv2.dilate(al,np.ones((9,9)))); sv(im,'opt/collar'); print('ok')
