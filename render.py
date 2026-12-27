"""Render a scene. All GPU work waits its turn in the shared queue automatically.
  python render.py s02 --at 1.5,4,9.2            single full-quality frames -> out/frames/s02_1.50.png
  python render.py s02 --sheet [--n 12]          contact sheet across the scene -> out/frames/s02_sheet.jpg
  python render.py s02 --strip 3.0 [--n 12]      consecutive poses from 3.0 s (8 fps; --fps 24 for cosmic) -> out/frames/s02_strip_3.0.jpg
  python render.py s02 --preview                 960x540 fast video -> out/preview/s02.mp4   (every second frame, to save GPU time; add --smooth to judge 24 fps motion)
  python render.py s02 --final                   1080p -> out/scenes/s02.mp4   (edit/quality.json: "draft" = no supersampling, until Solomon says go ahead; "full" = supersampled, near-lossless)
  Options: --t0 --t1 to limit range; --scene path/to/other_version.py ; --tag name to change output names"""
import argparse,importlib.util,os,sys,time,subprocess
R=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R); os.chdir(R)
a=argparse.ArgumentParser(); a.add_argument('sid'); a.add_argument('--at'); a.add_argument('--sheet',action='store_true'); a.add_argument('--strip',type=float); a.add_argument('--n',type=int,default=12); a.add_argument('--fps',type=float,default=8); a.add_argument('--preview',action='store_true'); a.add_argument('--final',action='store_true'); a.add_argument('--smooth',action='store_true'); a.add_argument('--t0',type=float,default=0); a.add_argument('--t1',type=float); a.add_argument('--scene'); a.add_argument('--tag',default=''); a.add_argument('--ss',type=float); a.add_argument('--out')
o=a.parse_args()
from kit.gpuq import gpu_slot
from kit.quality import full
LOW=o.final and not full()
if o.at and not o.ss and not full(): o.ss=1     # stills too; --ss 2 shows one frame as it would be at full quality
if LOW: o.ss=1; print('quality: DRAFT (edit/quality.json). Only Solomon switches to full.')
_dn=f'scenes/{o.sid}/DIRECTOR.md'
if os.path.exists(_dn): print(f'--- note from the director, {_dn} ---\n'+open(_dn,encoding='utf-8').read().strip()+'\n---')
if os.path.exists(_dn) and time.time()-os.path.getmtime(_dn)<5400:
    import atexit                       # said last, so nobody misses it who looks only at the end of the output
    atexit.register(lambda: print(f"\n!! THE BRIEF HAS CHANGED at {time.strftime('%H:%M',time.localtime(os.path.getmtime(_dn)))}: read the LAST SECTION of {_dn} before your next step. It outranks the viewers' reports and what you were told at the start.",flush=True))
import numpy as np
from PIL import Image,ImageDraw
path=o.scene or f'scenes/{o.sid}/scene.py'; compile(open(path,encoding='utf-8').read(),path,'exec')     # a typing error shows now, not after the wait
import re as _re
_cap=_re.findall(r'(?i)longest length ([\d.]+) s',open(_dn,encoding='utf-8').read()) if os.path.exists(_dn) and not o.scene else []; CAP=float(_cap[-1])+.5 if _cap and o.final and not o.t1 and not o.tag else None
def too_long(d):
    """a final longer than the director allows is refused, best before the wait in line"""
    if CAP and d>CAP: raise SystemExit(f'REFUSED: {o.sid} is {d:g} s, the longest length in {_dn} is {CAP-.5:g} s. Clear is not slow (docs/ACTING.md, rule 11): shorten what lies between the important faces, then render again. Nothing was rendered.')
_d=_re.search(r'^DUR *= *([\d.]+)',open(path,encoding='utf-8').read(),_re.M)
if _d: too_long(float(_d[1]))
def load():
    """read the scene when the GPU is ours, so edits made while waiting in line are in the picture"""
    global m,D,t1
    sp=importlib.util.spec_from_file_location(o.sid,path); m=importlib.util.module_from_spec(sp); sys.path.insert(0,os.path.dirname(os.path.abspath(path))); sp.loader.exec_module(m); D=m.DUR; t1=o.t1 or D; too_long(D)
