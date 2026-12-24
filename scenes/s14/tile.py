"""python scenes/s14/tile.py out.jpg cols width a.png b.png ..  : stills side by side"""
import sys; from PIL import Image
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); F=sys.argv[4:]; h=w*9//16; im=Image.new('RGB',(c*w,-(-len(F)//c)*h))
for i,f in enumerate(F): im.paste(Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS),(i%c*w,i//c*h))
im.save(o,quality=90)
