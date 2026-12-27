"""Look at finished video without the GPU. For critics and for checking.
  python tools/frames.py video.mp4 --every 1 [--t0 --t1] [--cols 4] [--w 640] -o sheet.jpg     one frame every N seconds, time-stamped
  python tools/frames.py video.mp4 --at 3.25 -o frame.png                                      one full-size frame
Motion: use --every 0.125 (8 poses a second) or --every 0.0417 over a short --t0 --t1 range."""
import argparse,subprocess as sp,numpy as np
from PIL import Image,ImageDraw
import os as _os,sys as _sys; _sys.path.insert(0,_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))); from kit.gpuq import pause_gate; pause_gate()
a=argparse.ArgumentParser(); a.add_argument('v'); a.add_argument('--every',type=float,default=1); a.add_argument('--t0',type=float,default=0); a.add_argument('--t1',type=float,default=1e9); a.add_argument('--cols',type=int,default=4); a.add_argument('--w',type=int,default=640); a.add_argument('--at',type=float); a.add_argument('-o',required=True); o=a.parse_args()
if o.at is not None: sp.run(['ffmpeg','-y','-loglevel','error','-ss',f'{o.at:.4f}','-i',o.v,'-frames:v','1',o.o],check=True); print(o.o); raise SystemExit
D=float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o.v],capture_output=True,text=True).stdout); t1=min(o.t1,D); h=round(o.w*9/16); n0=round(o.t0*24); st=max(1,round(o.every*24)); idx=list(range(n0,int(t1*24-.01)+1,st))
if len(idx)>80: print(f'WARNING: only the first 80 of {len(idx)} frames fit on one sheet, up to {idx[79]/24:.1f} s; use --t0 and --t1 for the rest'); idx=idx[:80]
p=sp.run(['ffmpeg','-loglevel','error','-ss',f'{max(0,o.t0-.0001):.4f}','-i',o.v,'-t',f'{t1-o.t0+.05:.3f}','-vf',f"select='not(mod(n,{st}))',scale={o.w}:{h}",'-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fr=np.frombuffer(p,np.uint8); k=min(len(fr)//(o.w*h*3),len(idx)); fr=fr[:k*o.w*h*3].reshape(k,h,o.w,3); r=(k+o.cols-1)//o.cols; im=Image.new('RGB',(o.cols*(o.w+4),r*(h+20)),'#111'); d=ImageDraw.Draw(im)
for i in range(k): x,y=(i%o.cols)*(o.w+4),(i//o.cols)*(h+20); im.paste(Image.fromarray(fr[i]),(x+2,y+18)); d.text((x+6,y+3),f'{idx[i]/24:.2f}s',fill='white')
im.save(o.o,quality=90); print(o.o,k,'frames')
