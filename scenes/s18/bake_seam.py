"""s18: the open seam on the breast of his blue jacket (finishing round of version 3): torn paper with light edges, light lining, two broken pale stitches; nothing dark, nothing wet.
 -> assets/cut/s18/seam_open.png (10 px a unit, for the seated Fool, near view) and torso_seam.png (the shared torso with the same seam in it, for the standing Fool)
 python scenes/s18/bake_seam.py   (2 s, no graphics card)"""
import os,numpy as np,cv2,skia
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
W,H=560,1240; K=3.                    # K: pixels of this picture for one pixel of the torso
r=np.random.RandomState(5); n=27; y=np.linspace(-300,290,n); u=np.linspace(0,1,n); half=62*np.sin(np.pi*u)**.75
def nz(a,s): v=np.random.RandomState(s).uniform(-a,a,n); v[0]=v[-1]=0; return v
ax=14*np.sin(y*.006); L=ax-half+nz(6,1); Rr=ax+half+nz(6,2)
def path(l,rr,g=0): p=skia.Path(); p.moveTo(l[0],y[0]-g); [p.lineTo(a,b) for a,b in zip(l[1:-1],y[1:-1])]; p.lineTo(l[-1],y[-1]+g); [p.lineTo(a,b) for a,b in zip(rr[::-1][1:-1],y[::-1][1:-1])]; p.close(); return p
P=lambda c,al=255,**k:skia.Paint(AntiAlias=True,Color=skia.Color(*c,al),**k); st=lambda c,w,al=255,**k:P(c,al,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,**k)
s=skia.Surface(W,H); c=s.getCanvas(); c.clear(0); c.translate(W/2,H/2)
for a,b in((-420,-318),(312,590)):          # the seam that still holds: a fold, and small pale stitches across it
    q=skia.Path(); q.moveTo(14*np.sin(a*.006),a); [q.lineTo(14*np.sin(v*.006),v) for v in np.linspace(a,b,12)]; c.drawPath(q,st((20,62,92),7,150)); q.offset(5,0); c.drawPath(q,st((150,200,215),3,130))
    for v in np.arange(a+22,b-6,52): x=14*np.sin(v*.006); c.drawLine(x-17,v-7,x+17,v+7,st((20,50,70),13,90)); c.drawLine(x-18,v-9,x+18,v+5,st((240,222,180),10))
o=.0; c.drawPath(path(L-24+nz(9,3),Rr+22+nz(9,4),14),P((12,40,60),95,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9)))          # a soft shadow round the lifted edge
c.drawPath(path(L-19+nz(8,3),Rr+18+nz(8,4),10),P((250,238,210)))          # the torn edge of the paper
c.drawPath(path(L-3+nz(3,7),Rr+3+nz(3,8)),P((214,186,140)))          # the lining
c.save(); c.clipPath(path(L-3+nz(3,7),Rr+3+nz(3,8)),True); q=path(L-26,L+17); c.drawPath(q,P((150,112,74),120,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9)))
for i in range(150): a,b=r.uniform(-80,80),r.uniform(-290,290); c.drawLine(a,b,a+r.uniform(-14,14),b+r.uniform(8,26),st([(236,214,172),(188,154,108)][i%2],2.2,150))
c.restore()
for i in range(1,n-1):          # fibres of the tear
    for x,d in((L[i]-18,-1),(Rr[i]+17,1)): c.drawLine(x,y[i],x+d*r.uniform(8,20),y[i]+r.uniform(-9,9),st((248,234,204),2.4,220))
for v,g in((-196,1),(176,-1)):          # two broken stitches: each half still sits in its side, its end is loose
    x=14*np.sin(v*.006)
    for d in(-1,1):
        q=skia.Path(); a=x+d*92; q.moveTo(a,v-10*d); q.quadTo(x+d*52,v-14*d,x+d*(30 if d>0 else 38),v+(30 if d*g>0 else -22)); c.save(); c.translate(3,6); c.drawPath(q,st((60,44,36),13,90)); c.restore(); c.drawPath(q,st((236,212,160),12)); c.drawPath(q,st((190,150,92),3,170)); c.drawCircle(a,v-10*d,8,P((70,74,80),200))
im=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType); al=im[...,3:].astype(float)
g=cv2.GaussianBlur(np.random.RandomState(9).normal(0,1,(H,W)).astype(np.float32),(0,0),1.6)*3.; q=im[...,:3]*(1+.05*g[...,None]); im=np.dstack([np.clip(q,0,255),al]).astype(np.uint8); Image.fromarray(im).save('assets/cut/s18/seam_open.png'); X=np.arange(W)[None]-W/2; lx=np.interp(np.arange(H)-H/2,y,L-1,left=-999,right=-999)[:,None]; q=im.copy(); q[...,3]=(q[...,3]*np.clip(lx-X,0,1)).astype(np.uint8); Image.fromarray(q).save('assets/cut/s18/seam_lip.png')          # the left lip alone
#
AT=(330,330); T=Image.open('assets/cut/fool/motley/torso.png').convert('RGBA'); a0=np.array(T)[...,3]; m=Image.fromarray(im).resize((round(W/K),round(H/K)),Image.LANCZOS); T.alpha_composite(m,(AT[0]-m.width//2,AT[1]-m.height//2)); t=np.array(T); t[...,3]=a0; Image.fromarray(t).save('assets/cut/s18/torso_seam.png')
b=Image.new('RGB',(1900,1240),(40,110,150)); b.paste(Image.fromarray(im),(0,0),Image.fromarray(im)); T=T.resize((1178,1240)); b.paste(T,(650,0),T); import sys; len(sys.argv)>1 and b.save(sys.argv[1])
