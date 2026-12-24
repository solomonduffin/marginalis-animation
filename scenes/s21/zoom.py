"""python scenes/s21/zoom.py img out s x0,y0,x1,y1 [step]   crop enlarged with a grid in P pixels"""
import sys,numpy as np
from PIL import Image,ImageDraw
f,o,s,b=sys.argv[1:5]; s=float(s); x0,y0,x1,y1=[int(v) for v in b.split(',')]; st=int(sys.argv[5]) if len(sys.argv)>5 else 50
a=Image.open(f).convert('RGBA'); g=Image.new('RGBA',a.size,(255,0,255,255)); g.alpha_composite(a); a=g.convert('RGB').crop((x0,y0,x1,y1)).resize((int((x1-x0)*s),int((y1-y0)*s)),Image.BICUBIC); d=ImageDraw.Draw(a)
for x in range((x0//st+1)*st,x1,st): d.line([((x-x0)*s,0),((x-x0)*s,8)],fill='red'); d.text(((x-x0)*s+2,0),str(x),fill='yellow')
for y in range((y0//st+1)*st,y1,st): d.line([(0,(y-y0)*s),(8,(y-y0)*s)],fill='red'); d.text((2,(y-y0)*s),str(y),fill='yellow')
a.save(o)
