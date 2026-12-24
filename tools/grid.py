"""python tools/grid.py img x0,y0,x1,y1 out.jpg [step] : crop with a coordinate grid in source pixels"""
import sys
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
i=Image.open(sys.argv[1]); i=i.convert('RGBA') if i.mode=='RGBA' else i.convert('RGB'); x0,y0,x1,y1=[int(v) for v in sys.argv[2].split(',')]; c=i.crop((x0,y0,x1,y1)); 
if c.mode=='RGBA': b=Image.new('RGB',c.size,(120,128,136)); b.paste(c,(0,0),c); c=b
s=min(3.,1500/max(c.size)); c=c.resize((round(c.size[0]*s),round(c.size[1]*s)),Image.LANCZOS); d=ImageDraw.Draw(c); st=int(sys.argv[4]) if len(sys.argv)>4 else 50
for x in range((x0//st+1)*st,x1,st): X=(x-x0)*s; d.line([(X,0),(X,c.size[1])],fill=(0,200,80) if x%(st*2) else (255,0,200),width=1); d.text((X+2,2),str(x),fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0))
for y in range((y0//st+1)*st,y1,st): Y=(y-y0)*s; d.line([(0,Y),(c.size[0],Y)],fill=(0,200,80) if y%(st*2) else (255,0,200),width=1); d.text((2,Y+2),str(y),fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0))
c.save(sys.argv[3],quality=88)
