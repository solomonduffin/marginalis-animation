"""python scenes/s15/sheet.py out.jpg cols w t,t,..   stills of out/frames side by side"""
import sys
from PIL import Image,ImageDraw
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); T=[float(x) for x in sys.argv[4].split(',')]; h=w*9//16; Z=Image.new('RGB',(c*(w+4),-(-len(T)//c)*(h+4)))
for i,t in enumerate(T): im=Image.open(f'out/frames/s15_{t:.2f}.png').convert('RGB').resize((w,h),Image.LANCZOS); ImageDraw.Draw(im).text((8,6),f'{t:.2f}',fill='white'); Z.paste(im,((i%c)*(w+4),(i//c)*(h+4)))
Z.save(o,quality=90)
