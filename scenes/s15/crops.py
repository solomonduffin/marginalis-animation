"""crops of the Fool out of the finished video or stills. python scenes/s15/crops.py video out.jpg t,t,t [cols] [zoom]"""
import sys,os,subprocess as sp,numpy as np
sys.path.insert(0,'scenes/s15'); sys.path.insert(0,'.'); import act
from PIL import Image,ImageDraw
v,o,ts=sys.argv[1:4]; cols=int(sys.argv[4]) if len(sys.argv)>4 else 4; W=int(sys.argv[5]) if len(sys.argv)>5 else 480; K=float(sys.argv[6]) if len(sys.argv)>6 else 1.7; out=[]
for t in map(float,ts.split(',')):
    if os.path.isdir(v): im=Image.open(f'{v}/s15_{t:.2f}.png').convert('RGB')
    else: im=Image.frombytes('RGB',(1920,1080),sp.run(['ffmpeg','-loglevel','error','-ss',f'{t:.4f}','-i',v,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout)
    a=act.fool(t); h=a['h']*K/2; x,y=a['x']+960,a['y']+540-a['h']*.42; c=im.crop((int(x-h),int(y-h),int(x+h),int(y+h))).resize((W,W),Image.LANCZOS); ImageDraw.Draw(c).text((5,4),f'{t:.3f} h={a["h"]:.0f}',fill='white'); out.append(c)
r=-(-len(out)//cols); S=Image.new('RGB',(cols*(W+4),r*(W+4)))
for i,c in enumerate(out): S.paste(c,((i%cols)*(W+4),(i//cols)*(W+4)))
S.save(o,quality=92)
