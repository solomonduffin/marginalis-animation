import sys,glob,os,json
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
def sheet(files,out,c=8,w=236,h=220):
    r=(len(files)+c-1)//c; im=Image.new('RGB',(c*w,r*(h+14)),'#777'); d=ImageDraw.Draw(im)
    for i,f in enumerate(files):
        try: a=Image.open(f).convert('RGBA')
        except Exception as e: continue
        s=a.size; a.thumbnail((w-6,h-4)); x,y=i%c*w,i//c*(h+14); im.paste(a,(x+3,y+13),a); d.text((x+3,y+1),'/'.join(f.replace('\\','/').split('/')[-2:])[-34:]+' %d'%s[1],fill='#fff')
    im.save(out,quality=88); print(out,im.size)
F=[]
for l in sys.argv[2:]: F+=sorted(glob.glob(l))
sheet(F,sys.argv[1])
