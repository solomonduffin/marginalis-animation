"""python scenes/s10/look.py 1.5,2.5 [cols] [w]   render stills through the queue and put them on one sheet: out/frames/_s10_look.jpg"""
import sys,subprocess as sp
from PIL import Image,ImageDraw
ts=sys.argv[1]; c=int(sys.argv[2]) if len(sys.argv)>2 else 3; w=int(sys.argv[3]) if len(sys.argv)>3 else 800; h=w*9//16; r=sp.run([sys.executable,'render.py','s10','--at',ts],capture_output=True,text=True,timeout=93)
if r.returncode: print(r.stdout[-300:],r.stderr[-1500:]); sys.exit(1)
f=[float(x) for x in ts.split(',')]; o=Image.new('RGB',(c*w,-(-len(f)//c)*h)); d=ImageDraw.Draw(o)
for i,t in enumerate(f): o.paste(Image.open(f'out/frames/s10_{t:.2f}.png').convert('RGB').resize((w,h),Image.LANCZOS),((i%c)*w,(i//c)*h)); d.text(((i%c)*w+6,(i//c)*h+4),f'{t:.2f}',fill='#ff0')
o.save('out/frames/_s10_look.jpg',quality=88)
