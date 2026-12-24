import sys,numpy as np
from PIL import Image,ImageDraw
T='assets/cut/_tmp/drol/'; out=sys.argv[1]; ims=[]
for n in sys.argv[2:]:
    c=np.asarray(Image.open(T+n+'_c.png').convert('RGB')).astype(float); a=np.asarray(Image.open(T+n+'_a.png')).astype(float)[...,None]/255; c=c*1.25; i=Image.fromarray(np.clip(c*a+(c*.35+np.array([60,60,140]))*(1-a),0,255).astype(np.uint8)); w,h=i.size; s=950/h; i=i.resize((int(w*s),950),Image.LANCZOS); d=ImageDraw.Draw(i)
    for x in range(0,w,100): d.line([(x*s,0),(x*s,950)],fill=(255,0,255) if x%500==0 else (0,210,90),width=1); d.text((x*s+1,0),str(x),fill=(255,255,0),stroke_width=1,stroke_fill=(0,0,0))
    for y in range(0,h,100): d.line([(0,y*s),(w*s,y*s)],fill=(255,0,255) if y%500==0 else (0,210,90),width=1); d.text((0,y*s),str(y),fill=(255,255,0),stroke_width=1,stroke_fill=(0,0,0))
    ims.append(i)
W=sum(i.size[0]+8 for i in ims); S=Image.new('RGB',(W,950)); x=0
for i in ims: S.paste(i,(x,0)); x+=i.size[0]+8
S.save(out,quality=90); print(S.size)
