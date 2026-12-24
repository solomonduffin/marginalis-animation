"""The poppy: Book of Flower Studies, about 1510-15, Metropolitan Museum (CC0). Head, foot with leaves, a straight piece of stem, one petal."""
import cv2, numpy as np; cv2.setNumThreads(4)
from PIL import Image, ImageDraw, ImageFilter; Image.MAX_IMAGE_PIXELS=None
O='assets/cut/s06/'; SP='C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s06/'
im=np.asarray(Image.open('research/raw/book/openbook_flowers_poppy.jpg').convert('RGB')).copy(); X=lambda x:int(1900+x*2); Y=lambda y:int(150+y*2)
def key(b,kind):
    a=im[Y(b[1]):Y(b[3]),X(b[0]):X(b[2])].copy(); h=cv2.cvtColor(a,cv2.COLOR_RGB2HSV).astype(int); L=cv2.cvtColor(a,cv2.COLOR_RGB2LAB).astype(int)
    red=(L[...,1]>158); gr=(L[...,1]<124)&(h[...,1]>42); dk=(h[...,2]<120)&(h[...,1]>60); return a,(red|dk|gr) if kind=='head' else (gr|(dk&(L[...,1]<136)))
def clean(m,close=5,mn=400,holes=600):
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(close,close))); n,l,s,_=cv2.connectedComponentsWithStats(m); m=np.isin(l,[i for i in range(1,n) if s[i,4]>=mn]).astype(np.uint8); q=1-m; n,l,s,_=cv2.connectedComponentsWithStats(q)
    for i in range(1,n):
        if s[i,4]<holes: q[l==i]=0
    return 1-q
def save(a,m,name,con=1.1):
    e=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.1); al=np.clip((e-.45)/.35,0,1); c=np.clip((a.astype(np.float32)-110)*con+116,0,255); ed=np.clip(1-(cv2.distanceTransform(m,cv2.DIST_L2,5)-1)/3,0,1)[...,None]*.5; c=c*(1-ed)+np.array([52,34,22])*ed; o=np.dstack([c,al*255]).clip(0,255).astype(np.uint8); I=Image.fromarray(o); I=I.crop(I.getbbox()); I.save(O+name+'.png'); print(name,I.size); return I
b=(255,208,418,392); a,m=key(b,'head'); g=Image.new('L',(m.shape[1],m.shape[0]),0); ImageDraw.Draw(g).polygon([((x-b[0])*2,(y-b[1])*2) for x,y in [(258,268),(274,248),(300,236),(302,220),(322,211),(352,212),(376,222),(392,246),(396,258),(408,262),(415,278),(416,312),(410,334),(390,350),(384,368),(362,384),(326,388),(292,380),(270,362),(268,340),(258,312)]],fill=1); m=clean(m&(np.asarray(g)>0),9,3000,9000); H=save(a,m,'poppy_head')
b=(140,640,668,978); a,m=key(b,'leaf'); g=Image.new('L',(m.shape[1],m.shape[0]),0); D=ImageDraw.Draw(g); D.polygon([((x-b[0])*2,(y-b[1])*2) for x,y in [(140,640),(196,646),(215,690),(330,690),(352,745),(368,862),(384,806),(396,806),(412,862),(440,800),(455,778),(470,790),(520,762),(560,770),(620,745),(668,745),(668,978),(140,978)]],fill=1); m=clean(cv2.morphologyEx((m&(np.asarray(g)>0)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7),np.uint8))>0,5,2500,500)
bt=(200,618,332,738); L=save(a,m,'poppy_foot')
# stem: rows of the seed pod's stem, laid straight
cx=np.interp(np.arange(196,470),[196,250,310,380,470],[399,406.5,411.5,414,416.5]); S=np.zeros((548,30,4),np.float32)
for i in range(548):
    y=196+i/2; x=np.interp(y,np.arange(196,470),cx); xs=np.linspace(1900+x*2-15,1900+x*2+15,30).astype(np.float32); S[i,:,:3]=cv2.remap(im,xs[None],np.full((1,30),150+y*2,np.float32),cv2.INTER_LINEAR)[0]
g=S[...,:3]; G=np.median(g[:,11:19].reshape(-1,3),axis=0); prof=np.clip(1-np.abs(np.linspace(-1.5,1.5,30)),0,1); u=np.linspace(-1.5,1.5,30); al=np.clip((1-np.abs(u))/.16,0,1); body=G[None,None]*(1.12-.42*np.clip(u+.1,-1,1)**1)[None,:,None]; n=cv2.resize(np.random.RandomState(3).rand(90,5).astype(np.float32),(30,548))[...,None]; body=body*(.86+.28*n); ink=np.clip((np.abs(u)-.68)/.2,0,1)[None,:,None]*.75; body=body*(1-ink)+np.array([30,48,22])*ink
S=np.dstack([body,np.broadcast_to(al[None]*255,(548,30))]).clip(0,255).astype(np.uint8); Image.fromarray(S).save(O+'poppy_stem.png')
b=(440,300,516,352); a,m=key(b,'leaf'); m=clean(m,5,600,300); save(a,m,'poppy_leaf')
b=(318,341,392,392); a,m=key(b,'head'); g=Image.new('L',(m.shape[1],m.shape[0]),0); ImageDraw.Draw(g).ellipse((8,-30,140,92),fill=1); m=clean(m&(np.asarray(g)>0),7,900,3000); save(a,m,'petal')
W=Image.new('RGB',(1500,900),(120,140,150)); x=0
for f in('poppy_head','poppy_foot','poppy_leaf','petal','poppy_stem'): i=Image.open(O+f+'.png'); i=i.convert('RGBA'); W.paste(i,(x%1450,0 if x<1450 else 700),i); x+=i.width+10 if f!='poppy_foot' else 0; x=x if f!='poppy_foot' else x+i.width-100
W.save(SP+'pop.jpg',quality=90)
