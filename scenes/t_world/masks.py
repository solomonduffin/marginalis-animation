"""look at automatic masks: python masks.py out.jpg name:src:x0,y0,x1,y1 ..."""
import sys; from lib import *
from PIL import ImageDraw
o=sys.argv[1]; ims=[]
for a in sys.argv[2:]:
    n,p,b=a.split(':'); b=[int(v) for v in b.split(',')]; k=900/max(b[2]-b[0],b[3]-b[1]); w=W('m_'+n,'research/raw/'+p,b,k,pad=20).cut(rim=0); g=np.full((w.h,w.w,3),(120,128,200),np.float32); im=Image.fromarray((w.rgb*w.A[...,None]+(g*.75+w.rgb*.25)*(1-w.A[...,None])).astype(np.uint8)); d=ImageDraw.Draw(im); st=100 if max(b[2]-b[0],b[3]-b[1])<1500 else 200
    for x in range((b[0]//st+1)*st,b[2],st): X=(x-w.o[0])*k; d.line([(X,0),(X,w.h)],fill=(0,200,80),width=1); d.text((X+2,2),str(x),fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0))
    for y in range((b[1]//st+1)*st,b[3],st): Y=(y-w.o[1])*k; d.line([(0,Y),(w.w,Y)],fill=(0,200,80),width=1); d.text((2,Y+2),str(y),fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0))
    ims.append(im)
H=max(i.height for i in ims); rows=[[]]; x=0
for i in ims:
    if x+i.width>2000 and rows[-1]: rows.append([]); x=0
    rows[-1].append(i); x+=i.width+6
hs=[max(i.height for i in r)+6 for r in rows]; S=Image.new('RGB',(max(sum(i.width+6 for i in r) for r in rows),sum(hs))); y=0
for r,h in zip(rows,hs):
    x=0
    for i in r: S.paste(i,(x,y)); x+=i.width+6
    y+=h
S.save(o,quality=88); print(S.size)
