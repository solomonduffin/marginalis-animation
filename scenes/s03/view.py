"""look at a piece of a scan with a pixel grid: view.py scan x0 y0 x1 y1 gamma out [step] [maxw maxh]"""
import sys,numpy as np
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
n,x0,y0,x1,y1,g,o=sys.argv[1:8]; x0,y0,x1,y1=map(int,(x0,y0,x1,y1)); st=int(sys.argv[8]) if len(sys.argv)>8 else 200; mw=int(sys.argv[9]) if len(sys.argv)>9 else 1500; mh=int(sys.argv[10]) if len(sys.argv)>10 else 1500
im=Image.open(f'research/raw/{n}.jpg').convert('RGB').crop((x0,y0,x1,y1)); w,h=im.size; k=min(mw/w,mh/h,1.6); im=im.resize((int(w*k),int(h*k)),Image.LANCZOS); a=np.asarray(im,np.float32)/255; im=Image.fromarray((np.clip(a**float(g),0,1)*255).astype('uint8')); d=ImageDraw.Draw(im)
for x in range((x0//st+1)*st,x1,st): d.line([((x-x0)*k,0),((x-x0)*k,im.height)],fill=(255,60,60),width=1); d.text(((x-x0)*k+2,2),str(x),fill=(255,255,0))
for y in range((y0//st+1)*st,y1,st): d.line([(0,(y-y0)*k),(im.width,(y-y0)*k)],fill=(255,60,60),width=1); d.text((2,(y-y0)*k+2),str(y),fill=(255,255,0))
im.save(o,quality=88); print(o,im.size,k)
