"""Three small things for the painter's close-up, all from art that is already in this scene:
ownflower.png  the one thing she painted for herself: a small crooked poppy (head, stem and leaf of the flower shot)
brush.png      her brush (wood of her own easel, a ferrule from the gold ground, a tip loaded with paint)
dab1/dab2.png  two strokes of the portrait's own gold ground, with bristle marks, to paint it out"""
import math,numpy as np,cv2; from PIL import Image,ImageDraw,ImageFilter
C='assets/cut/s06/'; rs=np.random.RandomState(8)
L=lambda f:Image.open(C+f).convert('RGBA')
# ---- the flower, 420 x 640
W,H=560,640; im=Image.new('RGBA',(W*2,H*2)); st=np.array(L('poppy_stem.png')).astype(float); print('stem',st.shape)
g=st[st[...,3]>200][:,:3]; dark,mid,lite=np.percentile(g,12,0),np.percentile(g,50,0),np.percentile(g,88,0)
s=np.linspace(0,1,60); th=1.05*np.sin(5.6*s**.9)+.25; xs=170+np.concatenate([[0],np.cumsum(np.sin(th[1:]))])*7.2; ys=620-np.concatenate([[0],np.cumsum(np.cos(th[1:]))])*7.2
d=ImageDraw.Draw(im); pt=list(zip(xs*2,ys*2)); q=lambda c,k=1:tuple(int(min(255,v*k)) for v in c)+(255,)
for w,c,o in((30,q(dark,.55),0),(22,q(mid),0),(8,q(lite,1.05),-4)): d.line([(a+o,b) for a,b in pt],fill=c,width=w,joint='curve')
im=im.resize((W,H),Image.LANCZOS)
lf=L('leaf2.png'); lf=lf.resize((int(lf.width*.42),int(lf.height*.42)),Image.LANCZOS).rotate(18,expand=True,resample=Image.BICUBIC); i=20; im.alpha_composite(lf,(int(xs[i])-4,max(0,int(ys[i]-lf.height+18))))
hd=L('poppy_head2.png'); k=250/hd.width; hd=hd.resize((250,int(hd.height*k)),Image.LANCZOS).rotate(-14,expand=True,resample=Image.BICUBIC); im.alpha_composite(hd,(int(np.clip(xs[-1]-hd.width/2,0,W-hd.width)),max(0,int(ys[-1]-hd.height*.62))))
im.crop(im.getbbox()).save(C+'ownflower.png'); print('flower',im.getbbox())
# ---- the brush, tip at the right end, 700 x 46
ea=np.array(L('easel.png')); n_=cv2.GaussianBlur(rs.randn(46,700).astype(np.float32),(61,1),0)*5; wood=np.array([112,64,34.])*(1+.22*n_[...,None])
X=np.arange(700)/699.; Y=np.arange(46)[:,None]-22.5; half=np.interp(X,[0,.03,.25,.62,.72,.80,.86,.93,1.],[1.5,3.5,6,9,8,8,10,7.5,.6]); a=np.clip(half-np.abs(Y)+.5,0,1); o=wood.astype(float)*1.25
gold=np.array(L('port0.png'))[60:106,470:500,:3].astype(float); fer=(X>.72)&(X<.82); o[:,fer]=cv2.resize(gold,(int(fer.sum()),46))*np.array([.95,.95,.9]); o[:,X>=.82]=np.array([92,58,34.])
paint=X>.89; n=rs.uniform(.75,1.2,(46,1)); base_=o
for fn,col in(('brush',(196,44,26.)),('brush2',(226,170,52.))):      # red for the poppy, gold to paint it out
    o=base_.copy(); o[:,paint]=np.array(col); o[:,X>=.82]*=n[:,None]; o*=np.clip(1.12-.34*(Y[...,None]/np.maximum(half,1)[None,:,None]+.2),.5,1.25); edge=np.clip((np.abs(Y)-half+2.2)/2.,0,1)[...,None]; o=o*(1-.7*edge)
    Image.fromarray(np.dstack([np.clip(o,0,255),a*255]).astype(np.uint8)).save(C+fn+'.png')
# ---- the strokes: the portrait's own gold ground, laid on by hand; the first one drags the red of the poppy along, under the second you can still guess it
P=np.array(L('port0.png'))[...,:3].astype(np.float32); g0=P[62:110,446:478]; g0=np.concatenate([np.concatenate([g0,g0[:,::-1]],1)]*1,0); g0=np.concatenate([g0,g0[::-1]],0); src=cv2.resize(g0,(520,520),interpolation=cv2.INTER_CUBIC)[:340]; tone=src.reshape(-1,3).mean(0); print('gold',tone)
for nme,seed,smear in(('dab1',1,.8),('dab2',2,.20)):
    r=np.random.RandomState(seed); w,h=520,340; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); arc=yy-14*np.sin(xx/w*3.1)*(1 if seed==1 else -.8)
    br=cv2.GaussianBlur(r.randn(h*2,1).astype(np.float32),(1,11),0)*2.2; b=br[np.clip(arc+h*.3,0,h*2-1).astype(int),0]
    y0=(arc-14)/(h-34); n=4; k=np.clip((y0*n).astype(int),0,n-1); off=np.array([[0,30],[34,4],[-8,40],[22,12]])[k]; a=np.clip((xx-40-off[...,0]+b*18)/14,0,1)*np.clip((w-52-off[...,1]-xx+b*34)/26,0,1)*np.clip((y0+.02)*22,0,1)*np.clip((1.02-y0)*22,0,1)
    base=src*.97*(1+.045*b[...,None]); wide=cv2.GaussianBlur(r.randn(h*2,1).astype(np.float32),(1,71),0)*7; wb=wide[np.clip(arc+h*.3,0,h*2-1).astype(int),0]; m=smear*np.clip(.50+.34*wb+.10*b,0,1)*np.clip(1.15-np.abs(xx-w*.42)/w*1.5,0,1)      # the red is dragged along in broad, uneven bands
    
    if seed==2: m=smear*np.exp(-((xx-250)/105)**2-((yy-120)/72)**2)*(1+.4*b)*1.6      # the ghost of the poppy
    m=np.clip(m,0,.8)[...,None]; base=base*(1-m)+np.array([186,58,32.])*m; f_=(y0*n)%1; base*=(1-.12*np.exp(-(f_/.05)**2)+.06*np.exp(-((f_-.12)/.07)**2))[...,None]
    o=np.dstack([np.clip(base,0,255),np.clip(a,0,1)*255]).astype(np.uint8); o=cv2.GaussianBlur(o,(0,0),.7); Image.fromarray(o).save(C+nme+'.png')