name=o.sid+(('_'+o.tag) if o.tag else ''); FR='out/frames/'; os.makedirs(FR,exist_ok=True)
def run(S,ts,cb):
    for i,t in enumerate(ts): S.begin(t); m.draw(S,t); cb(i,t,S.finish())
from kit.engine import Stage,warm,remember
import kit
warm(o.sid); later=[]     # files are written after the GPU is free again
with gpu_slot(name+' '+('final' if o.final else 'preview' if o.preview else 'frames')) as info:
    load(); ss=o.ss or (2 if (o.final or o.at) else 1); S=Stage(ss=ss); tt=time.time(); m.setup(S); info['setup']=round(time.time()-tt,1); print(f'setup {time.time()-tt:.1f}s'); tt=time.time()
    if o.at:
        def cb(i,t,f): p=o.out if o.out else f'{FR}{name}_{t:.2f}.png'; later.append((p,f.copy()))
        run(S,[float(x) for x in o.at.split(',')],cb)
    elif o.sheet or o.strip is not None:
        ts=[o.t0+(t1-o.t0)*(i+.5)/o.n for i in range(o.n)] if o.sheet else [o.strip+i/o.fps for i in range(o.n) if o.strip+i/o.fps<D]; c=4 if o.n>6 else 3; w,h=640,360; rows=(len(ts)+c-1)//c; im=Image.new('RGB',(c*w,rows*(h+18)),'#111'); d=ImageDraw.Draw(im)
        def put(i,t,f): x,y=(i%c)*w,(i//c)*(h+18); im.paste(Image.fromarray(f).resize((w-4,h-3),Image.LANCZOS),(x+2,y+17)); d.text((x+6,y+3),f'{t:.2f}s',fill='#fff')
        run(S,ts,lambda i,t,f:later.append((i,t,f.copy()))); p=o.out or (f'{FR}{name}_sheet.jpg' if o.sheet else f'{FR}{name}_strip_{o.strip:.1f}.jpg'); sheet=(put,im,p)
    else:
        n0,n1=round(o.t0*24),round(t1*24); p=o.out or (f'out/scenes/{name}.mp4' if o.final else f'out/preview/{name}.mp4'); tmp=p[:-4]+'.part.mp4'
        hop=2 if o.preview and not o.smooth else 1; v=['-vf',('fps=24,' if hop==2 else '')+'scale=960:540:flags=area','-c:v','libx264','-preset','superfast','-crf','22','-pix_fmt','yuv420p','-threads','6'] if o.preview else ['-c:v','libx264','-preset','veryfast','-crf','14' if LOW else '9','-pix_fmt','yuv420p','-threads','8']
        f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(24//hop),'-i','-',*v,'-frames:v',str(n1-n0),'-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
        import queue,threading; qq=queue.Queue(64); bad=[]     # encoding runs beside the drawing and may finish after the GPU is free again
        def feed():
            while (fr:=qq.get()) is not None:
                if bad: continue
                try: f.stdin.write(fr.tobytes())
                except OSError as e: bad.append(e)
            try: f.stdin.close()
            except OSError as e: bad.append(e)
        th=threading.Thread(target=feed,daemon=True); th.start()
        def give(i,t,fr):
            if bad: sys.exit('ffmpeg failed')
            qq.put(fr)
        run(S,[i/24 for i in range(n0,n1,hop)],give); video=(f,th,qq,bad,tmp,p,n0,n1,time.time()-tt)
if 'video' in globals():
    f,th,qq,bad,tmp,p,n0,n1,dt=video; tw=time.time(); qq.put(None); th.join()
    if f.wait() or bad: sys.exit('ffmpeg failed')
    os.replace(tmp,p); print(p,f'{n1-n0} frames in {dt:.1f}s, encoding finished {time.time()-tw:.1f}s later'); done=(p,'final' if o.final else 'preview')
if o.at:
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as ex: list(ex.map(lambda q:Image.fromarray(q[1]).save(q[0],compress_level=2),later))
    print('\n'.join(q[0] for q in later))
elif o.sheet or o.strip is not None:
    for q in later: sheet[0](*q)
    sheet[1].save(sheet[2],quality=90); print(sheet[2])
remember(o.sid)
try: done
except NameError: done=None
if done and not o.tag and not o.scene and n0==0 and n1==round(D*24):
    from tools.history import snap
    snap(o.sid,*done)
