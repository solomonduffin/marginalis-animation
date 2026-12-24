"""many stills of s19 in one turn of the GPU queue.  look19.py NAME t,t,t|@file [cols] [big] [bake] [ss2]  -> out/tmp19/NAME.jpg (contact sheet); big: every still in full size too; bake: the drawings of the pinhole first"""
import sys,os; R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path[:0]=[R,os.path.join(R,'scenes','s19')]
import importlib.util,traceback,time; from PIL import Image,ImageDraw; from kit.gpuq import gpu_slot
name=sys.argv[1]; rd=lambda:[float(v) for v in (open(sys.argv[2][1:]).read() if sys.argv[2][0]=='@' else sys.argv[2]).split(',')]; ts=rd(); c=int(sys.argv[3]) if len(sys.argv)>3 else 4; big='big' in sys.argv; os.makedirs('out/tmp19',exist_ok=True)
with gpu_slot('s19 frames'):
    ts=rd()          # @file: the list is read when it is our turn
    from kit.engine import Stage
    t0=time.time(); S=Stage(ss=2 if 'ss2' in sys.argv else 1)
    if 'bake' in sys.argv: import pinbake; pinbake.bake(Stage(ss=1)); print('baked',round(time.time()-t0,1))
    sp=importlib.util.spec_from_file_location('s19look','scenes/s19/scene.py'); X=importlib.util.module_from_spec(sp); sp.loader.exec_module(X); X.setup(S); print('setup',round(time.time()-t0,1)); G=[]
    for t in ts:
        S.begin(t); X.draw(S,t); G.append((t,Image.fromarray(S.finish().copy())))
    print('done',round(time.time()-t0,1))
w,h=1920//c,1080//c; im=Image.new('RGB',(c*w,-(-len(G)//c)*(h+14))); d=ImageDraw.Draw(im)
for i,(t,g) in enumerate(G):
    x,y=(i%c)*w,(i//c)*(h+14); im.paste(g.resize((w-3,h),3),(x,y+14)); d.text((x+3,y+2),f'{t:.3f}',fill='#fff')
    if big: g.save(f'out/tmp19/{name}_{t:.3f}.png',compress_level=2)
im.save(f'out/tmp19/{name}.jpg',quality=90); print('out/tmp19/'+name+'.jpg')
