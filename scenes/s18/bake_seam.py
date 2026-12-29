"""s18: the seam on the breast of his blue jacket (last order of 29 December): a row of stitches of thin red wool, a little open in the middle, light cloth lining and the small warm glow of the spark behind it; nothing dark, nothing torn, nothing wet.
 -> assets/cut/s18/seam_open.png (10 px a unit, for the seated Fool, near view) and torso_seam.png (the shared torso with the same seam in it, for the standing Fool)
 python scenes/s18/bake_seam.py [look.jpg]   (2 s, no graphics card)"""
import os,numpy as np,cv2,skia
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
W,H=560,1240; K=3.                    # K: pixels of this picture for one pixel of the torso
r=np.random.RandomState(5); n=27; y=np.linspace(-150,150,n); u=np.linspace(0,1,n); half=23*np.sin(np.pi*u)**.8
def nz(a,s): v=np.random.RandomState(s).uniform(-a,a,n); v[0]=v[-1]=0; return v
at=lambda v:14*np.sin(np.asarray(v)*.006)          # the line of the seam
ax=at(y); L=ax-half+nz(1,1); Rr=ax+half+nz(1,2)
def path(l,rr,g=0): p=skia.Path(); p.moveTo(l[0],y[0]-g); [p.lineTo(a,b) for a,b in zip(l[1:-1],y[1:-1])]; p.lineTo(l[-1],y[-1]+g); [p.lineTo(a,b) for a,b in zip(rr[::-1][1:-1],y[::-1][1:-1])]; p.close(); return p
P=lambda c,al=255,**k:skia.Paint(AntiAlias=True,Color=skia.Color(*c,al),**k); st=lambda c,w,al=255,**k:P(c,al,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,**k); blur=lambda v:skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,v)
s=skia.Surface(W,H); c=s.getCanvas(); c.clear(0); c.translate(W/2,H/2)
q=skia.Path(); q.moveTo(at(-430),-430); [q.lineTo(at(v),v) for v in np.linspace(-430,430,40)]; c.drawPath(q,st((14,48,74),9,150)); q.offset(7,0); c.drawPath(q,st((150,200,215),3,130))          # the seam: a fold all the way down
c.drawPath(path(L-13,Rr+13,8),P((12,40,60),95,MaskFilter=blur(8))); c.drawPath(path(L-7,Rr+7,6),P((120,178,196)))          # a soft shadow, and the hem of the blue cloth turned to the light: cut cloth, not torn skin
c.drawPath(path(L,Rr),P((240,224,188)))          # light cloth lining
c.save(); c.clipPath(path(L,Rr),True)
for v in range(-170,170,9): c.drawLine(-70,v,90,v+5,st((206,182,136),2.,170))
for v in range(-70,90,9): c.drawLine(v,-170,v+4,170,st((252,240,212),2.,150))
c.drawCircle(4,6,120,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((4,6),120,[skia.Color(255,214,120,215),skia.Color(255,196,96,120),skia.Color(255,190,90,0)],[0,.45,1.])))          # the spark of scene 16 went in here: it glows through the cloth
c.drawPath(path(L-26,L+7),P((120,90,60),90,MaskFilter=blur(6))); c.restore()
#          a row of stitches of the same thin red yarn: sound above and below, loose where the seam is open
YR=((78,18,18),(158,42,35),(204,92,68))
def sew(a,b,sag=0.,w=9.):
    a=np.array(a,float); b=np.array(b,float); m=(a+b)/2+[0,sag*2]; q=skia.Path(); q.moveTo(*a); q.quadTo(*m,*b); c.save(); c.translate(3,5); c.drawPath(q,st((10,34,50),w,110)); c.restore(); [c.drawCircle(*e,6,P((10,34,50),210)) for e in(a,b)]; c.drawPath(q,st(YR[0],w)); c.drawPath(q,st(YR[1],w-2.5)); k=int(np.hypot(*(b-a))/8)
    for i in range(k): t=(i+.5)/k; z=(1-t)**2*a+2*t*(1-t)*m+t*t*b; d=(b-a)/np.hypot(*(b-a)); nn=np.array([-d[1],d[0]]); c.drawLine(*(z-nn*w*.34-d*2.4),*(z+nn*w*.34+d*2.4),st(YR[2],2.2,220))
for v in(-404,-352,-300,-248,-196,196,248,300,352,404): x=at(v); sew((x-24,v-8),(x+26,v+6))
for v,g in((-112,7),(-46,15)): x=at(v); sew((x-46,v-10),(x+48,v+4),g)          # two that still hold on, slack; the third one has come out: its end hangs down (sew18.thread)
im=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType); al=im[...,3:].astype(float)
g=cv2.GaussianBlur(np.random.RandomState(9).normal(0,1,(H,W)).astype(np.float32),(0,0),1.6)*3.; q=im[...,:3]*(1+.04*g[...,None]); im=np.dstack([np.clip(q,0,255),al]).astype(np.uint8); Image.fromarray(im).save('assets/cut/s18/seam_open.png'); 
#
AT=(330,330); T=Image.open('assets/cut/fool/motley/torso.png').convert('RGBA'); a0=np.array(T)[...,3]; m=Image.fromarray(im).resize((round(W/K),round(H/K)),Image.LANCZOS); T.alpha_composite(m,(AT[0]-m.width//2,AT[1]-m.height//2)); t=np.array(T); t[...,3]=a0; Image.fromarray(t).save('assets/cut/s18/torso_seam.png')
b=Image.new('RGB',(1900,1240),(40,110,150)); b.paste(Image.fromarray(im),(0,0),Image.fromarray(im)); T=T.resize((1178,1240)); b.paste(T,(650,0),T); import sys; len(sys.argv)>1 and b.save(sys.argv[1])
