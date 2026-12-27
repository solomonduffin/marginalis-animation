"""version 3: what must be loose so that nobody freezes. The pole with a long shaft (it slides through his hands), the ferryman without it and cut at the hem,
the third man's head, the stork's upper half with the grass behind it. Needs assets/cut/_inputs/s21/P.png, no graphics card.   python scenes/s21/bake10.py"""
import os,sys,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib21 import *
rd=lambda n,d=C: (np.asarray(Image.open(d+n+'.png').convert('RGBA')).astype(np.float32),json.load(open(d+n+'.json')))
def canvas(n):
    a,j=rd(n); c=np.zeros((PH,PW,4),np.float32); y,x=j['y'],j['x']; h=min(a.shape[0],PH-y); w=min(a.shape[1],PW-x); c[y:y+h,x:x+w]=a[:h,:w]; return c[...,:3],c[...,3]/255
p=P()
# --- the pole: his own blade, then a shaft made of his own shaft, laid end to end
blade=poly([(2067,733),(2096,726),(2094,745),(2083,790),(2073,832),(2066,868),(2061,900),(2060,918),(2048,918),(2050,880),(2052,840),(2055,808),(2061,775)],.7)
rgb=p.copy(); m=blade.copy(); r=np.random.RandomState(4)
cxy=lambda y: 2054.-(y-918)*.098
src=[(y,(2049.6+(912-y)*.045)) for y in range(872,912)]; H0,H1=912,1216
for y in range(H0,min(H1,PH)):
    k=(y-H0)%78; k=k if k<39 else 77-k; sy,sx=src[39-k]; c=cxy(y); xs=np.arange(int(c)-9,int(c)+11); u=(xs-(c-6.2))/12.4; q=np.clip(sx+u*12.4,0,PW-2); i=q.astype(int); f=(q-i)[:,None]; rgb[y,xs]=p[sy,i]*(1-f)+p[sy,i+1]*f; m[y,xs]=np.maximum(m[y,xs]*(y<916),np.clip(6.4-abs(xs-c)+.5,0,1))
put('pole',rgb,m)
# --- the ferryman: without the pole; tunic and legs apart
rgb,a=canvas('boatman8'); yy,xx=np.mgrid[0:PH,0:PW]
cut=poly([(1990,700),(2104,700),(2104,880),(2072,917),(2030,917)])+poly([(2020,944),(2036,943),(2052,950),(2052,979),(2047,1006),(2046,1040),(2010,1040)]); a=a*(1-np.clip(cut,0,1))
hand=poly([(2029,990),(2035,983),(2050,981),(2054,1000),(2046,1006),(2033,1004)],.8); rgb=over(rgb,p,hand*(a<.5)); a=np.maximum(a,hand)
blue=((rgb[...,2]>rgb[...,0]+25)&(a>.3)&(yy>1070)).astype(np.float32); blue=cv2.GaussianBlur(cv2.morphologyEx(blue,cv2.MORPH_CLOSE,np.ones((9,9))),(0,0),.8)
legs=np.clip(blue*1.3,0,1)*a; lr=rgb.copy()
for k in range(1,34):       # the hose goes on under the hem
    y=1104-k; lr[y]=rgb[1106+k]; edge=((xx[y]>2045+k*.4)&(xx[y]<2134-k*.9)).astype(np.float32); fill=edge*(blue[1106+k]>.5); legs[y]=np.maximum(legs[y],fill)
legs=cv2.morphologyEx(legs,cv2.MORPH_OPEN,np.ones((9,9))); low=(yy>1088+(xx-2050)*.13)&(xx<2160); near=cv2.dilate(blue,np.ones((13,13)))>.3; out=(low&near&(rgb[...,0]<rgb[...,2]+48)).astype(np.float32)      # the dark line round the hose goes with the hose
legs=np.maximum(legs,a*out*(1-blue)); put('fer_legs',lr,legs); put('fer_top',rgb,a*(1-np.maximum(blue,cv2.GaussianBlur(out,(0,0),.6))))
# --- the third man's head
rgb,a=canvas('boat'); hd=poly([(1404,843),(1440,838),(1488,842),(1492,900),(1482,945),(1470,950),(1452,957),(1424,946),(1406,939)],0); hd=hd*a; put('third_head',p*0+rgb,np.clip(hd,0,1))
n=1-hd; n[:,:1420]=1; keep=a*n; col=rgb.copy()      # a strip of hair stays beside the post, or a slit opens when he nods
put('boat10',col,keep)
# --- the stork: body, neck and bill; the grass behind it
st=poly([(2545,772),(2551,769),(2558,775),(2573,775),(2574,783),(2563,786),(2559,800),(2563,826),(2562,848),(2550,858),(2528,868),(2504,876),(2500,868),(2508,848),(2522,834),(2541,820),(2543,798)],.6)
l=np.asarray(Image.open(L+'land.png').convert('RGBA')); q=p.copy(); q[778:785,2555:2566]=q[778:785,2555:2566]*.4+np.array([168,92,52.])*.6; put('stork',q,st)
g=l[740:920,2440:2680,:3].copy(); mk=(grow(st,3)[740:920,2440:2680]>.2).astype(np.uint8)*255; f=cv2.inpaint(g,mk,5,cv2.INPAINT_TELEA).astype(np.float32); d=l[740:920,2370:2610,:3].astype(np.float32); d-=cv2.GaussianBlur(d,(0,0),4); f+=np.clip(d,-26,26)*.9
z=np.zeros((PH,PW,3),np.float32); z[740:920,2440:2680]=f; put('stork_bg',z,cv2.GaussianBlur(grow(st,2),(0,0),1.))
im=Image.new('RGB',(1500,900),(150,170,190)); x=5
for n in('pole','fer_top','fer_legs','third_head','stork','stork_bg'):
    b=Image.open(C+n+'.png'); k=1.7; b=b.resize((int(b.width*k),int(b.height*k))); im.paste(b,(x,5),b); x+=b.width+14
im.save(F+'v3/cuts.png')
# --- the shadow of a cloud: soft, uneven, dark green-blue; it wanders over the far meadow
Yg,Xg=np.mgrid[0:120,0:480].astype(np.float32); d=np.zeros((120,480),np.float32)
for x,y,w,h in((150,62,120,34),(250,54,130,38),(345,66,110,30),(90,70,70,20),(410,72,60,18)): d=np.maximum(d,np.exp(-(((Xg-x)/w)**2+((Yg-y)/h)**2)**2*1.1))
d=cv2.GaussianBlur(d,(0,0),7); Image.fromarray(np.dstack([np.full((120,480,3),(30,52,66),np.uint8),(np.clip(d,0,1)*255).astype(np.uint8)])).save(C+'cloud.png'); json.dump(dict(x=0,y=0,w=480,h=120),open(C+'cloud.json','w'))
