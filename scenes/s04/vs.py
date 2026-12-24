"""strip from a rendered video, no GPU: vs.py out.jpg t0 n fps cols width [video]"""
import sys,subprocess,numpy as np; from PIL import Image,ImageDraw
o,t0,n,fps,c,w=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); v=sys.argv[7] if len(sys.argv)>7 else 'out/preview/s04.mp4'; h=w*9//16; k=round(24/fps)
r=subprocess.run(['ffmpeg','-loglevel','error','-i',v,'-vf',f"select='between(n,{round(t0*24)},{round(t0*24)+k*(n-1)})*not(mod(n-{round(t0*24)},{k}))',scale={w}:{h}",'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
a=np.frombuffer(r,np.uint8).reshape(-1,h,w,3); S=Image.new('RGB',(c*(w+3),((len(a)+c-1)//c)*(h+3)),'#444'); d=ImageDraw.Draw(S)
for i,f in enumerate(a): x,y=(i%c)*(w+3),(i//c)*(h+3); S.paste(Image.fromarray(f),(x,y)); d.text((x+5,y+3),f'{t0+i*k/24:.2f}',fill='#fff')
S.save(o,quality=88); print(o,len(a))
