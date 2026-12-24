"""Critique 1, round 2: the king's head with a whole neck instead of the hard blue block under his chin (head_c.png), and the second piece of the town behind him without its two towers, so that no spire stands there twice (h_middle_d.png).
Sources: assets/cut/fool/motley/head.png, h_middle_c.png (bake_c1.py)."""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, os; os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
C='assets/cut/s11/'
h=Image.open('assets/cut/fool/motley/head.png').convert('RGBA'); a=np.array(h).astype(float); k=1467/600.
pt=lambda L:[(x*k,y*k) for x,y in L]
r,g,b=a[...,0],a[...,1],a[...,2]; yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]
blue=(b>r+6)&(yy>395*k)&(xx<215*k)
m=Image.fromarray((blue*255).astype('uint8')).filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.GaussianBlur(4)); M=np.asarray(m)/255.
src=np.array(h.crop((int(205*k),int(400*k),int(330*k),int(470*k))).convert('RGB')); T=np.zeros(a.shape[:2]+(3,)); th,tw=src.shape[:2]
for i in range(0,a.shape[0],th):
    for j in range(0,a.shape[1],tw):
        q=src[::-1] if (i//th)%2 else src; q=q[:,::-1] if (j//tw)%2 else q; hh=min(th,a.shape[0]-i); ww=min(tw,a.shape[1]-j); T[i:i+hh,j:j+ww]=q[:hh,:ww]
T=T*(.80+.20*np.clip((xx-100*k)/(110*k),0,1)[...,None]); a[...,:3]=a[...,:3]*(1-M[...,None])+T*M[...,None]
im=Image.fromarray(a.clip(0,255).astype('uint8'))
al=np.array(im)[...,3]; cut=Image.new('L',im.size,0); edge=[(112,436),(120,462),(121,495),(124,530),(134,600)]      # the front line of the neck, from the chin to the collar; what lies left of it goes
ImageDraw.Draw(cut).polygon(pt([(0,452),(60,446),(88,440)]+edge+[(0,600)]),fill=255); cut=cut.filter(ImageFilter.GaussianBlur(1.5)); A=np.array(im); A[...,3]=(al*(1-np.asarray(cut)/255.)).astype('uint8'); im=Image.fromarray(A)
ln=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(ln).line(pt([(100,434)]+edge[1:-1]),fill=(74,54,40,235),width=9,joint='curve'); im.alpha_composite(ln.filter(ImageFilter.GaussianBlur(1.2))); im.save(C+'head_c.png')
p=Image.open(C+'h_middle_c.png').convert('RGBA'); a=np.array(p); a[:628,745:1310,3]=0; a[:684,2098:2256,3]=0; p=Image.fromarray(a); d=ImageDraw.Draw(p); d.line([(742,629),(1312,633)],fill=(32,22,20,255),width=8); d.line([(2090,686),(2262,686)],fill=(32,22,20,255),width=7); p.save(C+'h_middle_d.png')
