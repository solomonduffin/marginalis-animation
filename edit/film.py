"""The final edit. edit/film.json is the only place scene order, lengths, trims and cuts live.
  python edit/film.py build [--draft] [--name film]   -> out/film/<name>.mp4 : best version of every scene (final > preview > slate) + sound if out/audio/mix.wav exists
  python edit/film.py cuts                            -> out/film/cuts.jpg : last frame of each scene beside first frame of the next
  python edit/film.py times                           -> start time of every scene
trim: {"s05":[in,out]} uses seconds in..out of that scene's file."""
import json,os,subprocess as sp,sys,argparse,hashlib,concurrent.futures as cf
import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1),0 if os.environ.get('FILM_FAST') else 0x4000)     # step back behind the scene renders (FILM_FAST=1: normal)
from PIL import Image,ImageDraw,ImageFont
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); C=json.load(open('edit/film.json')); sys.path.insert(0,R); from kit.quality import full; FULL=full(); FPS=C['fps']; W='out/film/seg'; os.makedirs(W,exist_ok=True)
def scenes():
    t=0; o=[]
    for s,l,n in C['scenes']:
        if s in C['skip']: continue
        a,b=C['trim'].get(s,[0,l]); o.append(dict(id=s,name=n,start=t,a=a,b=b,len=round((b-a)*FPS)/FPS)); t+=o[-1]['len']
    return o
def total(S=None): S=S or scenes(); return S[-1]['start']+S[-1]['len']+C.get('tail',0)      # tail: black at the end while the last bell rings
def probe(p):
    try: return int(sp.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip().strip(','))
    except Exception: return 0
def best(s):
    D=os.environ.get('FILM_SRC','out/scenes')          # FILM_SRC=folder: cut from copies, so a render can replace its own file meanwhile
    c=[(os.path.getmtime(p),p) for p in (f'{D}/{s}.mp4',f'out/preview/{s}.mp4') if os.path.exists(p)]
    fin=f'{D}/{s}.mp4'
    return fin if os.path.exists(fin) else (c[0][1] if c else None)
def slate(s):
    p=f'{W}/slate_{s["id"]}.png'; im=Image.new('RGB',(1920,1080),(233,221,192)); d=ImageDraw.Draw(im); f=lambda z:ImageFont.truetype('C:/Windows/Fonts/georgia.ttf',z); d.rectangle((60,60,1860,1020),outline=(120,60,40),width=4); d.text((960,460),s['name'],anchor='mm',font=f(84),fill=(70,45,35)); d.text((960,580),f"{s['id']}  {s['len']:.1f} s  (not made yet)",anchor='mm',font=f(38),fill=(120,60,40)); im.save(p); return p
def seg(s,draft):
    n=round(s['len']*FPS); src=best(s['id']); key=hashlib.md5(f"{src}{os.path.getmtime(src) if src else 0}{s['a']}{s['b']}{draft}{s['name']}{'' if FULL else 'low'}".encode()).hexdigest()[:10]; out=f"{W}/{s['id']}_{key}.mp4"
    if os.path.exists(out) and probe(out)==n: return out,src,n
    enc=['-c:v','libx264','-preset','slow' if FULL and not draft else 'veryfast','-crf','23' if draft else '15' if FULL else '18','-pix_fmt','yuv420p','-g','48','-threads','4','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-video_track_timescale','24000']
    inp=['-i',src] if src else ['-loop','1','-framerate','24','-i',slate(s)]
    have=probe(src) if src else 10**6; vf=f"trim=start_frame={round(s['a']*FPS)}:end_frame={round(s['a']*FPS)+n},setpts=PTS-STARTPTS,scale={'960:540' if draft else '1920:1080:flags=lanczos'},tpad=stop_mode=clone:stop={max(0,n+round(s['a']*FPS)-have)},fps=24,format=yuv420p,setsar=1"
    for old in os.listdir(W):
        if old.startswith(s['id']+'_') and old.endswith('.mp4') and os.path.getsize(f'{W}/{old}')>=0 and old!=os.path.basename(out) and draft==('d_' in old): os.remove(f'{W}/{old}')
    sp.run(['ffmpeg','-y','-loglevel','error',*inp,'-vf',vf,'-frames:v',str(n),*enc,'-an',out],check=True)
    if have<n+round(s['a']*FPS): print(f"  note {s['id']}: file has {have} frames, needs {n+round(s['a']*FPS)}; last frame held")
    return out,src,n
def build(name,draft):
    S=scenes()
    with cf.ThreadPoolExecutor(2) as ex: segs=list(ex.map(lambda s:seg(s,draft),S))
    if C.get('tail'):
        n=round(C['tail']*FPS); tp=f"{W}/tail_{n}_{'d' if draft else 'f'}.mp4"
        if probe(tp)!=n: sp.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i',f"color=black:s={'960x540' if draft else '1920x1080'}:r=24",'-frames:v',str(n),'-c:v','libx264','-preset','veryfast' if draft else 'slow','-crf','23' if draft else '15','-pix_fmt','yuv420p','-g','48','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','setsar=1','-video_track_timescale','24000',tp],check=True)
        segs.append((tp,None,n))
    L=f'{W}/{name}.txt'; open(L,'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p,_,_ in segs)); out=f'out/film/{name}.mp4'; tmp=f'out/film/{name}.part.mp4'; mix='out/audio/mix.wav'; T=total(S)
    au=['-i',mix] if os.path.exists(mix) else ['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']
    sp.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',L,*au,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-af','apad','-t',f'{T:.4f}','-movflags','+faststart',tmp],check=True)
    want=sum(n for _,_,n in segs); got=probe(tmp)
    if got!=want: sys.exit(f'FRAME COUNT WRONG {got} != {want}; old film kept')
    os.replace(tmp,out); print(out,f'{int(T//60)}:{T%60:04.1f}',f'{got} frames',f'{os.path.getsize(out)/1e6:.0f} MB')
    print(' '.join(f"{s['id']}:{'FINAL' if p and 'scenes' in p else 'preview' if p else 'SLATE'}" for s,(_,p,_) in zip(S,segs)))
def grab(p,t,o,w=640): sp.run(['ffmpeg','-y','-loglevel','error','-ss',f'{max(0,t):.4f}','-i',p,'-frames:v','1','-vf',f'scale={w}:-2',o],check=True); return Image.open(o).convert('RGB')
def cuts():
    S=[s for s in scenes()]; pairs=list(zip(S,S[1:])); im=Image.new('RGB',(2*1290,((len(pairs)+1)//2)*384),'#111'); d=ImageDraw.Draw(im)
    for i,(a,b) in enumerate(pairs):
        x,y=(i%2)*1290,(i//2)*384; d.text((x+4,y+3),f"{a['id']} OUT  |  {b['id']} IN",fill='white')
        for k,(s,t) in enumerate(((a,None),(b,0))):
            p=best(s['id'])
            if p: n=probe(p); im.paste(grab(p,(min(n,round(s['b']*FPS))-1)/FPS if t is None else s['a'],f'{W}/_g.png'),(x+k*643,y+20))
    im.save('out/film/cuts.jpg',quality=90); print('out/film/cuts.jpg')
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('cmd'); a.add_argument('--draft',action='store_true'); a.add_argument('--name',default=None); o=a.parse_args()
    if o.cmd=='build': build(o.name or ('film_draft' if o.draft else 'film'),o.draft)
    elif o.cmd=='cuts': cuts()
    else: [print(f"{s['id']} {int(s['start']//60)}:{s['start']%60:05.2f} +{s['len']:.2f} {s['name']}") for s in scenes()]
