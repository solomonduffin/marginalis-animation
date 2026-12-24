"""round 3: banner without the crescent, the near tower with cut stones and hatching, no pale line on the citizens' feet"""
import sys,glob,math; sys.path[:0]=['.','scenes/s08']; import cv2,numpy as np,skia; from PIL import Image; from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(4); C='assets/cut/s08/'; ld=lambda p:np.asarray(Image.open(p).convert('RGBA')).copy()
a=ld(C+'banner.png'); h,w=a.shape[:2]; y,x=np.mgrid[0:h,0:w]; r=np.hypot(x-w/2,y-330*.45); b=np.maximum(a,a[:,::-1]); m=(r>68)[...,None]; a[...,:3]=np.where(m,b[...,:3],a[...,:3]); f=(y>214)&(x>12)&(x<w-12); L=a[...,:3].max(-1); a[...,:3]=np.where((f&(L<34))[...,None],np.clip(a[...,:3].astype(int)+np.array([26,9,8]),0,255),a[...,:3]).astype(np.uint8); Image.fromarray(a).save(C+'banner2.png')
t=ld(C+'dtower.png'); h,w=t.shape[:2]; k=2; t=cv2.resize(t,(w*k,h*k),interpolation=cv2.INTER_CUBIC); q=t[...,:3].astype(np.float32); q=np.clip(q+1.1*(q-cv2.GaussianBlur(q,(0,0),3.5)),0,255); t[...,:3]=q; buf=np.zeros(t.shape,np.uint8); s=skia.Surface(buf,colorType=skia.kRGBA_8888_ColorType); c=s.getCanvas(); c.scale(k,k); g=np.random.default_rng(5); P=lambda al,wd:skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.05,.018,.016,al),Style=skia.Paint.kStroke_Style,StrokeWidth=wd,StrokeCap=skia.Paint.kRound_Cap)
al=ld(C+'dtower.png')[...,3]>128; X0,X1=[int(v) for v in (np.where(al[900])[0].min(),np.where(al[900])[0].max())]; cx,rw=(X0+X1)/2,(X1-X0)/2; row=0
for y0 in np.arange(452,1530,34.):
    p=skia.Path(); 
    for i in range(41): u=-1+i/20; X=cx+rw*u; Y=y0+15*math.sqrt(max(0,1-u*u))+g.normal(0,.6); (p.moveTo if i==0 else p.lineTo)(X,Y)
    c.drawPath(p,P(.85,2.0)); row+=1
    for j in range(9):      # upright joints, closer together towards the sides
        v=-math.pi/2+math.pi*(j+.5*(row%2)+.15)/9; u=math.sin(v); X=cx+rw*u; Y=y0+15*math.cos(v); c.drawLine(X,Y,X+g.normal(0,1),Y+33,P(.75,1.7))
    for i in range(46):    # hatching on the side away from the light
        u=.30+.68*g.random()**.7; X=cx+rw*u; Y=y0+15*math.sqrt(1-u*u)+4+26*g.random(); c.drawLine(X,Y,X+7+5*g.random(),Y+5,P(.55,1.25))
    for i in range(9): u=-.95+.18*g.random(); X=cx+rw*u; Y=y0+6+24*g.random(); c.drawLine(X,Y,X+6,Y+4,P(.5,1.2))
s.flushAndSubmit(); B=buf.astype(np.float32); A=B[...,3:]/255; t[...,:3]=np.clip(t[...,:3]*(1-A)+B[...,:3],0,255); Image.fromarray(t).save(C+'dtower2.png',compress_level=2)
def feet(p):
    a=ld(p); h=a.shape[0]; al=(a[...,3]>120).astype(np.uint8); al=cv2.copyMakeBorder(al,1,1,1,1,cv2.BORDER_CONSTANT); d=cv2.distanceTransform(al,cv2.DIST_L2,5)[1:-1,1:-1]; c=a[...,:3].astype(np.int32); mx,mn=c.max(-1),c.min(-1); m=((mn>105)&(mx-mn<92)&(d<15)&(np.arange(h)[:,None]>h*.70)).astype(np.float32); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)),(0,0),.9)[...,None]*.92; a[...,:3]=np.clip(c*(1-m)+np.array([62,36,26])*m,0,255); Image.fromarray(a).save(p,compress_level=1)
fs=glob.glob(C+'bk/vil_redhood_*.png')+glob.glob(C+'bk/trm_red_*.png')
with ThreadPoolExecutor(4) as ex: list(ex.map(feet,fs))
print('ok',len(fs))
