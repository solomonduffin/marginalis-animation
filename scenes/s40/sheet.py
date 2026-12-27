"""python scenes/s40/sheet.py PREFIX OUT.jpg cols width : the small pictures of r40.py look, side by side"""
import sys,glob; from PIL import Image,ImageDraw
L=sorted(glob.glob(sys.argv[1]+'_[0-9][0-9].png')); c,w=int(sys.argv[3]),int(sys.argv[4]); h=w*9//16; W=Image.new('RGB',(c*w,-(-len(L)//c)*h))
for i,f in enumerate(L): a=Image.open(f).convert('RGB').resize((w,h)); ImageDraw.Draw(a).text((5,5),str(i),fill=(255,255,0)); W.paste(a,(i%c*w,i//c*h))
W.save(sys.argv[2],quality=90)
