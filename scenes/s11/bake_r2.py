"""critic round 1: the two plaques with hooked strokes on the yellow castle painted out (town.png, pcity.png; the eyes sit there now); the devil's portrait of the lady without crown, ring and rays, in her own striped head-dress. Starts from the pictures kept in out/versions/s11_r1/assets."""
import os,sys; sys.path[:0]=['.','scenes/s11']; import numpy as np,cv2; from PIL import Image; cv2.setNumThreads(4)
SRC='out/versions/s11_r1/assets/'
def wall(n,dst,discs,r,sy):
    a=np.asarray(Image.open(SRC+n).convert('RGBA')).copy(); m=np.zeros(a.shape[:2],np.uint8); [cv2.circle(m,(int(x),int(y)),int(r),255,-1) for x,y in discs]
    c=cv2.inpaint(a[...,:3].copy(),m,5,cv2.INPAINT_TELEA).astype(np.float32); g=lambda q,s:cv2.GaussianBlur(q,(0,0),s); y,x=int(discs[0][1])+5,int(discs[0][0]+discs[1][0])//2; ref=np.median(a[y-34:y+34,x-6:x+6,:3].reshape(-1,3),0); r_=np.random.RandomState(3); t=(g(r_.normal(0,1,m.shape).astype(np.float32),1.1)*16+g(r_.normal(0,1,m.shape).astype(np.float32),5)*22)[...,None]     # the colour of the bare wall between the two, with a paper grain
    k=g((m>0).astype(np.float32),1.8)[...,None]; a[...,:3]=np.clip(a[...,:3]*(1-k)+(c*.15+ref*.85+t)*k,0,255); Image.fromarray(a).save(dst+n,compress_level=3)
wall('pcity.png','assets/cut/s11/',[(237,249),(331,249)],39,0)
wall('town.png','assets/plates/s11/',[(835,769),(921,770)],35,0)
s=open('scenes/s11/bake.py',encoding='utf-8').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:50]); s=s.replace(a,b)
rep("g*=np.where(np.abs(R-iw*.47)<4,.35,1)[...,None]; g*=np.where((R>iw*.49)&(np.abs(np.sin(th*22))<.10),.55,1)[...,None]","g=GROUND(g,xx,yy)")
rep("mx,my=int(iw*.5-c2.width/2)+int((1690","TURBAN(bg); mx,my=int(iw*.5-c2.width/2)+int((1690")
def GROUND(g,xx,yy):
    """a plain painted cloth: dull green, a net of thin lozenges with a dot in each"""
    v=g.mean(-1,keepdims=True)/g.mean(); b=v*np.array([58,88,74.]); u,w=(xx+yy)/62.,(xx-yy)/62.; d=np.minimum(np.abs(u-np.round(u)),np.abs(w-np.round(w)))*62; b=np.where((d<2.2)[...,None],v*np.array([150,122,56.]),b); q=np.hypot(u-np.floor(u)-.5,w-np.floor(w)-.5)*62; return np.where((q<4.5)[...,None],v*np.array([176,140,62.]),b)
def TURBAN(bg):
    h=Image.open('assets/cut/cast/painter_rig/head.png').convert('RGBA'); K=3; m=Image.new('L',(h.width*K,h.height*K),0); from PIL import ImageDraw,ImageFilter
    P=[(268,108),(292,72),(345,40),(385,24),(416,10),(440,28),(478,44),(504,76),(514,112),(508,160),(498,206),(470,230),(440,230),(405,240),(376,262),(352,300),(336,336),(322,384),(306,404),(284,392),(262,416),(230,404),(200,372),(208,326),(226,268),(252,190),(262,140)]
    ImageDraw.Draw(m).polygon([(x*K,y*K) for x,y in P],fill=255); m=m.resize(h.size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6)); a=np.asarray(h).copy(); a[...,3]=np.minimum(a[...,3],np.asarray(m)); q=Image.fromarray(a).crop((195,5,520,420)).transpose(Image.FLIP_LEFT_RIGHT); globals()['Q_']=q
    q=q.resize((int(q.width*TK[0]),int(q.height*TK[1])),Image.LANCZOS).rotate(TK[2],expand=True,resample=Image.BICUBIC); y=TK[4]; bg.alpha_composite(q.crop((0,max(0,-y),q.width,q.height)),(TK[3],max(0,y)))
TK=(1.20,.98,24,72,-34)
ns={'__name__':'bk','__file__':'scenes/s11/bake.py','GROUND':GROUND,'TURBAN':TURBAN}; exec(compile(s,'scenes/s11/bake.py','exec'),ns); ns['easel']()
