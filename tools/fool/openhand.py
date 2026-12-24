"""python tools/fool/openhand.py RIG_DIR   adds two forearms with an OPEN HAND (from the salute arm of s02, same card) as optional groups: show=('openL',) and show=('openR',)"""
import sys,os,json,numpy as np,cv2
from PIL import Image
O=sys.argv[1]; line='outline' in O; M='assets/cut/fool/motley/'; A=lambda p:np.asarray(Image.open(p).convert('RGBA')).astype(np.float32); rng=np.random.default_rng(5)
b=A('assets/cut/s02/fool2/foreLs.png'); H,W=b.shape[:2]; yy,xx=np.mgrid[:H,:W]
al=(b[...,3]>128).astype(np.uint8); d=cv2.distanceTransform(al,cv2.DIST_L2,5)
def thin(img):      # a thin edge of old card instead of the thick pale one
    o=img.copy(); lum=img[...,:3].mean(-1); rim=(d<11)&(lum>150)&((yy<395)|(d<9)); o[...,3]=np.clip((d-4.5)/1.5,0,1)*255; k=(rim&(d>4)).astype(np.float32); k=cv2.GaussianBlur(k,(0,0),.7)[...,None]; o[...,:3]=o[...,:3]*(1-k)+(np.array([198,174,134.])+rng.normal(0,6,(H,W,1)))*k; return o
g=A('assets/cut/fool/compass/legA.png'); gy,gx=np.where(cv2.erode((g[...,3]>200).astype(np.uint8),np.ones((41,41)))>0); i=len(gy)//2; cy,cx=int(gy[i]),int(gx[i]); gp=g[max(0,cy-20):cy+20,max(0,cx-20):cx+20,:3]; gp=np.concatenate([gp,gp[:,::-1]],1); gp=np.concatenate([gp,gp[::-1]],0); gold=np.tile(gp,(H//gp.shape[0]+1,W//gp.shape[1]+1,1))[:H,:W]
hsv=cv2.cvtColor(b[...,:3].astype(np.uint8),cv2.COLOR_RGB2HSV); cuff=((hsv[...,0]>14)&(hsv[...,0]<28)&(hsv[...,1]>120)&(yy>355)&(yy<392)).astype(np.uint8); cuff=cv2.morphologyEx(cuff,cv2.MORPH_CLOSE,np.ones((7,7)))[...,None]
c=thin(b); c[...,:3]=np.where(cuff>0,gold*1.05,c[...,:3])
s=A(M+'armR.png'); p=s[130:290,75:185,:3]; p=np.concatenate([p,p[:,::-1]],1); p=np.concatenate([p,p[::-1]],0); och=np.tile(p,(H//p.shape[0]+1,W//p.shape[1]+1,1))[:H,:W]
lum=b[...,:3].mean(-1); ink=np.clip((78-lum)/40.,0,1); inner=np.clip((d-9)/2.,0,1)*(yy<362); r=c.copy(); k=(inner*(1-ink*.8))[...,None]; r[...,:3]=r[...,:3]*(1-k)+och*k; dk=(inner*ink)[...,None]; r[...,:3]=r[...,:3]*(1-dk*.6)+np.array([74,50,36.])*dk*.6
edge=(np.clip(1-np.abs(d-9.5)/2.2,0,1)*(yy<392))[...,None]; r[...,:3]=r[...,:3]*(1-edge*.75)+np.array([66,46,36.])*edge*.75; r=r[:,::-1].copy()
def lines(a):
    from importlib import util
    l=a[...,:3].mean(-1); loc=cv2.GaussianBlur(l,(0,0),14); t=np.clip((loc-l-9)/26.,0,1); col=np.array([226,219,205.])*(1-t[...,None])+np.array([74,54,46.])*t[...,None]; return np.concatenate([col,a[...,3:4]],-1)
if line: c,r=lines(c),lines(r)
S=lambda a,n:Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(os.path.join(O,n)); S(c,'foreL_open.png'); S(r,'foreR_open.png')
f=os.path.join(O,'rig.json'); R=json.load(open(f)); P=R['parts']
P['foreLo']=dict(img='foreL_open.png',pivot=[200.,70.],z=9,zr=7.1,parent='armL',at=P['foreL']['at'],scale=1.,grp='openL'); P['foreRo']=dict(img='foreR_open.png',pivot=[W-200.,70.],z=9,parent='armR',at=P['foreR']['at'],scale=1.,grp='openR')
R['hides'].update(openL=['foreL','tasA'],openR=['foreR','handR','tasB']); json.dump(R,open(f+'.new','w'),indent=1); os.replace(f+'.new',f); print('ok',O)
