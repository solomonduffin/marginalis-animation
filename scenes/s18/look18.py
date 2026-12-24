"""many stills of s18 in one turn of the GPU queue.  look18.py NAME t,t,t [cols] [big] [ss=2]  -> out/tmp18/NAME_1.jpg ... (contact sheets of 12); a-b/8 means eight poses a second from a to b; big: also writes every still"""
import sys,os; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=[R,os.path.join(R,'scenes','s18')]
import importlib.util,traceback; from PIL import Image,ImageDraw; from kit.gpuq import gpu_slot
def times(a):
    o=[]
    for v in a.split(','):
        if '/' in v: r,n=v.split('/'); x,y=map(float,r.split('-')); n=float(n); o+=[x+i/n for i in range(int(round((y-x)*n))+1)]
        else: o.append(float(v))
    return o
name=sys.argv[1]; ts=times(sys.argv[2]); c=int(sys.argv[3]) if len(sys.argv)>3 and sys.argv[3].isdigit() else 4; big='big' in sys.argv; ss=2 if 'ss=2' in sys.argv else 1
with gpu_slot('s18 frames'):
    from kit.engine import Stage
    sp=importlib.util.spec_from_file_location('s18look','scenes/s18/scene.py'); X=importlib.util.module_from_spec(sp); sp.loader.exec_module(X); S=Stage(ss=ss); X.setup(S); G=[]
    for t in ts:
        S.begin(t)
        try: X.draw(S,t)
        except Exception: traceback.print_exc(); print('AT',t); S._cur=S._base
        try: G.append((t,Image.fromarray(S.finish().copy())))
        except Exception: traceback.print_exc()
w,h=1920//c,1080//c; per=3*c
for k in range(0,len(G),per):
    g_=G[k:k+per]; im=Image.new('RGB',(c*w,-(-len(g_)//c)*(h+14))); d=ImageDraw.Draw(im)
    for i,(t,g) in enumerate(g_): x,y=(i%c)*w,(i//c)*(h+14); im.paste(g.resize((w-3,h),3),(x,y+14)); d.text((x+3,y+2),f'{t:.3f}',fill='#fff')
    p=f'out/tmp18/{name}_{k//per+1}.jpg'; im.save(p,quality=90); print(p)
if big: [g.save(f'out/tmp18/{name}_{t:.3f}.png',compress_level=2) for t,g in G]
