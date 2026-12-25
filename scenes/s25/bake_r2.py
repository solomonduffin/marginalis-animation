"""python scenes/s25/bake_r2.py (once, after bake.py): repairs of round 2 on two pictures of bake.py.
luc_blow.png: the scrap of the old tusk behind his right cheek is painted over with the skin of the cheek.
hell_back3.png: more fur, for the giant's shot (it needs 300 px more of the back): three overlapping pieces of hell_back2, never mirrored, joined along strands of hair, with its own back line and bristles that are not cut off."""
import os,numpy as np,cv2
from PIL import Image
cv2.setNumThreads(4); os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); O='assets/cut/s25/'; rg=np.random.default_rng(8)
L=lambda f:np.asarray(Image.open(f).convert('RGBA')).astype(np.float32)
def save(a,n): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(O+n)
b=L(O+'luc_blow.png'); x0,x1,y0,y1=1030,1175,1750,1845; q=b[y0:y1,x0:x1]; m=((q[...,0]-q[...,2]<62)&(q[...,3]>0)).astype(np.float32); m=cv2.dilate(m,np.ones((7,7),np.uint8)); m=cv2.GaussianBlur(m,(0,0),2.); Y_=np.arange(y0,y1)[:,None]; m=(m*np.clip((1838-Y_)/36.,0,1))[...,None]
yy=np.arange(y0,y1)[:,None]; s=b[y0+80:y1+80,x0-26:x1-26,:3]*(.60+.40*np.clip((yy-y0)/75.,0,1))[...,None]; q[...,:3]=q[...,:3]*(1-m)+s*m; save(b,'luc_blow.png')
src=L(O+'hell_back2.png'); W,H,Y0=850,1340,100; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); out=np.zeros((H,W,4),np.float32)
def strand(x_): n=cv2.GaussianBlur(rg.normal(0,1,(H,W)).astype(np.float32),(0,0),sigmaX=3.,sigmaY=16.); n/=n.std(); return np.clip((xx-x_+16*n+18*np.sin(yy/57)+.10*(yy-600))/5.,0,1)
for sx,dx,dy in((300,0,0),(236,190,26),(268,478,74)):
    w=min(640-sx,W-dx); p=np.zeros((H,W,4),np.float32); h=min(1240,H-Y0-dy); p[Y0+dy:Y0+dy+h,dx:dx+w]=src[:h,sx:sx+w]
    ed=strand(dx+66); A=p[...,3:]/255*ed[...,None]; out[...,:3]=out[...,:3]*(1-A)+p[...,:3]*A; out[...,3:]=np.maximum(out[...,3:],A*255)
prof=lambda x:Y0+34+10*np.sin(x/61+1)+6*np.sin(x/23)+.00016*np.maximum(x-120,0)**2
base=1188+Y0; lo=cv2.GaussianBlur(rg.normal(0,1,(1,W)).astype(np.float32),(0,0),3)[0]; lo=base+lo/lo.std()*11
out[...,3]*=np.clip(yy-prof(xx),0,1)
# under the back line nothing may be empty: fill with the fur of further down
hole=(out[...,3]<250)&(yy>prof(xx))&(yy<Y0+300)&(xx>120); sh=np.roll(out,-190,0); out[hole]=np.where(sh[hole][...,3:]>250,sh[hole],out[hole])
for i in range(420):
    x=rg.uniform(20,W); l=rg.uniform(34,84); k_=rg.uniform(.35,.95); pts=[(x+l*.75*u**1.5,prof(x)+18-l*u) for u in np.linspace(0,1,8)]; c=np.array([84,66,54.])*k_
    [cv2.line(out,tuple(int(v) for v in pts[j]),tuple(int(v) for v in pts[j+1]),(*[float(v) for v in c],255.),max(1,int(8-j)),cv2.LINE_AA) for j in range(7)]
out[...,3]*=np.clip((xx-10-22*rg.random((H,1)))/8,0,1)
save(out,'hell_back3.png')
B=Image.new('RGB',(1700,1340),(110,80,170)); a=Image.open(O+'hell_back2.png'); B.paste(a,(0,100),a); a=Image.open(O+'hell_back3.png'); B.paste(a,(400,0),a); t=Image.open(O+'luc_blow.png').crop((900,1600,1290,2000)); B.paste(t,(1310,0),t); B.save('out/frames/s25/bake_r2.jpg',quality=88)
