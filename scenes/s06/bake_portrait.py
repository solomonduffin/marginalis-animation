"""The one permitted picture: the Fool crowned, on gold. Real worn gold leaf (book/gold_worn_luke), frame from the hunting book's page."""
import sys; sys.path[:0]=['scenes/s06','.']
import cv2, numpy as np; from PIL import Image, ImageDraw; from cpu import CPU; from kit.puppet import Puppet; Image.MAX_IMAGE_PIXELS=None
O='assets/cut/s06/'; SP='out/frames/s06_'
g=Image.open('research/raw/book/gold_worn_luke.jpg').convert('RGB'); w=g.crop((120,2700,780,3480)); w=np.asarray(w).astype(np.float32); w=np.clip((w-w.mean((0,1)))*1.1+np.array([206,156,58]),0,255)
def pic(face,seed,name,**k):
    S=CPU(1.); S.begin(0); b=Image.fromarray(w.astype(np.uint8)); S.sprite(b,0,0,w=800); 
    n=np.zeros((900,800,4),np.uint8); I=Image.fromarray(n); d=ImageDraw.Draw(I); c=(364,338)
    for r,col,wd in((236,(120,44,20,255),7),(226,(244,206,112,255),12),(210,(120,44,20,255),4)): d.ellipse((c[0]-r,c[1]-r,c[0]+r,c[1]+r),outline=col,width=wd)
    for i in range(48): a=i/48*2*np.pi; d.line((c[0]+168*np.cos(a),c[1]+168*np.sin(a),c[0]+202*np.cos(a),c[1]+202*np.sin(a)),fill=(150,72,22,160),width=4)
    S.sprite(I,0,0,w=800); P=Puppet(S,'assets/cut/fool/motley'); k.get('nose',lambda S,P:0)(S,P); P.draw(-20,1762,2150,pose=dict(armR=-6,armL=8),face=face,swap={'eyes':k.get('eyes','gold')},show=('crown','robe'),jitter=0,shadow=.4,shadow_blur=14); f=S.finish()
    x0,y0=960-330,540-425; f=f[y0:y0+850,x0:x0+660]; f=cv2.resize(f,(528,680),interpolation=cv2.INTER_AREA).astype(np.float32)
    H,W=f.shape[:2]; yy,xx=np.mgrid[:H,:W]; e=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy)); nz=cv2.GaussianBlur(np.random.RandomState(seed).normal(0,1,(H,W)).astype(np.float32),(0,0),1.6)*9
    def band(a,b,c): m=np.clip(e-a+.5,0,1)*np.clip(b-e+.5,0,1); return m[...,None],np.array(c,np.float32)+nz[...,None]*2
    for a,b,c in((0,40,(188,138,46)),(0,5,(46,22,12)),(13,16,(120,72,22)),(20,31,(190,54,32)),(31,34,(70,28,14)),(38,42,(46,24,14))): m,c=band(a,b,c); f=f*(1-m)+c*m
    hi=np.clip(1-np.abs(e-9)/3,0,1)*((xx+yy)<(H+W)/2); f+=hi[...,None]*38; f=np.dstack([f.clip(0,255),np.full((H,W),255)]).astype(np.uint8)
    if not name: return f
    Image.fromarray(f).save(O+name+'.png'); print(name)
if __name__=='__main__':
    pic('power',1,'port0'); pic('smug',2,'port1'); pic('power',1,'portl',eyes='left'); pic('power',1,'portr',eyes='right')
    W=Image.new('RGB',(1600,690)); [W.paste(Image.open(O+f'port{(0,"l","r")[i]}.png').convert('RGB'),(i*533,0)) for i in range(3)]; W.save(SP+'port.jpg',quality=90)
