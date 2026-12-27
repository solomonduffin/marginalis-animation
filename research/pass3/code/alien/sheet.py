import sys,glob,os
from PIL import Image,ImageDraw
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=[f for a in sys.argv[4:] for f in sorted(glob.glob(a))]
h=int(w*.72); rows=-(-len(fs)//cols); S=Image.new('RGB',(cols*w,rows*h),(30,30,30)); d=ImageDraw.Draw(S)
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB'); im.thumbnail((w-6,h-18)); x,y=i%cols*w,i//cols*h; S.paste(im,(x+3,y+3)); d.text((x+4,y+h-14),os.path.basename(f)[:46],fill=(255,220,120))
S.save(out,quality=88)
