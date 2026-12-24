"""several checks in one turn of the GPU queue.  batch.py [strip=A:B:FPS ...] [at=t,t,..] [still] [alive]"""
import sys,os; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=[R,os.path.join(R,'scenes','s18')]
import numpy as np; from PIL import Image,ImageDraw; from kit.gpuq import gpu_slot; from kit.engine import Stage,warm; import handover as HO
X=HO.X; warm('s18'); a=sys.argv[1:]; st=[q[6:] for q in a if q.startswith('strip=')]; at=[float(v) for q in a if q.startswith('at=') for v in q[3:].split(',')]; save=[]
with gpu_slot('s18 frames'):
    if st:
        S=Stage(ss=1); X.setup(S)
        for r in st:
            f,b,k=map(float,r.split(':')); ts=[f+i/k for i in range(int((b-f)*k+.5))]; c=6; w,h=320,180; im=Image.new('RGB',(c*w,-(-len(ts)//c)*(h+14)))
            d=ImageDraw.Draw(im)
            for i,t in enumerate(ts): S.begin(t); X.draw(S,t); g=Image.fromarray(S.finish()).resize((w-3,h),3); x,y=(i%c)*w,(i//c)*(h+14); im.paste(g,(x,y+14)); d.text((x+3,y+2),f'{t:.3f}',fill='#fff')
            save.append((im,f'out/frames/s18_strip_{f:.1f}.jpg'))
    if at:
        S=Stage(ss=2); X.setup(S)
        for t in at: S.begin(t); X.draw(S,t); save.append((Image.fromarray(S.finish().copy()),f'out/frames/s18_{t:.2f}.png'))
    jobs=[j for m in('still','alive') if m in a for j in HO.render(m)]
for im,p in save: im.save(p,**(dict(quality=90) if p.endswith('jpg') else dict(compress_level=2))); print(p)
for j in jobs: j.result()
