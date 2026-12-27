"""python scenes/s29/mont.py out.jpg cols w t1,t2,... : stills of out/frames/s29_*.png side by side"""
import sys,os; from PIL import Image,ImageDraw
o,c,w,T=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),[float(v) for v in sys.argv[4].split(',')]; h=w*9//16; r=(len(T)+c-1)//c; W=Image.new('RGB',(c*(w+4),r*(h+4)))
for i,t in enumerate(T):
    f=f'out/frames/s29_{t:.2f}.png'
    if os.path.exists(f): im=Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS); ImageDraw.Draw(im).text((6,4),f'{t:.2f}',fill='white'); W.paste(im,(i%c*(w+4),i//c*(h+4)))
W.save(o,quality=90)
