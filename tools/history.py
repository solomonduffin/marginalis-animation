"""The making-of record: every significant picture and clip, in time order, so the improvement can be seen.
  python tools/history.py add FILE "one-line caption" [--scene s02] [--at HHMM]     image or video, made small and copied to history/
  python tools/history.py index                                                     rebuild history/README.md
render.py calls snap() by itself after every --preview and --final, so scene versions record themselves. Never add anything from references/ or research/raw/modern_ref (other people's copyright; this repo is public)."""
import sys,os,json,time,subprocess as sp,argparse
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); H=os.path.join(R,'history'); IDX=os.path.join(H,'index.jsonl')
def add(f,cap,scene='film',at=None,kind=None):
    f=os.path.abspath(f); q=f.replace('\\','/').lower()
    if '/references/' in q or 'modern_ref' in q: raise SystemExit('REFUSED: copyrighted reference, the history is public')
    os.makedirs(os.path.join(H,scene),exist_ok=True); t=at or time.strftime('%H%M',time.localtime(os.path.getmtime(f))); vid=f.endswith(('.mp4','.mov')); stem=f"{t}_{kind or os.path.splitext(os.path.basename(f))[0]}"; n=1; ext='.mp4' if vid else '.jpg'; out=os.path.join(H,scene,stem+ext)
    while os.path.exists(out): n+=1; out=os.path.join(H,scene,f'{stem}_{n}{ext}')
    if vid: sp.run(['ffmpeg','-y','-loglevel','error','-i',f,'-vf','scale=960:-2','-c:v','libx264','-preset','medium','-crf','27','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-threads','4','-movflags','+faststart',out],check=True)
    else:
        from PIL import Image
        Image.MAX_IMAGE_PIXELS=None; i=Image.open(f).convert('RGB'); i.thumbnail((1600,1600)); i.save(out,quality=86)
    r=dict(day=time.strftime('%Y-%m-%d'),at=t,scene=scene,file=os.path.relpath(out,H).replace('\\','/'),caption=cap,kb=os.path.getsize(out)//1024); open(IDX,'a',encoding='utf-8').write(json.dumps(r)+'\n'); return out
def snap(scene,video,kind):
    """called by render.py; keeps at most one preview per scene every 8 minutes, and every final"""
    try:
        if not (scene.startswith('s') and scene[1:3].isdigit()) or len(scene)>3: return
        L=[json.loads(l) for l in open(IDX,encoding='utf-8')] if os.path.exists(IDX) else []; mine=[r for r in L if r['scene']==scene and r['file'].endswith('.mp4')]; now=time.time()
        if kind=='preview' and mine and now-os.path.getmtime(os.path.join(H,mine[-1]['file']))<480: return
        add(video,f'{scene}: {kind} version {len(mine)+1}',scene,time.strftime('%H%M'),kind); index()
    except Exception as e: print('history not saved:',e)
def index():
    L=[json.loads(l) for l in open(IDX,encoding='utf-8')]; L.sort(key=lambda r:(r['day'],r['at'] if r['day'] else '')); o=['# How the film was made','','Pictures and clips saved during production, oldest first. Times are local (HHMM). Videos are small copies. The four films: [version 1](film/1041_the_margin_small.mp4) (6:16), [version 2](film/2137_the_margin_v2.mp4) (9:20) [version 3](film/1431_the_margin_v3.mp4) (10:24, draft settings) and [version 4](film/2042_the_margin_v4.mp4) (9:51, draft settings). Diaries of the work: [version 1](DIARY_version_1.md), [version 2](DIARY_version_2.md), [version 3](DIARY_version_3.md), [version 4](DIARY_version_4.md).','']; last=None
    for r in L:
        h=f"{r['day']} {r['at'][:2]}:00"
        if h!=last: o+=[f'## {h}','']; last=h
        o+=[f"**{r['at'][:2]}:{r['at'][2:4]}  {r['scene']}.** {r['caption']}",'',(f"![]({r['file']})" if not r['file'].endswith('.mp4') else f"[watch the clip]({r['file']})"),'']
    open(os.path.join(H,'README.md'),'w',encoding='utf-8').write('\n'.join(o))
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('cmd'); a.add_argument('file',nargs='?'); a.add_argument('caption',nargs='?',default=''); a.add_argument('--scene',default='film'); a.add_argument('--at'); o=a.parse_args()
    if o.cmd=='add': print(add(o.file,o.caption,o.scene,o.at)); index()
    else: index()
