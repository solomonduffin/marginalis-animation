"""python tools/fool/pins.py SRC_RIG OUT_RIG   the Fool's shoulders: one real rounded sleeve head, a brass pin (joint of the 1600s dividers) at both shoulders, a slit in the hanging sleeve behind the fist"""
import sys,os,json,shutil,numpy as np,cv2
from PIL import Image
src,out=sys.argv[1:3]; line='outline' in src
if src!=out: shutil.copytree(src,out,dirs_exist_ok=True)
L=lambda n:np.asarray(Image.open(os.path.join(src,n)).convert('RGBA')).astype(np.float32); rng=np.random.default_rng(3)
rig=json.load(open(os.path.join(src,'rig.json')))['parts']
def over(a,b):
    al=b[...,3:4]/255; A=a[...,3:4]/255; o=al+A*(1-al); rgb=(b[...,:3]*al+a[...,:3]*A*(1-al))/np.maximum(o,1e-4); return np.concatenate([rgb,o*255],-1)
def pin(a,x,y,d):
    j=np.asarray(Image.open('assets/cut/fool/compass/joint.png').convert('RGBA')); ys,xs=np.where(j[...,3]>128); j=j[ys.min():ys.max()+1,xs.min():xs.max()+1]; s=d/max(j.shape[:2]); j=cv2.resize(j,None,fx=s,fy=s,interpolation=cv2.INTER_AREA).astype(np.float32)
    if line: g=j[...,:3].mean(-1,keepdims=True); j[...,:3]=g*.35+np.array([214,200,170.])*.65*(g/ g.mean())**.6
    h,w=j.shape[:2]; lay=np.zeros_like(a); x0,y0=int(round(x-w/2)),int(round(y-h/2)); lay[y0:y0+h,x0:x0+w]=j
    sh=np.zeros_like(a); sh[...,:3]=(28,20,18); sh[...,3]=cv2.GaussianBlur(np.roll(lay[...,3],(3,2),(0,1)),(0,0),3)*.6*(a[...,3]/255); return over(over(a,sh),lay)
# left sleeve: hull of the shoulder disc and the sleeve below, filled with its own cloth
a=L('armL.png'); H,W=a.shape[:2]; px,py=rig['armL']['pivot']; r=54; Y=350; row=np.where(a[Y,:,3]>128)[0]; x0,x1=row.min()+3,row.max()-1
th=np.linspace(0,2*np.pi,80); P=np.concatenate([np.stack([px+r*np.cos(th),py+r*np.sin(th)],1),[[x0,Y],[x1,Y]]]).astype(np.float32); hull=cv2.convexHull(P)[:,0]
S=4; m=np.zeros((H*S,W*S),np.uint8); cv2.fillPoly(m,[np.round(hull*S).astype(np.int32)],255); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
tex=np.zeros((H,W,3),np.float32); pat=a[380:500,60:165,:3]; pat=np.concatenate([pat,pat[:,::-1]],1); pat=np.concatenate([pat,pat[::-1]],0); tex=np.tile(pat,(H//pat.shape[0]+1,W//pat.shape[1]+1,1))[:H,:W]
M=cv2.getRotationMatrix2D((W/2,H/2),-28,1.); tex=cv2.warpAffine(np.tile(pat,(3,3,1))[:H*2,:W*2],M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
dist=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); yy,xx=np.mgrid[:H,:W]; wob=cv2.GaussianBlur(rng.normal(size=(H,W)).astype(np.float32),(0,0),9); wob/=wob.std()
shade=1-.30*np.exp(-dist/9.)*(xx>px-20+.0*yy)-.10*np.exp(-dist/22.); col=tex*shade[...,None]
ink=np.clip(1-np.abs(dist-6-wob*.7)/1.9,0,1)*(yy<Y+6); col=col*(1-ink[...,None]*.85)+np.array([38,30,34.])*ink[...,None]*.85
rim=np.clip((4.2-dist)/1.6,0,1); col=col*(1-rim[...,None])+(np.array([205,184,146.])+rng.normal(0,5,(H,W,1)))*rim[...,None]
cap=np.concatenate([col,m[...,None]*255],-1); w=np.clip((yy-(Y-90))/80.,0,1); w=w*w*(3-2*w); low=a.copy(); low[...,3]*=w; cap[...,3]*=np.clip((Y+2-yy)/3.,0,1); new=over(cap,low); new=pin(new,px,py,50)
Image.fromarray(np.clip(new,0,255).astype(np.uint8)).save(os.path.join(out,'armL.png'))
b=L('armR.png'); Image.fromarray(np.clip(pin(b,*rig['armR']['pivot'],46),0,255).astype(np.uint8)).save(os.path.join(out,'armR.png'))
# the slit the fist comes out of
c=L('foreR.png'); hx,hy=rig['handR']['at']; h,w=c.shape[:2]; yy,xx=np.mgrid[:h,:w]; t=np.radians(14); u=(xx-hx+4)*np.cos(t)+(yy-hy-2)*np.sin(t); v=-(xx-hx+4)*np.sin(t)+(yy-hy-2)*np.cos(t); e=np.sqrt((u/92)**2+(v/122)**2)
k=np.clip((1-e)/.10,0,1)*(c[...,3]/255); edge=np.clip(1-np.abs(e-1)/.035,0,1)*(c[...,3]/255); dark=np.array([44,26,20.]) if not line else np.array([120,100,78.]); c[...,:3]=c[...,:3]*(1-k[...,None]*.88)+dark*k[...,None]*.88; c[...,:3]=c[...,:3]*(1-edge[...,None]*.7)+np.array([60,40,30.])*edge[...,None]*.7
Image.fromarray(np.clip(c,0,255).astype(np.uint8)).save(os.path.join(out,'foreR.png')); print('ok',out)
