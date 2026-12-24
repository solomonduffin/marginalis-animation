"""test frames, one bad frame does not lose the others. python scenes/s09/try.py out.jpg cols ss t1 t2 ..."""
import sys,os,traceback,time; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,R); sys.path.insert(0,os.path.join(R,'scenes','s09')); os.chdir(R)
from kit.gpuq import gpu_slot
import numpy as np
from PIL import Image,ImageDraw
import scene as m
o,c,ss=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); ts=[float(x) for x in sys.argv[4:]]; F=[]
with gpu_slot('s09_try frames'):
    from kit.engine import Stage
    a=time.time(); S=Stage(ss=ss); m.setup(S); print('setup',round(time.time()-a,1)); a=time.time()
    for t in ts:
        try: S.begin(t); m.draw(S,t); F.append((t,S.finish()))
        except Exception: traceback.print_exc(); S._cur=S._base; S._gl.disable(S._gl.DEPTH_TEST)
    print('per frame',round((time.time()-a)/max(1,len(ts)),2))
w=1920 if c==0 else 640*3//max(c,1) if c<=3 else 480
if c==0:
    for t,f in F: Image.fromarray(f).save(f'{o}_{t:.2f}.jpg',quality=92)
else:
    h=w*9//16; I=Image.new('RGB',(c*w,((len(F)+c-1)//c)*(h+16)),'#111'); d=ImageDraw.Draw(I)
    for i,(t,f) in enumerate(F): I.paste(Image.fromarray(f).resize((w-4,h-2),Image.LANCZOS),((i%c)*w+2,(i//c)*(h+16)+15)); d.text(((i%c)*w+6,(i//c)*(h+16)+2),f'{t:.2f}',fill='#fff')
    I.save(o,quality=90)
print('done',o,time.strftime('%H:%M:%S'))
