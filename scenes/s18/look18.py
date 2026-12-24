"""many stills of s18 in one turn of the GPU queue.  look18.py NAME t,t,t [cols]   -> out/tmp18/NAME.jpg (contact sheet) ; big=1 also writes every still"""
import sys,os; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=[R,os.path.join(R,'scenes','s18')]
import importlib.util,traceback; from PIL import Image,ImageDraw; from kit.gpuq import gpu_slot
name=sys.argv[1]; ts=[float(v) for v in sys.argv[2].split(',')]; c=int(sys.argv[3]) if len(sys.argv)>3 else 4; big='big' in sys.argv
with gpu_slot('s18 frames'):
    from kit.engine import Stage
    sp=importlib.util.spec_from_file_location('s18look','scenes/s18/scene.py'); X=importlib.util.module_from_spec(sp); sp.loader.exec_module(X); S=Stage(ss=1); X.setup(S); G=[]
    for t in ts:
        S.begin(t)
        try: X.draw(S,t)
        except Exception: traceback.print_exc(); print('AT',t); S._cur=S._base
        try: G.append((t,Image.fromarray(S.finish().copy())))
        except Exception: traceback.print_exc()
w,h=1920//c,1080//c; im=Image.new('RGB',(c*w,-(-len(G)//c)*(h+14))); d=ImageDraw.Draw(im)
for i,(t,g) in enumerate(G):
    x,y=(i%c)*w,(i//c)*(h+14); im.paste(g.resize((w-3,h),3),(x,y+14)); d.text((x+3,y+2),f'{t:.3f}',fill='#fff')
    if big: g.save(f'out/tmp18/{name}_{t:.2f}.png',compress_level=2)
im.save(f'out/tmp18/{name}.jpg',quality=90); print('out/tmp18/'+name+'.jpg')
